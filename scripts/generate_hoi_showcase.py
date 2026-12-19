#!/usr/bin/env python3
"""Generate `sources/Blocksync-HOI.lilufo/` from `sources/Blocksync.lilufo/`.

Demonstrates how `lilufo` builds a complex 5-axis variable font with advanced
Higher-Order Interpolation (HOI) in the SAME 11 JSON files (zero extra master
directories), avoiding the 15,000+ file UFO explosion of Roboto Flex / Amstelvar:

  - `wght` (400..900) + `wdth` (75..125): all 629 original Blocksync glyphs +
    non-linear cubic HOI optical shoulder lift along `wght`.
  - `ROUN` (0..50..100): Brutalist Sharp <-> Original Blocksync <-> Soft Pill
    via handle-only / corner-fillet sparse `deltas`.
  - `GRAD` (-100..0..100): Duplex zero-reflow Grade via counter-only sparse `deltas`.
  - `SYNC` (0..100): True Higher-Order Interpolation showcase:
      * Rigid `circular_arc` 90-degree rotation on `plus`, `asterisk`, `multiply`
        (0% midpoint shrinkage!).
      * Closed-loop `cubic_bezier` orbital counter wave on display letters
        (`O`, `B`, `D`, `P`, `R`, `A`, `zero`, `eight`, etc.) — mathematically
        impossible in 2-master linear `gvar` because `P0 == P1`.
"""

from __future__ import annotations

import json
import math
import subprocess
import tempfile
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SRC_LILUFO = ROOT / "sources" / "Blocksync.lilufo"
OUT_LILUFO = ROOT / "sources" / "Blocksync-HOI.lilufo"
LILUFO_BIN = ROOT.parent / "lilufo" / "target" / "debug" / "lilufo"


def clean(v: float) -> int | float:
    r = round(float(v), 2)
    if r == 0.0:
        return 0
    if abs(r - round(r)) < 1e-6:
        return int(round(r))
    return r


def intersect_rays(
    p0: list[float], c1: list[float], c2: list[float], p1: list[float]
) -> tuple[float, float] | None:
    """Intersect tangent ray `p0 -> c1` with `p1 -> c2` to find the corner vertex."""
    v1x, v1y = c1[0] - p0[0], c1[1] - p0[1]
    v2x, v2y = c2[0] - p1[0], c2[1] - p1[1]
    det = v1x * (-v2y) - v1y * (-v2x)
    if abs(det) < 1e-6:
        return None
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    t = (dx * (-v2y) - dy * (-v2x)) / det
    u = (v1x * dy - v1y * dx) / det
    if 0.65 <= t <= 3.5 and 0.65 <= u <= 3.5:
        return (p0[0] + t * v1x, p0[1] + t * v1y)
    return None


