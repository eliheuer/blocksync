# Sources

Active `lilufo` ([fontgarden/lilufo](https://github.com/fontgarden/lilufo)) sources:

- `Blocksync.lilufo/` — Active 2-axis (`wght`, `wdth`) Google Fonts release source (11 files, 2.3 MB, 629 glyphs).
  `config.yaml` invokes `build_lilufo.py`, which lowers `Blocksync.lilufo/` (automatically synthesizing the normal-width Bold and Black variation supports) and hands off to `gftools builder`.
- `Blocksync-HOI.lilufo/` — 5-axis (`wght`, `wdth`, `ROUN`, `GRAD`, `SYNC`) complex variable and Higher-Order Interpolation showcase (12 files, 2.7 MB, 629 glyphs), regenerated via `scripts/generate_hoi_showcase.py` and compiled directly with `lilufo compile` + `fontc`.

Archived reference sources (not part of the active build):

- `archive/ufo-legacy/` — Previous 7-master UFO 3 + `Blocksync.designspace` tree (4,837 files, 19.1 MB), `build_interpolation.py`, and `instance_ufos/`.
- `archive/*.glyphs` — Older Glyphs source snapshots.
