"""Draw the Blocksync family editions with the shared Font.Garden PDF renderer."""
from argparse import ArgumentParser
from copy import copy
from pathlib import Path
from tempfile import TemporaryDirectory
from unicodedata import category, normalize

import uharfbuzz as hb
from fgtools import media, media_layout, project, proofs
from filelock import FileLock
from fontTools.ttLib import TTFont

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
COLUMNS = (69, 309, 549)
COLUMN_WIDTH = 224

# Paired accented and unaccented settings keep the line endings comparable.
PASSAGE = (
    "À l’atelier, Zoé prépare une série de caractères pour une édition illustrée. "
    "Elle étale les épreuves près de la fenêtre et observe les espaces entre les lettres. "
    "La lumière révèle la forme du papier, le grain de l’encre et le rythme de chaque ligne. "
    "Après le déjeuner, André et Inès relisent le même récit à voix haute. "
    "Ils comparent les pages imprimées et vérifient ensemble les détails du texte. "
)


class FamilySheet(media_layout.Sheet):
    """Lay out Blocksync's existing reading pages in PDF points measured from the baseline."""

    def from_bottom(self, points):
        return self.grid['height'] - points / self.grid['scale']

    def draw_text(self, x, y, size, weight, text, width=100, *, span=None):
        scale = self.grid['scale']
        self.add('text', x / scale, self.from_bottom(y), size / scale,
                 f'{weight:g},wdth={width:g}', self.colors['ink'], '', text)
        if span is None:
            left = max(col for col in COLUMNS if col <= x + 1)
            span = (left, left + COLUMN_WIDTH)
        self.pages[-1]['baselines'].add((*span, y))

    def draw_rule(self, y):
        scale = self.grid['scale']
        top = self.from_bottom(y)
        self.add('line', COLUMNS[0] / scale, top, (COLUMNS[-1] + COLUMN_WIDTH) / scale,
                 top, 1 / scale, self.colors['ink'])

    def page(self, duration=0):
        super().page(duration)
        self.pages[-1]['baselines'] = set()
        return self


def right_label(sheet, y, text):
    font = sheet.type
    size = 12
    end = COLUMNS[-1] + COLUMN_WIDTH
    ink_right = font.measure(text, 400)[2]
    sheet.draw_text(end - size * ink_right, y, size, 400, text)


def cover_title(sheet, weight, title_top, unit):
    font = sheet.type
    title = font.family
    _, ink_left, ink_right = font.measure(title, weight)
    size = min(88, (COLUMNS[-1] + COLUMN_WIDTH - COLUMNS[0]) / (ink_right - ink_left))
    # Leave room for the y descender and keep both cap lines on the grid.
    baseline = title_top - unit - unit * round(size * font.cap / unit)
    sheet.draw_text(COLUMNS[0] - size * ink_left, baseline, size, weight, title,
                    span=(COLUMNS[0], COLUMNS[-1] + COLUMN_WIDTH))
    return baseline


def cover(sheet, facts, weights, stamp):
    font = sheet.type
    left, middle, right = COLUMNS
    unit = 8
    header_baseline = 521.5 - 2 * unit
    sheet.draw_text(left, header_baseline, 12, 400, font.family)
    sheet.draw_text(middle, header_baseline, 12, 400, stamp)
    right_label(sheet, header_baseline, 'github.com/eliheuer/blocksync')
    title_top = header_baseline - unit
    sheet.draw_rule(title_top)
    baseline = cover_title(sheet, 400, title_top, unit)
    baseline = cover_title(sheet, 700, baseline - 2 * unit, unit)

    bands = [
        ('Design Space', [
            ('Weight axis', f'{font.low:g}–{font.high:g}'),
            ('Width axis', facts['width_range']),
            ('Named weights', str(len(weights))),
        ]),
        ('Character Set', [
            ('Glyphs', str(facts['glyphs'])),
            ('Encoded characters', str(facts['characters'])),
            ('Scripts', 'Latin'),
        ]),
        ('Construction', [
            ('Units per em', str(font.upm)),
            ('Cap height', str(facts['cap'])),
            ('x-height', str(facts['xheight'])),
        ]),
        ('Distribution', [
            ('Format', 'Variable TrueType'),
            ('Sources', 'UFO and Designspace'),
            ('License', 'SIL Open Font License 1.1'),
        ]),
    ]
    top = baseline - 3 * unit
    leading = 2 * unit
    for heading, rows in bands:
        sheet.draw_rule(top)
        first = top - 2 * unit
        sheet.draw_text(left, first, 12, 400, heading)
        for row, (label, value) in enumerate(rows):
            y = first - row * leading
            sheet.draw_text(middle, y, 12, 400, label)
            right_label(sheet, y, value)
        top = first - (len(rows) - 1) * leading - unit