def add_roun_deltas(glyph: dict[str, Any]) -> bool:
    """Add sparse handle-only deltas for `ROUN=0` (Brutalist Sharp) and `ROUN=100` (Soft Pill)."""
    contours = glyph["origin"].get("contours", [])
    if not contours:
        return False

    sharp_nodes: dict[str, list[int | float]] = {}
    soft_nodes: dict[str, list[int | float]] = {}

    for contour in contours:
        cid = contour["id"]
        segs = contour["segments"]
        if len(segs) < 3:
            continue

        # Build list of on-curve endpoints per segment index.
        start_pt = segs[0][2] if segs[0][0] == "M" else None
        if start_pt is None:
            continue

        prev_id = segs[0][1]
        prev_pt = start_pt

        for seg in segs[1:]:
            op = seg[0]
            if op == "C":
                nid, c1, c2, end = seg[1], seg[2], seg[3], seg[4]
                v = intersect_rays(prev_pt, c1, c2, end)
                if v is not None:
                    vx, vy = v
                    # ROUN=0 (Brutalist Sharp): push both handles 96% to corner vertex V.
                    s_c1 = [prev_pt[0] + 0.96 * (vx - prev_pt[0]), prev_pt[1] + 0.96 * (vy - prev_pt[1])]
                    s_c2 = [end[0] + 0.96 * (vx - end[0]), end[1] + 0.96 * (vy - end[1])]
                    # ROUN=100 (Soft Pill): relax handles smoothly toward chord (0.40 of corner ray).
                    p_c1 = [prev_pt[0] + 0.40 * (vx - prev_pt[0]), prev_pt[1] + 0.40 * (vy - prev_pt[1])]
                    p_c2 = [end[0] + 0.40 * (vx - end[0]), end[1] + 0.40 * (vy - end[1])]

                    d_s1 = [clean(s_c1[0] - c1[0]), clean(s_c1[1] - c1[1])]
                    d_s2 = [clean(s_c2[0] - c2[0]), clean(s_c2[1] - c2[1])]
                    d_p1 = [clean(p_c1[0] - c1[0]), clean(p_c1[1] - c1[1])]
                    d_p2 = [clean(p_c2[0] - c2[0]), clean(p_c2[1] - c2[1])]

                    if d_s1 != [0, 0]:
                        sharp_nodes[f"{cid}.{prev_id}.out"] = d_s1
                    if d_s2 != [0, 0]:
                        sharp_nodes[f"{cid}.{nid}.in"] = d_s2
                    if d_p1 != [0, 0]:
                        soft_nodes[f"{cid}.{prev_id}.out"] = d_p1
                    if d_p2 != [0, 0]:
                        soft_nodes[f"{cid}.{nid}.in"] = d_p2

                prev_id, prev_pt = nid, end
            elif op == "L":
                prev_id, prev_pt = seg[1], seg[2]
            elif op == "Z" and len(seg) == 3:
                c1, c2 = seg[1], seg[2]
                end = start_pt
                nid = segs[0][1]
                v = intersect_rays(prev_pt, c1, c2, end)
                if v is not None:
                    vx, vy = v
                    s_c1 = [prev_pt[0] + 0.96 * (vx - prev_pt[0]), prev_pt[1] + 0.96 * (vy - prev_pt[1])]
                    s_c2 = [end[0] + 0.96 * (vx - end[0]), end[1] + 0.96 * (vy - end[1])]
                    p_c1 = [prev_pt[0] + 0.40 * (vx - prev_pt[0]), prev_pt[1] + 0.40 * (vy - prev_pt[1])]
                    p_c2 = [end[0] + 0.40 * (vx - end[0]), end[1] + 0.40 * (vy - end[1])]

                    d_s1 = [clean(s_c1[0] - c1[0]), clean(s_c1[1] - c1[1])]
                    d_s2 = [clean(s_c2[0] - c2[0]), clean(s_c2[1] - c2[1])]
                    d_p1 = [clean(p_c1[0] - c1[0]), clean(p_c1[1] - c1[1])]
                    d_p2 = [clean(p_c2[0] - c2[0]), clean(p_c2[1] - c2[1])]

                    if d_s1 != [0, 0]:
                        sharp_nodes[f"{cid}.{prev_id}.out"] = d_s1
                    if d_s2 != [0, 0]:
                        sharp_nodes[f"{cid}.{nid}.in"] = d_s2
                    if d_p1 != [0, 0]:
                        soft_nodes[f"{cid}.{prev_id}.out"] = d_p1
                    if d_p2 != [0, 0]:
                        soft_nodes[f"{cid}.{nid}.in"] = d_p2

    if not sharp_nodes and not soft_nodes:
        return False

    samples = glyph.setdefault("samples", [])
    if sharp_nodes:
        samples.append(
            {
                "id": "roun_sharp",
                "at": {"ROUN": 0},
                "support": {"ROUN": [0, 0, 50]},
                "deltas": {"nodes": sharp_nodes},
            }
        )
    if soft_nodes:
        samples.append(
            {
                "id": "roun_soft",
                "at": {"ROUN": 100},
                "support": {"ROUN": [50, 100, 100]},
                "deltas": {"nodes": soft_nodes},
            }
        )
    return True


