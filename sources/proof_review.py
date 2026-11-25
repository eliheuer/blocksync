"""Build the Blocksync print and screen review editions from the Font.Garden plot."""
from argparse import ArgumentParser
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from unicodedata import category, normalize

import uharfbuzz as hb
from fgtools import media, project
from fontTools.ttLib import TTFont

OUTPUT = Path(__file__).resolve().parent.parent / 'output'
PROOF = OUTPUT / 'proof' / 'proof.pdf'
PROOF_NAMES = ('print-proof.pdf', 'full-proof.pdf')
GRID_PROOFS = ('print-proof-grid.pdf', 'full-proof-grid.pdf')
PLOT = OUTPUT / 'media' / '.build' / 'proof.pdf.plot'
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


def proof_text(x, y, size, weight, text, width=100):
    return f'text\t{x}\t{y}\t{size}\t{weight},{width}\t0\t0\t0\t255\t\t{text}'


def right_label(font, y, text):
    size = 12
    end = COLUMNS[-1] + COLUMN_WIDTH
    ink_right = font.measure(text, 400)[2]
    return proof_text(end - size * ink_right, y, size, 400, text)


def proof_rule(y, left=69, right=773):
    return f'line\t{left}\t{y}\t{right}\t{y}\t1\t0\t0\t0\t255'


def cover_title(font, weight, title_top, unit):
    title = font.family
    _, ink_left, ink_right = font.measure(title, weight)
    size = min(88, (COLUMNS[-1] + COLUMN_WIDTH - COLUMNS[0]) / (ink_right - ink_left))
    # Leave room for the y descender and keep both cap lines on the grid.
    baseline = title_top - unit - unit * round(size * font.cap / unit)
    return baseline, proof_text(COLUMNS[0] - size * ink_left, baseline, size, weight, title)


def cover(font, facts, weights, stamp):
    left, middle, right = COLUMNS
    unit = 8
    header_baseline = 521.5 - 2 * unit
    yield proof_text(left, header_baseline, 12, 400, font.family)
    yield proof_text(middle, header_baseline, 12, 400, stamp)
    yield right_label(font, header_baseline, 'github.com/eliheuer/blocksync')
    title_top = header_baseline - unit
    yield proof_rule(title_top)
    baseline, title_row = cover_title(font, 400, title_top, unit)
    yield title_row
    baseline, title_row = cover_title(font, 700, baseline - 2 * unit, unit)
    yield title_row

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
        yield proof_rule(top)
        first = top - 2 * unit
        yield proof_text(left, first, 12, 400, heading)
        for row, (label, value) in enumerate(rows):
            y = first - row * leading
            yield proof_text(middle, y, 12, 400, label)
            yield right_label(font, y, value)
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


