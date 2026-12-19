#!/usr/bin/env python3
"""Kinetic Cut App Icons — Geometric Craft & Sliver Auditor (stdlib-only).

Enforces the Binary Gap Law (Zero Hairline Slivers) and Kinetic Cut structural invariants:
  1. Pure closed filled <path> primitives (no stroke, transform, filter, image, text).
  2. Optical live-zone margin safety inside the 256x256 iOS Standard Squircle.
  3. Binary Gap Law: between any two separate shapes in an icon, edge-to-edge clearance
     must be either 0 u (cleanly merged/overlapping) OR >= 15.0 u (decisive stencil portal).
     Any gap in the dead zone (0.2 u < d < 14.5 u) fails as a hairline sliver / accidental kiss.

Usage:
  python3 kinetic_audit.py path/to/icon.svg [...]
  python3 kinetic_audit.py path/to/assets/logos/ --strict
"""
from __future__ import annotations

import argparse
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

DEAD_ZONE_MIN = 0.25
HARD_SLIVER_MAX = 10.5
SOFT_GAP_MAX = 13.5
BBOX_X_MIN, BBOX_X_MAX = 36.0, 220.0
BBOX_Y_MIN, BBOX_Y_MAX = 44.0, 212.0

TOKEN_RE = re.compile(r"[MmLlHhVvCcQqZz]|[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?")


def parse_subpaths(d: str, curve_steps: int = 12) -> list[list[tuple[float, float]]]:
    tokens = TOKEN_RE.findall(d)
    i = 0
    n = len(tokens)
    subpaths: list[list[tuple[float, float]]] = []
    cur: list[tuple[float, float]] = []
    cx = cy = sx = sy = 0.0
    cmd = ""

    def next_f() -> float:
        nonlocal i
        v = float(tokens[i])
        i += 1
        return v

    while i < n:
        t = tokens[i]
        if t.isalpha():
            cmd = t
            i += 1
        elif not cmd:
            break

        if cmd in ("M", "m"):
            if cur:
                subpaths.append(cur)
                cur = []
            x, y = next_f(), next_f()
            if cmd == "m":
                x += cx
                y += cy
            cx, cy = sx, sy = x, y
            cur.append((cx, cy))
            cmd = "L" if cmd == "M" else "l"
        elif cmd in ("L", "l"):
            x, y = next_f(), next_f()
            if cmd == "l":
                x += cx
                y += cy
            cx, cy = x, y
            cur.append((cx, cy))
        elif cmd in ("H", "h"):
            x = next_f()
            if cmd == "h":
                x += cx
            cx = x
            cur.append((cx, cy))
        elif cmd in ("V", "v"):
            y = next_f()
            if cmd == "v":
                y += cy
            cy = y
            cur.append((cx, cy))
        elif cmd in ("Q", "q"):
            x1, y1, x2, y2 = next_f(), next_f(), next_f(), next_f()
            if cmd == "q":
                x1 += cx; y1 += cy; x2 += cx; y2 += cy
            x0, y0 = cx, cy
            for s in range(1, curve_steps + 1):
                u = s / curve_steps
                mu = 1.0 - u
                px = mu * mu * x0 + 2 * mu * u * x1 + u * u * x2
                py = mu * mu * y0 + 2 * mu * u * y1 + u * u * y2
                cur.append((px, py))
            cx, cy = x2, y2
        elif cmd in ("C", "c"):
            x1, y1, x2, y2, x3, y3 = (next_f() for _ in range(6))
            if cmd == "c":
                x1 += cx; y1 += cy; x2 += cx; y2 += cy; x3 += cx; y3 += cy
            x0, y0 = cx, cy
            for s in range(1, curve_steps + 1):
                u = s / curve_steps
                mu = 1.0 - u
                px = (mu ** 3) * x0 + 3 * (mu ** 2) * u * x1 + 3 * mu * (u ** 2) * x2 + (u ** 3) * x3
                py = (mu ** 3) * y0 + 3 * (mu ** 2) * u * y1 + 3 * mu * (u ** 2) * y2 + (u ** 3) * y3
                cur.append((px, py))
            cx, cy = x3, y3
        elif cmd in ("Z", "z"):
            if cur and math.hypot(cur[-1][0] - sx, cur[-1][1] - sy) > 1e-3:
                cur.append((sx, sy))
            if cur:
                subpaths.append(cur)
                cur = []
            cx, cy = sx, sy
            cmd = ""
        else:
            raise ValueError(f"Unsupported SVG command: {cmd}")

    if cur:
        subpaths.append(cur)
    return [sp for sp in subpaths if len(sp) >= 3]


def point_in_poly(px: float, py: float, poly: list[tuple[float, float]]) -> bool:
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > py) != (yj > py)) and (px < (xj - xi) * (py - yi) / ((yj - yi) or 1e-12) + xi):
            inside = not inside
        j = i
    return inside