def add_grad_deltas(glyph: dict[str, Any]) -> bool:
    """Add duplex zero-reflow `GRAD` (-100..0..100) using counter-only sparse `deltas`."""
    contours = glyph["origin"].get("contours", [])
    light_nodes: dict[str, list[int | float]] = {}
    heavy_nodes: dict[str, list[int | float]] = {}

    for contour in contours:
        if contour.get("role") != "counter":
            continue
        cid = contour["id"]
        on_pts = []
        for seg in contour["segments"]:
            if seg[0] in ("M", "L"):
                on_pts.append((seg[1], seg[2]))
            elif seg[0] == "C":
                on_pts.append((seg[1], seg[4]))
        if len(on_pts) < 3:
            continue
        xs = [p[0] for _, p in on_pts]
        ys = [p[1] for _, p in on_pts]
        half_w = 0.5 * (max(xs) - min(xs))
        half_h = 0.5 * (max(ys) - min(ys))
        if half_w < 38 or half_h < 38:
            continue
        cx = 0.5 * (min(xs) + max(xs))
        cy = 0.5 * (min(ys) + max(ys))

        for nid, pt in on_pts:
            # Heavy grade (+100): shrink counter 22% inward (max 34u) without touching outer width!
            hx = max(-34.0, min(34.0, -0.22 * (pt[0] - cx)))
            hy = max(-28.0, min(28.0, -0.18 * (pt[1] - cy)))
            # Light grade (-100): open counter 15% outward (max 24u) safely inside strokes!
            lx = max(-24.0, min(24.0, 0.15 * (pt[0] - cx)))
            ly = max(-20.0, min(20.0, 0.12 * (pt[1] - cy)))

            hd = [clean(hx), clean(hy)]
            ld = [clean(lx), clean(ly)]
            if hd != [0, 0]:
                heavy_nodes[f"{cid}.{nid}"] = hd
            if ld != [0, 0]:
                light_nodes[f"{cid}.{nid}"] = ld

    if not heavy_nodes and not light_nodes:
        return False

    samples = glyph.setdefault("samples", [])
    if light_nodes:
        samples.append(
            {
                "id": "grad_light",
                "at": {"GRAD": -100},
                "support": {"GRAD": [-100, -100, 0]},
                "deltas": {"nodes": light_nodes},
            }
        )
    if heavy_nodes:
        samples.append(
            {
                "id": "grad_heavy",
                "at": {"GRAD": 100},
                "support": {"GRAD": [0, 100, 100]},
                "deltas": {"nodes": heavy_nodes},
            }
        )
    return True


def rotate_pt_cw_90(pt: list[float], cx: float, cy: float) -> list[int | float]:
    dx = pt[0] - cx
    dy = pt[1] - cy
    return [clean(cx + dy), clean(cy - dx)]


def add_sync_circular_arc_hoi(glyph: dict[str, Any]) -> bool:
    """Add exact 90-degree rigid `circular_arc` rotation along `SYNC: 0..100`."""
    contours = glyph["origin"].get("contours", [])
    if len(contours) != 1:
        return False
    contour = contours[0]
    cid = contour["id"]
    all_pts = []
    for seg in contour["segments"]:
        if seg[0] in ("M", "L"):
            all_pts.append(seg[2])
        elif seg[0] == "C":
            all_pts.append(seg[4])
    if not all_pts:
        return False
    xs = [p[0] for p in all_pts]
    ys = [p[1] for p in all_pts]
    cx = clean(0.5 * (min(xs) + max(xs)))
    cy = clean(0.5 * (min(ys) + max(ys)))

    rot_rows: dict[str, list[list[int | float]]] = {}
    for seg in contour["segments"]:
        op = seg[0]
        if op in ("M", "L"):
            rot_rows[seg[1]] = [rotate_pt_cw_90(seg[2], cx, cy)]
        elif op == "C":
            rot_rows[seg[1]] = [
                rotate_pt_cw_90(seg[2], cx, cy),
                rotate_pt_cw_90(seg[3], cx, cy),
                rotate_pt_cw_90(seg[4], cx, cy),
            ]
        elif op == "Z" and len(seg) > 1:
            rot_rows["Z"] = [rotate_pt_cw_90(c, cx, cy) for c in seg[1:]]

    glyph.setdefault("samples", []).append(
        {
            "id": "sync_rot90",
            "at": {"SYNC": 100},
            "contours": {cid: rot_rows},
        }
    )
    glyph.setdefault("trajectories", []).append(
        {
            "id": "sync_circular_arc_90",
            "axis": "SYNC",
            "span": [{"SYNC": 0}, {"SYNC": 100}],
            "targets": [f"{cid}.*"],
            "frame": "world",
            "handle_policy": "explicit",
            "curve": {
                "kind": "circular_arc",
                "center": [cx, cy],
                "direction": "cw",
            },
            "timing": "linear",
        }
    )
    return True


