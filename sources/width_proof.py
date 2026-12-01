"""Build Blocksync's browser proofs, or collect the family proofs for the site."""
from argparse import ArgumentParser
from html import escape
import shutil
import tomllib
from urllib.parse import quote

from fgtools import project, proofs
from design_proof import write as write_design_proof
from review_index import BROWSER_PROOFS, FAMILY_BOOKS, write_index


def require_files(folder, names):
    missing = [str(folder / name) for name in names if not (folder / name).is_file()]
    if missing:
        raise SystemExit("Missing proof files:\n" + "\n".join(missing))


def write_widths(family, font, out):
    samples = tomllib.loads((family.sources / "proof-samples.toml").read_text())["sample"]
    lines = "".join(f"<p>{escape(sample['text'])}</p>" for sample in samples.values())
    sections = []
    for weight in (400, 700, 900):
        for width in (75, 100, 125):
            sections.append(f'<section style="--wght:{weight};--wdth:{width}">'
                            f"<h2>Weight {weight} · Width {width}</h2>{lines}</section>")
    (out / "widths.html").write_text(f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Blocksync · Width and weight</title>
<style>
@font-face {{font-family:Blocksync;src:url("{quote(font.name)}");font-weight:400 900;font-stretch:75% 125%}}
body {{margin:clamp(1rem,4vw,4rem);font:1rem system-ui;color:#151515}}
main {{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(23rem,100%),1fr));gap:2rem}}
section {{border-top:1px solid;padding-top:.5rem}} h2 {{font:500 1rem system-ui}}
p {{font:clamp(1.35rem,2.5vw,2rem)/1.3 Blocksync;margin:.5em 0;
font-variation-settings:"wght" var(--wght),"wdth" var(--wdth)}}
</style><h1>Blocksync</h1><main>{''.join(sections)}</main></html>""", encoding="utf-8")


def collect_site(out, font):
    site = out.parent / "site"
    target = site / "proof"
    require_files(target, (name for name, _ in proofs.BOOKS))
    extras = [name for name, _ in (*FAMILY_BOOKS, *BROWSER_PROOFS)] + [font.name]
    require_files(out, extras)
    for name in extras:
        destination = target / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out / name, destination)
    # Preserve the original site-root specimen and its relative font URL.
    for name in ("widths.html", font.name):
        shutil.copy2(out / name, site / name)
    return write_index(site)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--site", action="store_true", help="collect the built proofs after fgtools site")
    args = parser.parse_args()
    family = project.load()
    fonts = sorted((family.fonts / "variable").glob("*.ttf"))
    if len(fonts) != 1:
        raise SystemExit(f"Expected one Blocksync variable TTF in {family.fonts / 'variable'}, found {len(fonts)}.")
    font = fonts[0]
    out = family.root / "output/proof"
    if args.site:
        print(collect_site(out, font))
        return
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy2(font, out / font.name)
    write_widths(family, font, out)
    write_design_proof(font, out)
    require_files(out, (name for name, _ in (*proofs.BOOKS, *FAMILY_BOOKS, *BROWSER_PROOFS)))
    project.show(write_index(out.parent))


if __name__ == "__main__":
    main()
