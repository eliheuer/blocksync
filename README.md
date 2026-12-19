# Blocksync

[![][Fontspector]](https://eliheuer.github.io/blocksync/fontspector/fontspector-report.html)
[![][Universal]](https://eliheuer.github.io/blocksync/fontspector/fontspector-report.html)
[![][Font File Checks]](https://eliheuer.github.io/blocksync/fontspector/fontspector-report.html)
[![][Outline Checks]](https://eliheuer.github.io/blocksync/fontspector/fontspector-report.html)
[![][Shaping]](https://eliheuer.github.io/blocksync/fontspector/fontspector-report.html)

[Fontspector]: https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Feliheuer%2Fblocksync%2Fgh-pages%2Fbadges%2Foverall.json
[Font File Checks]: https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Feliheuer%2Fblocksync%2Fgh-pages%2Fbadges%2FFontFileChecks.json
[Outline Checks]: https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Feliheuer%2Fblocksync%2Fgh-pages%2Fbadges%2FOutlineChecks.json
[Shaping]: https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Feliheuer%2Fblocksync%2Fgh-pages%2Fbadges%2FShapingChecks.json
[Universal]: https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Feliheuer%2Fblocksync%2Fgh-pages%2Fbadges%2FUniversalProfileChecks.json

![Sample Image](documentation/archive/drawbot/image-005.png)

## About

A block-like variable font designed and engineered by Eli Heuer.
In-development, not ready for use.

## Source Format (`lilufo`)

Blocksync uses **[lilufo](https://github.com/fontgarden/lilufo)** (*Language-Model & Interpolation-Optimized Little Unified Font Object*), an open, editor-agnostic JSON source format for OpenType variable fonts, Higher-Order Interpolation (HOI), and AI-assisted type engineering.

- **`sources/Blocksync.lilufo/`** (11 files, 2.3 MB): Active 2-axis (`wght`, `wdth`) release source covering all 629 glyphs.
  Replaces the archived 7-master UFO 3 / DesignSpace 5 tree (4,837 files, 19.1 MB) and eliminates the legacy `build_interpolation.py` midpoint workaround; builds cleanly through `gftools builder` (`sources/config.yaml` + `sources/build_lilufo.py`) or directly via `lilufo compile` + `fontc`.
- **`sources/Blocksync-HOI.lilufo/`** (12 files, 2.7 MB): 5-axis complex variable and Higher-Order Interpolation showcase (`wght`, `wdth`, `ROUN`, `GRAD`, `SYNC`) built on the same 629 glyphs with sparse deltas and 20 HOI trajectories (rigid `circular_arc` rotation and closed-loop `cubic_bezier` counter orbits), lowering via `lilufo compile` + `fontc` into 85 OpenType variation masters.
  Open [`documentation/lilufo-demo.html`](documentation/lilufo-demo.html) in a browser to scrub all 5 axes live, or view [`documentation/blocksync-hoi-proof.png`](documentation/blocksync-hoi-proof.png).
- **`sources/archive/`**: Archived legacy `.glyphs` snapshots and the previous UFO 3 / DesignSpace 5 sources (`sources/archive/ufo-legacy/`) kept for reference.

![Blocksync HOI 5-axis proof](documentation/blocksync-hoi-proof.png)

## Building

Install Python 3.13, Rust/Cargo and the system fontconfig headers (Linux). From the repository root run:

```sh
make setup
make build
make test
make proofs
```

The pinned Font.Garden tools build the variable font and 18 static proofs from the existing designspace. Blocksync uses the fontmake compiler with its original metadata step. The default fontc recipe produces only the variable font for this config. The family design and its inherited QA findings are in [CONTEXT.md](CONTEXT.md).

Open `output/index.html` for the proof and media index. It lists the standard and Blocksync PDF editions, the browser proofs, the print specimen, images, carousels and animations as they are rendered. The original `output/proof/index.html` address also works. To serve the files locally, run `python3 -m http.server 8770 --bind 127.0.0.1 --directory output` and open `http://127.0.0.1:8770/`.

Use `make index` to refresh the page from existing outputs. The pinned fgtools package supplies the index layout. Blocksync registers its extra PDFs and browser proofs in `documentation/media/brand.toml`. Each render command also refreshes it. With a built font, `make media NO_BUILD=1 FORMAT=weight-axis CANVAS=portrait` renders one animation. Use `FORMAT=images` for the image collection, `make specimen NO_BUILD=1` for the print specimen and `make proofs NO_BUILD=1` for the standard and family proofs. Run `make standard-proofs`, `make family-proofs`, or `make browser-proofs` to refresh one collection. Each accepts `NO_BUILD=1` with a built font. `make site` packages existing outputs in `output/site/`. Use `make release-site` for a full render. To rebuild the portrait edition of study 002 alone, run `make media NO_BUILD=1 FORMAT=002 CANVAS=portrait`. The full-site dispatch or a published release builds and publishes the complete bundle.

List layouts and canvases with `make formats`. To create a family study alongside the shared 002, run `make copy-format FORMAT=002 AS=blocksync-002`. Omit `AS` to customize 002 in this family. Edit the copied script in `documentation/media/videos/`.

CI updates the existing GitHub Pages branch after the checks pass on main. Release events attach the built fonts and reports to the tagged release.

Use `make runebender` to open the designspace in the native Runebender checkout at `~/GH/repos/runebender`. Set `RUNEBENDER_REPO` for another checkout location. Use `make queue` for draft candidates and `make status` for the source grade inventory. The [agent workflow](AGENTS.md) covers assignments, protected donors and independent review. The [Font.Garden guide](https://font.garden/docs/start/) describes the shared workflow.

## Google Fonts Release Work

The active release source path is `lilufo`, lowered into the standard `gftools builder` pipeline:

* `sources/config.yaml`
* `sources/build_lilufo.py`
* `sources/Blocksync.lilufo/` (see `sources/README.md`)

To compile directly to a variable `.ttf` with `lilufo` and `fontc`:

```sh
lilufo compile sources/Blocksync.lilufo -o fonts/variable/Blocksync\[wdth,wght\].ttf
lilufo compile sources/Blocksync-HOI.lilufo -o fonts/variable/Blocksync-HOI\[GRAD,ROUN,SYNC,wdth,wght\].ttf
```

Historical `.glyphs` files live in `sources/archive/` and the archived UFO 3 / DesignSpace 5 masters live in `sources/archive/ufo-legacy/`.
Neither archive is an active build input.
Agent-oriented release notes and reusable Google Fonts workflow guidance live in `AGENTS.md`, `GF_READINESS.md`, and `.agents/`.

Start future low-token Google Fonts release passes with:

* `.agents/README.md`
* `.agents/google-fonts-onboarding-checklists.md`
* `.agents/google-fonts-official-reference-map.md`

## Changelog

**26 September 2022. Version 0.1**
- Hello World

## License

This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org

## Repository Layout

This font repository structure is inspired by [Unified Font Repository v0.3](https://github.com/unified-font-repository/Unified-Font-Repository), modified for the [Google Fonts workflow](https://github.com/googlefonts/googlefonts-project-template).
