#!/usr/bin/env python3
"""Compose an editable SVG from a flat mark and a separate square material."""
import argparse
import re
from pathlib import Path
import xml.etree.ElementTree as ET

HOME = Path(__file__).resolve().parents[1]
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
MARK = {"svg", "g", "title", "desc", "path"}
BASE = MARK | {"defs", "linearGradient", "radialGradient", "stop", "rect", "circle", "ellipse"}
KEYS = set(("viewBox width height role aria-label aria-labelledby id fill fill-rule d transform x y rx ry "
            "cx cy r x1 y1 x2 y2 gradientUnits gradientTransform offset stop-color stop-opacity "
            "opacity fill-opacity").split())
URL = re.compile(r"url\(#([\w.-]+)\)")


def layer(source, role):
    background = role == "background"
    xml = source.read_text(encoding="utf-8")
    if re.search(r"<!DOCTYPE|<!ENTITY|<\?xml-stylesheet", xml, re.I):
        raise ValueError("Use a self-contained SVG")
    doc = ET.fromstring(xml)
    if doc.tag != f"{{{NS}}}svg" or doc.get("viewBox", "").split() != ["0", "0", "256", "256"]:
        raise ValueError(f"{source.name}: expected a 0 0 256 256 SVG")
    if set(doc.attrib) - {"width","height","viewBox","role","aria-label","aria-labelledby"}:
        raise ValueError("Move presentation attributes inside the SVG")
    group = ET.Element("g", id=role)
    ids, refs = set(), set()
    for el in doc.iter():
        tag = el.tag.removeprefix(f"{{{NS}}}")
        if tag not in (BASE if background else MARK) or set(el.attrib) - KEYS:
            raise ValueError(f"Unsupported element or attribute on {tag}")
        if tag == "svg" and el is not doc:
            raise ValueError("Nested SVG")
        if not background and tag in {"path", "g"}:
            if set(el.attrib) - {"id","fill","fill-rule","transform","d"}:
                raise ValueError("Keep material effects on the background")
            if tag == "path" and not re.fullmatch(r"#[a-fA-F0-9]{6}", el.get("fill", "")):
                raise ValueError("Explicit six-digit path fills required")
        if "id" in el.attrib:
            key = el.get("id")
            if key in ids or not re.fullmatch(r"[\w.-]+", key):
                raise ValueError("Invalid or repeated id")
            ids.add(key)
            el.set("id", role + "-" + key)
        for key, value in el.items():
            if "url(" in value.lower():
                match = URL.fullmatch(value)
                if not background or key != "fill" or not match:
                    raise ValueError("Only local background paint servers are supported")
                refs.add(match[1])
                el.set(key, f"url(#{role}-{match[1]})")
    if refs - ids:
        raise ValueError("Unresolved paint server")
    for child in doc:
        if child.tag not in (f"{{{NS}}}title", f"{{{NS}}}desc"):
            group.append(child)
    if not len(group) or (not background and not list(group.iter(f"{{{NS}}}path"))):
        raise ValueError("Missing artwork")
    return group


def compose(mark, base, rounded=False):
    root = ET.Element("svg", viewBox="0 0 256 256", width="1024", height="1024")
    ET.SubElement(root, "title").text = f"{mark.stem} on {base.stem}"
    container = root
    if rounded:
        clip = ET.SubElement(ET.SubElement(root, "defs"), "clipPath", id="preview")
        # Apple iOS / macOS Standard Squircle (256x256, radius 22.37% = 57.3px, corner smoothing 60%)
        ET.SubElement(
            clip,
            "path",
            d="M0 91.68C0 59.589 0 43.5435 6.24533 31.2863C11.7389 20.5047 20.5047 11.7389 31.2863 6.24533C43.5435 0 59.589 0 91.68 0H164.32C196.411 0 212.457 0 224.714 6.24533C235.495 11.7389 244.261 20.5047 249.755 31.2863C256 43.5435 256 59.589 256 91.68V164.32C256 196.411 256 212.457 249.755 224.714C244.261 235.495 235.495 244.261 224.714 249.755C212.457 256 196.411 256 164.32 256H91.68C59.589 256 43.5435 256 31.2863 249.755C20.5047 244.261 11.7389 235.495 6.24533 224.714C0 212.457 0 196.411 0 164.32V91.68Z",
        )
        container = ET.SubElement(root, "g", {"clip-path":"url(#preview)"})
    bg = layer(base, "background")
    fg = layer(mark, "foreground")
    if any(el.get("id") == "background-foreground-ink" for el in bg.iter()):
        for el in fg.iter(f"{{{NS}}}path"):
            el.set("fill", "url(#background-foreground-ink)")
    container.append(bg)
    container.append(fg)
    ET.indent(root)
    return ET.tostring(root, encoding="unicode") + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mark", type=Path)
    parser.add_argument("--base", required=True, help="Preset name in presets/bases or path to SVG")
    parser.add_argument("--rounded", action="store_true", help="Preview mask only")
    parser.add_argument("-o", "--output", type=Path, required=True)
    args = parser.parse_args()
    base = Path(args.base) if args.base.endswith(".svg") else HOME / "presets/bases" / (args.base + ".svg")
    try:
        svg = compose(args.mark, base, args.rounded)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as f:
            f.write(svg)
    except (OSError, ValueError, ET.ParseError) as exc:
        parser.error(str(exc))