def add_sync_orbital_counter_hoi(glyph: dict[str, Any]) -> bool:
    """Add closed-loop `cubic_bezier` orbital counter HOI along `SYNC: 0..100`.

    Because `P0 == P1` at `SYNC=0` and `SYNC=100`, linear 2-master interpolation
    would produce ZERO motion; HOI sweeps the counter through a smooth 2D S-orbit!
    """
    contours = glyph["origin"].get("contours", [])
    controls: dict[str, list[list[int | float]]] = {}
    targets: list[str] = []

    for idx, contour in enumerate(contours):
        if contour.get("role") != "counter":
            continue
        cid = contour["id"]
        sign = 1.0 if idx % 2 == 1 else -1.0
        on_pts = []
        for seg in contour["segments"]:
            if seg[0] in ("M", "L"):
                on_pts.append((seg[1], seg[2]))
            elif seg[0] == "C":
                on_pts.append((seg[1], seg[4]))
        if len(on_pts) < 3:
            continue
        xs = [p[0] for _, p in on_pts]
        ys = [p[1] for _, p in on_pts]
        if (max(xs) - min(xs)) < 70 or (max(ys) - min(ys)) < 70:
            continue

        # Smooth orbital loop control offsets: swings (+38, +28) then (-38, -28) and returns home!
        dx1, dy1 = 38.0 * sign, 28.0 * sign
        dx2, dy2 = -38.0 * sign, -28.0 * sign
        for nid, pt in on_pts:
            addr = f"{cid}.{nid}"
            targets.append(addr)
            controls[addr] = [
                [clean(pt[0] + dx1), clean(pt[1] + dy1)],
                [clean(pt[0] + dx2), clean(pt[1] + dy2)],
            ]

    if not controls:
        return False

    # Pin endpoint SYNC=100 so `export_designspace` includes the span upper boundary.
    glyph.setdefault("samples", []).append(
        {
            "id": "sync_loop_end",
            "at": {"SYNC": 100},
            "support": {"SYNC": [0, 100, 100]},
            "deltas": {"nodes": {}},
        }
    )
    glyph.setdefault("trajectories", []).append(
        {
            "id": "sync_counter_orbit",
            "axis": "SYNC",
            "span": [{"SYNC": 0}, {"SYNC": 100}],
            "targets": targets,
            "frame": "world",
            "handle_policy": "follow_node",
            "curve": {
                "kind": "cubic_bezier",
                "controls": controls,
            },
            "timing": "ease_in_out",
        }
    )
    return True