def without_marks(text):
    return ''.join(c for c in normalize('NFD', text) if category(c) != 'Mn')


def line_width(face, text, size):
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(face, buf)
    advance = 0
    right = 0
    left = 0
    for glyph, pos in zip(buf.glyph_infos, buf.glyph_positions):
        ext = face.get_glyph_extents(glyph.codepoint)
        if ext:
            origin = advance + pos.x_offset + ext.x_bearing
            left = min(left, origin)
            right = max(right, origin + ext.width)
        advance += pos.x_advance
    return (max(advance, right) - left) * size / face.face.upem


def paired_lines(face, measure, size, limit):
    line = ''
    for word in (PASSAGE * 8).split():
        trial = f'{line} {word}'.strip()
        if line and max(line_width(face, t, size) for t in (trial, without_marks(trial))) > measure:
            yield without_marks(line), line
            limit -= 1
            if not limit:
                return
            line = word
        else:
            line = trial
    if line:
        yield without_marks(line), line


def reading_page(sheet, face, style, weight, width):
    font = sheet.type
    left, middle, right = COLUMNS
    sheet.draw_text(left, 497.5, 12, 400, font.family)
    sheet.draw_text(middle, 497.5, 12, 400, f'Latin · {style} {weight:g} / {width:g}%')
    right_label(sheet, 497.5, '8/10 pt · 16/20 pt')
    sheet.draw_rule(489.5)
    face.set_variations({'wght': weight, 'wdth': width})
    for size, baseline, x, end in [(8, 457.5, left, left + COLUMN_WIDTH),
                                   (16, 453.5, middle, right + COLUMN_WIDTH)]:
        leading = 10 if size == 8 else 20
        room = int((baseline - 293.5) // leading) + 1
        for i, pair in enumerate(paired_lines(face, end - x, size, room)):
            for band, line in enumerate(pair):
                y = baseline - i * leading - band * 208
                sheet.draw_text(x, y, size, weight, line, width, span=(x, end))


def reading_sheet(job, canvas, units, screen):
    font = job.type
    with TTFont(font.path, lazy=True) as built:
        axis = next(a for a in built['fvar'].axes if a.axisTag == 'wdth')
        facts = dict(job.facts, width_range=f'{axis.minValue:g}–{axis.maxValue:g}%',
                     cap=built['OS/2'].sCapHeight, xheight=built['OS/2'].sxHeight)
        weights = sorted(
            (instance.coordinates['wght'], built['name'].getDebugName(instance.subfamilyNameID))
            for instance in built['fvar'].instances if instance.coordinates['wdth'] == axis.defaultValue
        )
    if not font.covers(PASSAGE + without_marks(PASSAGE)):
        raise ValueError('Missing character in the Latin reading sample.')

    sheet = FamilySheet(media_layout.lattice(canvas, units), font, name='Blocksync reading')
    sheet.colors.update(ink=WHITE if screen else BLACK, ground=BLACK if screen else WHITE)
    sheet.page()
    stamp = f'Version {facts["version"]}'
    if job.stamp.startswith(stamp + ' '):
        stamp += ' · ' + job.stamp[len(stamp) + 1:]
    cover(sheet, facts, weights, stamp)
    face = hb.Font(font.face)
    styles = [(weight, style, axis.defaultValue) for weight, style in weights]
    for width, style in ((axis.minValue, 'Condensed'), (axis.maxValue, 'Expanded')):
        styles.extend((weight, style, width) for weight in (font.low, font.high))
    for weight, style, width in styles:
        sheet.page()
        reading_page(sheet, face, style, weight, width)
    return sheet


class ScreenDetail(media_layout.Sheet):
    """Use the original Blocksync screen palette and the shared detail layouts."""

    def __init__(self, grid, font, colors, name):
        super().__init__(grid, font, colors, name)
        self.colors = dict.fromkeys(self.colors, WHITE)
        self.colors['ground'] = BLACK


def grid_items(sheet, baselines, screen):
    """The family grid has column and baseline guides on reading pages, and a frame on details."""
    scale = sheet.grid['scale']
    height = sheet.grid['height']
    left, end = COLUMNS[0], COLUMNS[-1] + COLUMN_WIDTH
    bottom, top = 73.5, 521.5

    def rule(x1, y1, x2, y2, weight, color):
        return ('line', x1 / scale, height - y1 / scale, x2 / scale, height - y2 / scale,
                weight / scale, color)

    if baselines is not None:
        tint = (28, 8, 8) if screen else (255, 247, 247)
        for x in COLUMNS:
            yield ('rect', x / scale, height - top / scale, COLUMN_WIDTH / scale, (top - bottom) / scale, tint)
        minor, major = ((58, 25, 25), (88, 37, 37)) if screen else ((249, 221, 221), (236, 185, 185))
        for offset in range(8, int(end - left), 8):
            color, weight = (major, 0.4) if offset % 32 == 0 else (minor, 0.25)
            yield rule(left + offset, bottom, left + offset, top, weight, color)
        for offset in range(8, int(top - bottom), 8):
            color, weight = (major, 0.4) if offset % 32 == 0 else (minor, 0.25)
            yield rule(left, bottom + offset, end, bottom + offset, weight, color)
        baseline_color = (156, 65, 65) if screen else (201, 110, 110)
        for x1, x2, y in sorted(baselines):
            if (y - bottom) % 2:
                raise ValueError(f'Proof baseline at {y} falls outside the 2 pt grid')
            yield rule(x1, y, x2, y, 0.45, baseline_color)
    frame_color = (94, 37, 37) if screen else (244, 191, 191)
    for x in (left, end):
        yield rule(x, bottom, x, top, 0.5, frame_color)
    for y in (bottom, top):
        yield rule(left, y, end, y, 0.5, frame_color)


def with_grid(sheet, screen):
    edition = copy(sheet)
    edition.pages = []
    for page in sheet.pages:
        guides = grid_items(sheet, page.get('baselines'), screen)
        edition.pages.append({**page, 'items': [*guides, *page['items']]})
    return edition


def build(layout, names):
    selected = media.pages(media.PROOF, names)
    if not media.designbot():
        raise SystemExit(f'The proofs need DesignBot. Install it with {media.INSTALL}.')
    canvas = media.canvases()['page']
    units = media.project_layout(layout)
    font, facts = media.font_type(layout)
    brand = media.load_brand(layout)
    job = media.make_job(layout, brand, font, facts)
    reading = {screen: reading_sheet(job, canvas, units, screen) for screen in (False, True)}
    details = []
    for name in selected:
        if name in ('release', 'reading'):
            continue  # The family cover and the paired accent readings supply these sections.
        script = media.DEFAULTS / 'proofs' / f'{name}.py'
        table = {'script': script} if script.is_file() else brand['format'][name]
        sheet, reason = media.compose(table, job, canvas, units, media.brand_colors(brand), name,
                                      sheet_class=ScreenDetail)
        if reason:
            print(f'{name} skipped: {reason}')
        elif sheet.faults:
            raise SystemExit('Proof layout faults:\n  ' + '\n  '.join(sheet.faults))
        else:
            details.append(sheet)

    folder = layout.root / 'output/proof/family'
    folder.mkdir(parents=True, exist_ok=True)
    with FileLock(str(folder / '.proofs.lock')), TemporaryDirectory(dir=folder) as temporary:
        work = Path(temporary)
        for filename, title in proofs.BOOKS:
            screen, grid = filename.startswith('full-'), filename.endswith('-grid.pdf')
            sheets = [reading[screen], *details] if screen else [reading[screen]]
            if grid:
                sheets = [with_grid(sheet, screen) for sheet in sheets]
            output = work / filename
            result = media.run_plotter(layout, sheets, output, plot_folder=work)
            if result.returncode or not output.is_file():
                raise SystemExit(f'DesignBot did not write the Blocksync {title}.\n{result.stdout[-1500:]}{result.stderr[-3000:]}')
            print(f'family/{filename}  {sum(len(sheet.pages) for sheet in sheets)} pages', flush=True)
        for filename, _ in proofs.BOOKS:
            (work / filename).replace(folder / filename)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('pages', nargs='*', help='Font.Garden detail formats to include')
    build(project.load(), parser.parse_args().pages)