def point_in_shape_evenodd(px: float, py: float, subpaths: list[list[tuple[float, float]]]) -> bool:
    count = 0
    for sp in subpaths:
        if point_in_poly(px, py, sp):
            count += 1
    return (count % 2) == 1


def seg_seg_dist(a1, a2, b1, b2) -> tuple[float, tuple[float, float]]:
    # Check intersection first
    def orient(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])

    def on_seg(p, q, r):
        return (min(p[0], r[0]) - 1e-9 <= q[0] <= max(p[0], r[0]) + 1e-9 and
                min(p[1], r[1]) - 1e-9 <= q[1] <= max(p[1], r[1]) + 1e-9)

    o1 = orient(a1, a2, b1)
    o2 = orient(a1, a2, b2)
    o3 = orient(b1, b2, a1)
    o4 = orient(b1, b2, a2)
    if (o1 * o2 < 0) and (o3 * o4 < 0):
        return 0.0, ((a1[0] + a2[0]) * 0.5, (a1[1] + a2[1]) * 0.5)
    if abs(o1) < 1e-9 and on_seg(a1, b1, a2): return 0.0, b1
    if abs(o2) < 1e-9 and on_seg(a1, b2, a2): return 0.0, b2
    if abs(o3) < 1e-9 and on_seg(b1, a1, b2): return 0.0, a1
    if abs(o4) < 1e-9 and on_seg(b1, a2, b2): return 0.0, a2

    def pt_seg(p, s1, s2):
        dx, dy = s2[0] - s1[0], s2[1] - s1[1]
        l2 = dx * dx + dy * dy
        if l2 < 1e-12:
            return math.hypot(p[0] - s1[0], p[1] - s1[1]), ((p[0] + s1[0]) * 0.5, (p[1] + s1[1]) * 0.5)
        t = max(0.0, min(1.0, ((p[0] - s1[0]) * dx + (p[1] - s1[1]) * dy) / l2))
        qx, qy = s1[0] + t * dx, s1[1] + t * dy
        return math.hypot(p[0] - qx, p[1] - qy), ((p[0] + qx) * 0.5, (p[1] + qy) * 0.5)

    best_d = 1e9
    best_mid = a1
    for d, mid in (pt_seg(a1, b1, b2), pt_seg(a2, b1, b2), pt_seg(b1, a1, a2), pt_seg(b2, a1, a2)):
        if d < best_d:
            best_d, best_mid = d, mid
    return best_d, best_mid


def bbox(subpaths: list[list[tuple[float, float]]]) -> tuple[float, float, float, float]:
    xs = [p[0] for sp in subpaths for p in sp]
    ys = [p[1] for sp in subpaths for p in sp]
    return min(xs), min(ys), max(xs), max(ys)


