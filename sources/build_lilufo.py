#!/usr/bin/env python3
"""Build Blocksync from its canonical `.lilufo/` source via `gftools builder`.

Lowers `sources/Blocksync.lilufo/` into a temporary DesignSpace 5 + UFO 3 tree
(automatically resolving sparse deltas, missing orthogonal supports, and HOI peaks)
and hands off directly to the standard Google Fonts `gftools.builder` recipe.
"""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import yaml


def find_lilufo_bin() -> str:
    env_bin = os.environ.get("LILUFO_BIN")
    if env_bin and Path(env_bin).is_file():
        return env_bin
    sibling_release = Path(__file__).resolve().parents[2] / "lilufo" / "target" / "release" / "lilufo"
    if sibling_release.is_file():
        return str(sibling_release)
    sibling_debug = Path(__file__).resolve().parents[2] / "lilufo" / "target" / "debug" / "lilufo"
    if sibling_debug.is_file():
        return str(sibling_debug)
    on_path = shutil.which("lilufo")
    if on_path:
        return on_path
    raise SystemExit(
        "lilufo binary not found. Set LILUFO_BIN or install from https://github.com/fontgarden/lilufo"
    )


def main() -> None:
    source_dir = Path(__file__).resolve().parent
    config = yaml.safe_load((source_dir / "config.yaml").read_text(encoding="utf-8"))
    config.pop("recipe", None)
    config["outputDir"] = str((source_dir / config["outputDir"]).resolve())

    lilufo_src = source_dir / "Blocksync.lilufo"
    lilufo_bin = find_lilufo_bin()

    with tempfile.TemporaryDirectory(prefix="blocksync-lilufo-build-") as tmp:
        folder = Path(tmp).resolve()
        subprocess.run(
            [lilufo_bin, "export-designspace", str(lilufo_src), "-o", str(folder)],
            check=True,
        )
        designspace_files = sorted(folder.glob("*.designspace"))
        if not designspace_files:
            raise SystemExit(f"no .designspace emitted in {folder}")
        config["sources"] = [designspace_files[0].name]
        inner_config = folder / "config.yaml"
        inner_config.write_text(yaml.safe_dump(config, sort_keys=False), encoding="utf-8")
        env = os.environ.copy()
        venv_bin = str(Path(sys.executable).parent)
        env["PATH"] = f"{venv_bin}{os.pathsep}{env.get('PATH', '')}"
        subprocess.run(
            [sys.executable, "-m", "gftools.builder", str(inner_config)],
            env=env,
            check=True,
        )


if __name__ == "__main__":
    main()