def add_wght_optical_hoi(glyph: dict[str, Any]) -> bool:
    """Add smooth chord-frame cubic HOI optical center lift along `wght` (400 -> 900)."""
    contours = glyph["origin"].get("contours", [])
    if len(contours) < 2:
        return False
    counter = next((c for c in contours if c.get("role") == "counter"), None)
    if counter is None:
        return False
    cid = counter["id"]
    controls: dict[str, list[list[int | float]]] = {}
    targets: list[str] = []
    for seg in counter["segments"]:
        if seg[0] in ("M", "L", "C"):
            nid = seg[1]
            addr = f"{cid}.{nid}"
            targets.append(addr)
            controls[addr] = [[0.33, 10], [0.67, 10]]
    if not controls:
        return False
    glyph.setdefault("trajectories", []).append(
        {
            "id": "wght_optical_counter_curve",
            "axis": "wght",
            "span": [{"wght": 400}, {"wght": 900}],
            "targets": targets,
            "frame": "chord",
            "handle_policy": "follow_node",
            "curve": {
                "kind": "cubic_bezier",
                "controls": controls,
            },
            "timing": "linear",
        }
    )
    return True


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="blocksync-hoi-gen-") as tmp:
        packed = Path(tmp) / "base.lilufo.json"
        subprocess.run(
            [str(LILUFO_BIN), "pack", str(SRC_LILUFO), "-o", str(packed)],
            check=True,
        )
        doc = json.loads(packed.read_text(encoding="utf-8"))

        # Update family identity cleanly so both fonts can be installed side by side!
        doc["font"]["family_name"] = "Blocksync HOI"
        doc["font"]["compile_policy"]["hoi_max_error_units"] = 1.0

        # Add 3 showcase axes (`ROUN`, `GRAD`, `SYNC`) to `axes.json`!
        doc["axes"]["axes"].extend(
            [
                {
                    "tag": "ROUN",
                    "name": "Roundness",
                    "kind": "continuous",
                    "hidden": False,
                    "min": 0,
                    "default": 50,
                    "max": 100,
                },
                {
                    "tag": "GRAD",
                    "name": "Grade",
                    "kind": "continuous",
                    "hidden": False,
                    "min": -100,
                    "default": 0,
                    "max": 100,
                },
                {
                    "tag": "SYNC",
                    "name": "Sync HOI",
                    "kind": "continuous",
                    "hidden": False,
                    "min": 0,
                    "default": 0,
                    "max": 100,
                },
            ]
        )

        # Keep base instances clean with explicit defaults for new axes.
        for inst in doc["axes"].get("instances", []):
            if isinstance(inst.get("at"), dict):
                inst["at"].setdefault("ROUN", 50)
                inst["at"].setdefault("GRAD", 0)
                inst["at"].setdefault("SYNC", 0)

        doc["axes"]["instances"].extend(
            [
                {"name": "Brutalist Sharp", "at": {"wght": 400, "wdth": 100, "ROUN": 0, "GRAD": 0, "SYNC": 0}},
                {"name": "Soft Pill", "at": {"wght": 400, "wdth": 100, "ROUN": 100, "GRAD": 0, "SYNC": 0}},
                {"name": "Heavy Grade", "at": {"wght": 400, "wdth": 100, "ROUN": 50, "GRAD": 100, "SYNC": 0}},
                {"name": "Sync Mid-Arc", "at": {"wght": 400, "wdth": 100, "ROUN": 50, "GRAD": 0, "SYNC": 50}},
            ]
        )

        roun_count = 0
        grad_count = 0
        arc_count = 0
        orbit_count = 0
        wght_hoi_count = 0

        arc_glyphs = {"plus", "asterisk", "multiply"}
        orbit_glyphs = {"A", "B", "D", "O", "P", "Q", "R", "zero", "four", "six", "eight", "nine"}
        wght_hoi_glyphs = {"O", "zero", "D", "B", "eight"}

        for gname, glyph in doc["glyphs"].items():
            if add_roun_deltas(glyph):
                roun_count += 1
            if add_grad_deltas(glyph):
                grad_count += 1
            if gname in arc_glyphs and add_sync_circular_arc_hoi(glyph):
                arc_count += 1
            if gname in orbit_glyphs and add_sync_orbital_counter_hoi(glyph):
                orbit_count += 1
            if gname in wght_hoi_glyphs and add_wght_optical_hoi(glyph):
                wght_hoi_count += 1

        doc["design_md"] = (
            "# Blocksync HOI — 5-Axis Complex Variable & HOI Showcase\n\n"
            "Generated directly from `Blocksync.lilufo` in the **same 11 JSON files** "
            "(zero new master directories, zero `build_interpolation.py` script).\n\n"
            f"- `ROUN` (0–50–100): sparse handle-only deltas on **{roun_count}** base glyphs "
            "(inherited across all 489 component glyphs).\n"
            f"- `GRAD` (-100–0–100): duplex zero-reflow counter-only sparse deltas on **{grad_count}** base glyphs.\n"
            f"- `SYNC` (0–100): rigid `circular_arc` 90° HOI rotation on **{arc_count}** geometric symbols "
            f"+ closed-loop `cubic_bezier` orbital counter HOI on **{orbit_count}** display glyphs.\n"
            f"- `wght` (400–900): chord-frame `cubic_bezier` optical counter curve on **{wght_hoi_count}** key bowls.\n"
        )

        out_json = Path(tmp) / "blocksync-hoi.lilufo.json"
        out_json.write_text(json.dumps(doc), encoding="utf-8")

        if OUT_LILUFO.exists():
            import shutil

            shutil.rmtree(OUT_LILUFO)

        subprocess.run(
            [str(LILUFO_BIN), "split", str(out_json), "-o", str(OUT_LILUFO)],
            check=True,
        )
        subprocess.run([str(LILUFO_BIN), "check", str(OUT_LILUFO)], check=True)
        print(
            f"Generated {OUT_LILUFO}: ROUN={roun_count}, GRAD={grad_count}, "
            f"SYNC_arc={arc_count}, SYNC_orbit={orbit_count}, wght_HOI={wght_hoi_count}"
        )


if __name__ == "__main__":
    main()
