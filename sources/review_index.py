"""Index the Blocksync proofs and marketing assets that have already been rendered."""
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote

from fgtools import project, proofs
from filelock import FileLock

from review_media import media_sections


FAMILY_BOOKS = tuple((f"family/{name}", title) for name, title in proofs.BOOKS)
BROWSER_PROOFS = (
    ("widths.html", "Width and weight specimen"),
    ("design.html", "Drawing review"),
)

STYLE = """
:root {
  color-scheme: light dark;
  --space: clamp(1rem, 4vw, 3rem);
  --half: calc(var(--space) / 2);
  --quarter: calc(var(--space) / 4);
}
* { box-sizing: border-box }
body { margin: 0; padding: var(--space); font: 1rem/1.5 system-ui, sans-serif }
h1 { margin: 0 0 var(--space); font: 700 clamp(2.5rem, 7vw, 5rem)/1.05 Blocksync, sans-serif;
     text-box: trim-both cap alphabetic }
h2, h3, ul, li, p { margin: 0; padding: 0 }
h2 { font-size: 1.25rem; line-height: 1.25 }
h3 { font-size: 1rem; line-height: 1.35 }
.collections { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--space) }
.collections + .collections { margin-block-start: var(--space) }
.collections > section { border-block-start: 2px solid; padding-block-start: var(--half); min-width: 0 }
section > p { margin-block: var(--quarter) var(--half) }
ul { list-style: none }
li + li { margin-block-start: var(--quarter) }
a { color: inherit; text-underline-offset: .17em }
.media-format { margin-block-start: var(--half) }
.media-format + .media-format { margin-block-start: var(--space) }
.media-preview { display: block; margin-block: var(--quarter); max-width: 100%; width: 100%;
                max-height: 14rem; object-fit: contain; object-position: left center }
.media-variants { display: flex; flex-wrap: wrap; gap: var(--quarter) var(--half); align-items: baseline }
.media-variants li { margin: 0 }
details { margin-block-start: var(--quarter) }
summary { cursor: pointer; width: fit-content }
details a { display: inline-block; margin-inline-end: var(--quarter) }
@media (min-width: 46.01rem) {
  nav.collections > section { display: grid; grid-template-rows: subgrid; grid-row: span 3; row-gap: 0 }
}
@media (max-width: 46rem) { .collections { grid-template-columns: repeat(2, minmax(0, 1fr)) } }
@media (max-width: 34rem) { .collections { grid-template-columns: minmax(0, 1fr) } }
"""


def proof_section(root, title, description, links):
    items = [f'<li><a href="{quote(name)}">{escape(label)}</a></li>'
             for name, label in links if (root / name).is_file()]
    if not items:
        return ''
    return f'<section><h2>{title}</h2><p>{description}</p><ul>{"".join(items)}</ul></section>'


def save_page(path, page):
    # Readers can keep this page open while a render refreshes the index.
    with TemporaryDirectory(dir=path.parent) as temp:
        staged = Path(temp, path.name)
        staged.write_text(page, encoding="utf-8")
        staged.replace(path)


def write_index(root):
    root.mkdir(exist_ok=True, parents=True)
    with FileLock(str(root / '.review-index.lock')):
        standard = [(f'proof/{name}', title) for name, title in proofs.BOOKS]
        family = [(f'proof/{name}', title) for name, title in FAMILY_BOOKS]
        # fgtools site collects the specimen at a stable URL in the packaged site.
        specimens = sorted((root / 'specimen').glob('*.pdf')) or [root / 'specimen.pdf']
        family.extend((path.relative_to(root).as_posix(), 'Print specimen') for path in specimens)
        browser = [(f'proof/{name}', title) for name, title in BROWSER_PROOFS]
        proofs_html = ''.join([
            proof_section(root, 'Standard proofs', 'Font.Garden editions for comparing families.', standard),
            proof_section(root, 'Blocksync family proofs', 'Reading pages for named weights and width extremes.', family),
            proof_section(root, 'Browser proofs', 'Inspect both axes, letter shapes and overlapping pairs.', browser),
        ])
        media_html = media_sections(root)
        sections = ''
        if proofs_html:
            sections += f'<nav class="collections" aria-label="Proofs">{proofs_html}</nav>'
        if media_html:
            sections += f'<div class="collections">{media_html}</div>'
        if not sections:
            sections = '<p>Build the first collection with <code>make proofs</code> or <code>make media</code>.</p>'

        fonts = sorted((root / 'proof').glob('*.ttf'))
        face = ''
        if fonts:
            src = quote(fonts[0].relative_to(root).as_posix())
            face = f'@font-face {{font-family:Blocksync;src:url("{src}");font-weight:400 900;font-display:swap}}'
        title = 'Blocksync proofs &amp; media'
        page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{face}{STYLE}</style></head>
<body><main><h1>{title}</h1>{sections}</main></body></html>
"""
        save_page(root / 'index.html', page)
        if (root / 'proof').is_dir():
            # Keep the original proof URL usable on disk, on localhost, and beneath the Pages project path.
            save_page(root / 'proof/index.html', page.replace('<title>', '<base href="../"><title>', 1))
    return root / 'index.html'


if __name__ == '__main__':
    project.show(write_index(project.load().root / 'output'))