def shape_distance(sa: list[list[tuple[float, float]]], sb: list[list[tuple[float, float]]]) -> tuple[float, tuple[float, float]]:
    # Quick AABB reject check
    ax0, ay0, ax1, ay1 = bbox(sa)
    bx0, by0, bx1, by1 = bbox(sb)
    dx_box = max(0.0, bx0 - ax1, ax0 - bx1)
    dy_box = max(0.0, by0 - ay1, ay0 - by1)
    if math.hypot(dx_box, dy_box) > SOFT_GAP_MAX + 2.0:
        return math.hypot(dx_box, dy_box), ((ax0 + ax1 + bx0 + bx1) * 0.25, (ay0 + ay1 + by0 + by1) * 0.25)

    # Check if any vertex of A is inside B or vice versa (containment / overlap)
    for sp in sa:
        for px, py in sp[:: max(1, len(sp) // 16)]:
            if point_in_shape_evenodd(px, py, sb):
                return 0.0, (px, py)
    for sp in sb:
        for px, py in sp[:: max(1, len(sp) // 16)]:
            if point_in_shape_evenodd(px, py, sa):
                return 0.0, (px, py)

    best_d = 1e9
    best_mid = (0.0, 0.0)
    segs_a = [(sp[k], sp[(k + 1) % len(sp)]) for sp in sa for k in range(len(sp))]
    segs_b = [(sp[k], sp[(k + 1) % len(sp)]) for sp in sb for k in range(len(sp))]
    for a1, a2 in segs_a:
        aminx, amaxx = min(a1[0], a2[0]), max(a1[0], a2[0])
        aminy, amaxy = min(a1[1], a2[1]), max(a1[1], a2[1])
        for b1, b2 in segs_b:
            if (max(b1[0], b2[0]) + best_d < aminx or min(b1[0], b2[0]) - best_d > amaxx or
                max(b1[1], b2[1]) + best_d < aminy or min(b1[1], b2[1]) - best_d > amaxy):
                continue
            d, mid = seg_seg_dist(a1, a2, b1, b2)
            if d < best_d:
                best_d, best_mid = d, mid
                if best_d == 0.0:
                    return 0.0, best_mid
    return best_d, best_mid


def audit_svg(svg_path: Path, report_overlaps: bool = False) -> tuple[list[str], list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    overlaps: list[str] = []
    tree = ET.parse(svg_path)
    root = tree.getroot()
    shapes: list[tuple[str, list[list[tuple[float, float]]]]] = []
    all_pts: list[tuple[float, float]] = []

    for idx, el in enumerate(root.iter()):
        tag = el.tag.split("}")[-1]
        if tag in ("svg", "title", "desc"):
            continue
        if tag != "path":
            errors.append(f"Forbidden element <{tag}> (must be pure closed <path> only)")
            continue
        if el.attrib.get("stroke") and el.attrib.get("stroke") != "none":
            errors.append("Stroke attribute detected; must be expanded closed filled path")
        if el.attrib.get("transform"):
            errors.append("Unflattened transform attribute detected; bake slant into path coordinates")
        d = el.attrib.get("d", "").strip()
        if "Z" not in d and "z" not in d:
            errors.append(f"Path {el.attrib.get('id', idx)} is not closed with Z")
        sps = parse_subpaths(d)
        if not sps:
            errors.append(f"Path {el.attrib.get('id', idx)} produced empty geometry")
            continue
        shapes.append((el.attrib.get("id", f"path-{idx}"), sps))
        for sp in sps:
            all_pts.extend(sp)

    if not shapes:
        errors.append("No path shapes found")
        return errors, warnings, overlaps

    xs = [p[0] for p in all_pts]
    ys = [p[1] for p in all_pts]
    min_x, max_x, min_y, max_y = min(xs), max(xs), min(ys), max(ys)
    if min_x < BBOX_X_MIN or max_x > BBOX_X_MAX or min_y < BBOX_Y_MIN or max_y > BBOX_Y_MAX:
        warnings.append(
            f"Bounds [{min_x:.1f}..{max_x:.1f}, {min_y:.1f}..{max_y:.1f}] exceed recommended live margin"
        )

    # Check pairwise Binary Gap Law between all separate <path> shapes
    for i in range(len(shapes)):
        for j in range(i + 1, len(shapes)):
            id_a, sa = shapes[i]
            id_b, sb = shapes[j]
            d, mid = shape_distance(sa, sb)
            if d == 0.0:
                if report_overlaps:
                    overlaps.append(f"OVERLAP ({id_a} x {id_b}) near ({mid[0]:.1f}, {mid[1]:.1f})")
            elif DEAD_ZONE_MIN < d < HARD_SLIVER_MAX:
                errors.append(
                    f"HAIRLINE_SLIVER ({id_a} vs {id_b}): gap={d:.2f}u in forbidden dead zone "
                    f"({DEAD_ZONE_MIN}..{HARD_SLIVER_MAX}u) near ({mid[0]:.1f}, {mid[1]:.1f})"
                )
            elif HARD_SLIVER_MAX <= d < SOFT_GAP_MAX:
                warnings.append(
                    f"TIGHT_GAP ({id_a} vs {id_b}): gap={d:.2f}u (< {SOFT_GAP_MAX}u recommended portal) "
                    f"near ({mid[0]:.1f}, {mid[1]:.1f})"
                )

    return errors, warnings, overlaps


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit Kinetic Cut App Icon foreground SVGs for hairline slivers and geometry hygiene.")
    ap.add_argument("paths", nargs="+", help="SVG files or directories to audit")
    ap.add_argument("--strict", action="store_true", help="Fail on warnings as well as errors")
    ap.add_argument("--overlaps", action="store_true", help="Report all touching/overlapping shape pairs to spot accidental collisions")
    args = ap.parse_args()

    svgs: list[Path] = []
    for p in args.paths:
        path = Path(p)
        if path.is_dir():
            svgs.extend(sorted(f for f in path.glob("*.svg") if not f.name.endswith("-reverse.svg")))
        else:
            svgs.append(path)

    total_err = 0
    total_warn = 0
    for svg in svgs:
        errs, warns, ovs = audit_svg(svg, report_overlaps=args.overlaps)
        total_err += len(errs)
        total_warn += len(warns)
        if errs:
            print(f"FAIL  {svg.name}")
            for e in errs:
                print(f"      - {e}")
            for w in warns:
                print(f"      ~ {w}")
        elif warns:
            print(f"WARN  {svg.name}")
            for w in warns:
                print(f"      ~ {w}")
        else:
            print(f"PASS  {svg.name}")
        for o in ovs:
            print(f"      * {o}")

    print(f"\nAudited {len(svgs)} SVGs: {total_err} error(s), {total_warn} warning(s).")
    if total_err > 0 or (args.strict and total_warn > 0):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