def reading_page(font, face, style, weight, width, guides):
    left, middle, right = COLUMNS
    yield proof_text(left, 497.5, 12, 400, font.family)
    yield proof_text(middle, 497.5, 12, 400, f'Latin · {style} {weight:g} / {width:g}%')
    yield right_label(font, 497.5, '8/10 pt · 16/20 pt')
    yield proof_rule(489.5)
    face.set_variations({'wght': weight, 'wdth': width})
    for size, baseline, x, end in [(8, 457.5, left, left + COLUMN_WIDTH),
                                   (16, 453.5, middle, right + COLUMN_WIDTH)]:
        leading = 10 if size == 8 else 20
        room = int((baseline - 293.5) // leading) + 1
        for i, pair in enumerate(paired_lines(face, end - x, size, room)):
            for band, line in enumerate(pair):
                y = baseline - i * leading - band * 208
                guides.append((x, end, y))
                yield proof_text(x, y, size, weight, line, width)


def grid_lines(baselines, screen=False):
    tint = '28\t8\t8' if screen else '255\t247\t247'
    rule = '94\t37\t37' if screen else '244\t191\t191'
    left, _, right = COLUMNS
    end = right + COLUMN_WIDTH
    bottom, top = 73.5, 521.5
    if baselines is not None:
        for x in COLUMNS:
            yield f'rect\t{x}\t{bottom}\t{COLUMN_WIDTH}\t{top-bottom}\t{tint}\t255'
        minor = '58\t25\t25' if screen else '249\t221\t221'
        major = '88\t37\t37' if screen else '236\t185\t185'
        baseline = '156\t65\t65' if screen else '201\t110\t110'
        for offset in range(8, int(end - left), 8):
            color, width = (major, 0.4) if offset % 32 == 0 else (minor, 0.25)
            x = left + offset
            yield f'line\t{x}\t{bottom}\t{x}\t{top}\t{width}\t{color}\t255'
        for offset in range(8, int(top - bottom), 8):
            color, width = (major, 0.4) if offset % 32 == 0 else (minor, 0.25)
            y = bottom + offset
            yield f'line\t{left}\t{y}\t{end}\t{y}\t{width}\t{color}\t255'
        for x1, x2, y in baselines:
            if (y - bottom) % 2:
                raise ValueError(f'Proof baseline at {y} falls outside the 2 pt grid')
            yield f'line\t{x1}\t{y}\t{x2}\t{y}\t0.45\t{baseline}\t255'
    for x in (left, end):
        yield f'line\t{x}\t{bottom}\t{x}\t{top}\t0.5\t{rule}\t255'
    for y in (bottom, top):
        yield f'line\t{left}\t{y}\t{end}\t{y}\t0.5\t{rule}\t255'


def proof_content(include_cover):
    canvas, font_row, _, *lines = PLOT.read_text().splitlines()
    layout = project.load(OUTPUT.parent)
    font, facts = media.font_type(layout)
    if Path(font_row.split('\t')[1]) != font.path:
        raise ValueError('Run make proofs to update the detail pages for the current font.')
    with TTFont(font.path, lazy=True) as built:
        width_axis = next(a for a in built['fvar'].axes if a.axisTag == 'wdth')
        facts.update(width_range=f'{width_axis.minValue:g}–{width_axis.maxValue:g}%',
                     cap=built['OS/2'].sCapHeight, xheight=built['OS/2'].sxHeight)
        weights = sorted(
            (i.coordinates['wght'], built['name'].getDebugName(i.subfamilyNameID))
            for i in built['fvar'].instances if i.coordinates['wdth'] == width_axis.defaultValue
        )
        if not font.covers(PASSAGE + without_marks(PASSAGE)):
            raise ValueError('Missing character in the Latin reading sample.')
    print_pages = []
    replaced = {1} if include_cover else set()
    stamp = f'Version {facts["version"]}'
    page_number = 0
    for row in lines:
        if row.startswith('page\t'):
            page_number += 1
        elif row.startswith('text\t'):
            label = row.rsplit('\t', 1)[-1]
            if label == 'Reading, Latin':
                replaced.add(page_number)
            elif page_number in replaced and label.startswith('Version '):
                version, *revision = label.split(maxsplit=2)[1:]
                stamp = ' · '.join([f'Version {version}', *revision])

    print_pages.append(tuple(cover(font, facts, weights, stamp)))
    # Give both display lines full-measure guides.
    cover_guides = []
    for row in print_pages[0]:
        fields = row.split('\t')
        if fields[0] == 'text':
            x, y, size = map(float, fields[1:4])
            left = COLUMNS[0] if size != 12 else max(col for col in COLUMNS if col <= x + 1)
            end = COLUMNS[-1] + COLUMN_WIDTH if size != 12 else left + COLUMN_WIDTH
            cover_guides.append((left, end, y))
    page_guides = [cover_guides]
    face = hb.Font(font.face)
    styles = [(weight, style, width_axis.defaultValue) for weight, style in weights]
    for width, style in ((width_axis.minValue, 'Condensed'), (width_axis.maxValue, 'Expanded')):
        styles.extend((weight, style, width) for weight in (font.low, font.high))
    for weight, style, width in styles:
        guides = [(x, x + COLUMN_WIDTH, 497.5) for x in COLUMNS]
        print_pages.append(tuple(reading_page(font, face, style, weight, width, guides)))
        page_guides.append(guides)
    return canvas, font_row, print_pages, page_guides, replaced


def review_plotter():
    # The pinned Font.Garden plotter sends only weight. Extend its text command
    # for reading pages while retaining its exact behavior on generic detail pages.
    original = 'ctx.font_variation("wght", number(f[4]) as f32);'
    source = media.PLOTTER.read_text()
    if source.count(original) != 1:
        raise ValueError('Update the review plotter for the installed Font.Garden version.')
    result = PLOT.with_name('review-plotter.rs')
    result.write_text(source.replace(original, """let mut axes = f[4].split(',');
                            ctx.font_variation("wght", number(axes.next().unwrap()) as f32);
                            if let Some(width) = axes.next() {
                                ctx.font_variation("wdth", number(width) as f32);
                            }"""))
    return result


def draw_proof(plotter, folder, name, canvas, font, rows):
    result = folder / name
    plot = result.with_suffix('.plot')
    plot.write_text('\n'.join([canvas, font, f'output\t{result}', *rows]) + '\n')
    run([media.designbot(), str(plotter), '--output', str(result), '--', f'plot={plot}'], check=True)
    return result


def screen_rows(rows):
    for row in rows:
        fields = row.split('\t')
        command = fields[0]
        color = {'page': 2, 'text': 5, 'line': 6}.get(command)
        if color is None:
            raise ValueError(f'Unsupported Full Proof drawing command: {command}')
        fields[color:color + 3] = ['0' if command == 'page' else '255'] * 3
        yield '\t'.join(fields)


def prepare_proofs(include_cover):
    plotter = review_plotter()
    with TemporaryDirectory(dir=PROOF.parent) as work:
        folder = Path(work)
        canvas, font, print_pages, page_guides, replaced = proof_content(include_cover)
        page_start = 'page\t0\t255\t255\t255'
        # Both editions use this page sequence. Print stops after the reading pages.
        pages = [(page_start, *page) for page in print_pages]
        print_count = len(pages)
        page_number = 0
        for row in PLOT.read_text().splitlines()[3:]:
            if row.startswith('page\t'):
                page_number += 1
                if page_number not in replaced:
                    pages.append([])
            if page_number and page_number not in replaced:
                pages[-1].append(row)

        results = []
        for filename in (*PROOF_NAMES, *GRID_PROOFS):
            screen = filename.startswith('full-')
            grid = filename in GRID_PROOFS
            rows = []
            for i, page in enumerate(pages if screen else pages[:print_count]):
                start, *content = screen_rows(page) if screen else page
                rows.append(start)
                if grid:
                    guides = page_guides[i] if i < print_count else None
                    rows.extend(grid_lines(guides, screen=screen))
                rows.extend(content)
            results.append(draw_proof(plotter, folder, filename, canvas, font, rows))
        for result in results:
            result.replace(PROOF.with_name(result.name))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('pages', nargs='*', help='Font.Garden detail formats to include')
    args = parser.parse_args()
    media.main(['--proof', *args.pages])
    prepare_proofs(not args.pages or 'release' in args.pages)
