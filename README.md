# Kinetic Cut App Icons

[Preview the collection](https://intobrand.design/app-icons/kinetic-cut) · [Asset guide](references/assets.md) · [License](LICENSE.txt)

## Install the style skill

```sh
npx skills add intobrand/kinetic-cut-app-icons
```

Choose your agent when prompted. For the artwork alone, browse [assets](assets/) or download the [asset pack](https://intobrand.design/kinetic-cut-app-icons.zip).

## Version 1.3.0

A logo-grade, modular layered App Icon system built on `10°` forward-slanted kinetic geometry, sculptural `17 u` expanded ribbons, Framed-Core brand-mark archetypes (`Orbital Cradle`, `Diagonal Portal Brackets`, and `Fractured Architectural Shell`), and strict zero-sliver vector craft—paired with seven single-layer iOS Standard Squircle bases (`Black` default, `Ceramic White`, plus `Red`, `Yellow`, `Blue`, `Green`, and `Prism` (dark obsidian with translucent iridescent rainbow inner rim and matching rainbow icon ink)).

Version `1.3.0` includes **50 original logo-grade designs** (`100` transparent foreground SVGs in dark/light polarity, `50/50` passing `kinetic_audit.py --strict`), **7 interchangeable `256 × 256` full-bleed iOS Standard bases**, **125 pre-composed square App Icons** (`50 Black` + `50 White` + `20 Prism` expansion icons + `5` color showcase demos on `nova-orbit`), plus both the layer composer (`scripts/compose_app_icon.py`) and automated geometric craft auditor (`scripts/kinetic_audit.py`).

## Quick Start

Open [the index](assets/manifest.json) to browse all 50 icons:
- **Ready-to-use Black & White App Icons**: `assets/icons/<slug>--black.svg` and `assets/icons/<slug>--white.svg`
- **Transparent Foregrounds**: `assets/logos/<slug>.svg` (`#121216` dark ink for `white`, `yellow`, `green` bases) and `assets/logos/<slug>-reverse.svg` (`#F6F6F3` light ink for `black`, `red`, `blue`, `prism` bases)
- **Interchangeable iOS Bases**: `assets/bases/{black,white,red,yellow,blue,green,prism}.svg`

Audit any foreground SVG for hairline slivers (`0.25–10.5 u`) and tight gaps (`< 13.5 u`), then compose on any base:

```bash
python3 scripts/kinetic_audit.py assets/logos/ --strict
python3 scripts/compose_app_icon.py assets/logos/spark-terminal-reverse.svg --base black -o out/spark-terminal--black.svg
python3 scripts/compose_app_icon.py assets/logos/spark-terminal.svg --base white -o out/spark-terminal--white.svg
python3 scripts/compose_app_icon.py assets/logos/spark-terminal-reverse.svg --base blue --rounded -o out/spark-terminal--blue-preview.svg
```

## Extending the Collection

Load [the skill](SKILL.md) in a compatible AI design assistant and prompt:
> "Design icon #51 in Kinetic Cut App Icons style for a podcast transcription app (`voice-note`) using the Orbital Cradle or Diagonal Portal Brackets archetype. Deliver transparent dark and light `256 × 256` SVGs passing `scripts/kinetic_audit.py --strict --overlaps`, plus composed `black` and `white` square icons verified at `4x` macro zoom and `64 px / 32 px / 16 px`."

Requires an assistant capable of authoring clean closed-path SVG geometry; manual assembly in Figma aligns foreground and base at `(0, 0)` on a `256 × 256` frame clipped to the iOS Standard Squircle (`R = 57.3 px`, corner smoothing `60%`).

## Usage & Limitations

All bases use static vector gradients and specular rim approximations (`3.2 px` inside bevel); native platform blur or live material refraction is not baked into SVG files. Licensed under the intobrand Free Commercial License v1.0 (see `LICENSE.txt`). Free for personal and commercial projects; redistribution or resale as a standalone asset pack is prohibited.
