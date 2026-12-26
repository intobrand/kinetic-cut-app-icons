---
name: kinetic-cut-app-icons
description: Design original logo-grade layered App Icons using the Kinetic Cut system of 10-degree forward italic slant, uniform 17-unit expanded ribbons, framed-core emblem archetypes, and strict zero-sliver geometry across iOS Standard Squircle bases. Use the included 50-icon SVG collection, composer, and automated geometric auditor to guarantee modern brand-mark presence and crisp craft at every scale.
metadata:
  version: "1.3.0"
---

# Kinetic Cut App Icons

Read [the design specification](spec.json) and [the collection](https://intobrand.design/app-icons/kinetic-cut).
Inspect the three gold-standard logo anchors before drawing:
- **Orbital Cradle**: [nova-orbit](examples/logos/nova-orbit.svg) and [signal-wave](examples/logos/signal-wave.svg) (two opposing swept kinetic arcs flanking a bold sculpted core emblem).
- **Diagonal Portal Brackets**: [surge-frame](examples/logos/surge-frame.svg) and [audio-bars](examples/logos/audio-bars.svg) (opposing diagonal corner brackets framing a bold high-contrast hero core).
- **Fractured Architectural Shell**: [spark-terminal](examples/logos/spark-terminal.svg) and [tag-drop](examples/logos/tag-drop.svg) (a slanted geometric shell parametrically sliced open to energize an internal glyph).

## Starting a new brief

Capture the app domain, core action or object, smallest intended display size (`16 px`, `32 px`, or `64 px`), and target base color (`black` default, `white`, or one of the five vibrant presets: `red`, `yellow`, `blue`, `green`, `prism`). Translate the app function into an **emblematic brand mark**—never a generic UI utility icon merely tilted `10°` with a random notch deleted. Choose one of the three Logo-First archetypes below so the silhouette carries modern app-logo presence on a home screen. If a brief demands photorealistic detail, thin multi-weight line art, or literal lettering inside the glyph, explain the conflict and ask which constraint may change.

## Logo-First Composition Archetypes

Default every new concept into one of these three proven Kinetic Cut brand-mark structures (varying silhouette, core mass, and break geometry so siblings stay distinct):

1. **Archetype A · Orbital Cradle (`nova-orbit`, `orbit-sync`, `signal-wave`, `compass-cut`, `eye-scan`, `clock-tempo`, `gear-drive`)**: Two opposing swept kinetic arcs (`110°–135°` each) separated by generous `40°–60°` diagonal portals, cradling a bold solid or high-contrast sculpted core emblem (flared 4-point star, diamond needle, solid iris, hex rotor, chronometer hands).
2. **Archetype B · Diagonal Portal Brackets & Open Cradles (`surge-frame`, `inbox-drop`, `focus-lens`, `audio-bars`, `chart-surge`)**: Two opposing diagonal corner brackets (`16–20 u` fillets) or a clean wide open U-cradle framing a bold piercing hero element (lightning bolt, downward drop arrow, sound pillars, rising trend surge) with spacious negative-space breathing room on every side.
3. **Archetype C · Fractured Architectural Shell (`spark-terminal`, `pulse-chat`, `portal-send`, `shield-cut`, `tag-drop`, `meridian-globe`)**: A recognizable geometric outer shell slanted `10°` and opened by one decisive `18–34 u` portal cut where an internal glyph sits cleanly or a dynamic vector pierces outward.

**Anti-pattern**: Never take a stock wireframe UI icon (e.g. plain four vertical equalizer sticks, generic radio tower, literal cogwheel, or boxed zigzag chart), shear it `10°`, and delete one edge. Re-compose the metaphor as an outer kinetic cradle/bracket plus a sculpted high-contrast focal core.

## Construction & Four Craft Laws

1. Sketch two distinct monochrome silhouettes at equal optical height against the 50-icon collection. Pick a genuinely new skeleton, internal rhythm, and focal anchor. Reject rotated, mirrored, or recolored copies of an existing icon.
2. Work on the `256 × 256` coordinate grid centered at `(128, 128)`. Place the unsheared optical core inside `54..202` (`148 × 148`); after applying the `10°` forward slant, diagonal corners may extend up to `~42..214` while leaving generous margin inside the iOS Standard Squircle (`R = 57.3 px`, smoothing `60%`).
3. Apply the two core invariants consistently:
   - **Invariant 1 · Forward Kinetic Slant (`8°–11°`, default `10°`)**: Bake the forward italic shear directly into centerline coordinates around `cy = 128` (`x' = x - (y - 128) * tan(10°)`) **before** expanding strokes perpendicularly. Never rely on unflattened SVG `transform` attributes.
   - **Invariant 2 · Sculptural Ribbon Weight (`16–18 u`, default `17 u`) & Decisive Stencil Portals (`16–32 u`)**: Expand slanted centerlines perpendicularly by `±8.5 u` into closed solid filled `<path>` outlines (`Z` closed) with true circular rounded terminals (`r = 8.5 u`) and `14–24 u` outer corner fillets.
4. Enforce the **Four Geometric Craft Laws** on every single path before exporting:
   - **Law 1 · Binary Gap Law (Zero Hairline Slivers)**: Edge-to-edge distance between any two separate `<path>` shapes MUST be strictly binary: **either `0 u` (cleanly fused/overlapping across an intentional junction like a globe meridian meeting its equator), OR `>= 14.5 u` (an unmistakable stencil portal)**. Any gap in `0.25–10.5 u` is a forbidden hairline crack that reads as a drafting error when zoomed in; `10.5–13.5 u` is a tight pinch that should be opened to `>= 14.5 u`.
   - **Law 2 · Parametric Contour Continuity (Gestalt Closure)**: Whenever a closed contour (tag, shield, hexagon, frame, ring) is opened by a stencil break, construct the exact closed parent polygon or curve first and slice out `[t_a, t_b]` parametrically along that exact parent edge (`lerp(v_i, v_j, t)`). Never hand-type disconnected start/end segments—the two cut ends must continue seamlessly across the gap with `0°` angular kink and `0 u` lateral offset.
   - **Law 3 · Portal Penetration Halo**: When a hero element (arrow, bolt, beam, checkmark) enters or pierces a container/tray/bracket, keep the container opening wide with zero inward-hooking tips that collide with the hero, and maintain a strict `>= 18 u` edge-to-edge negative-space halo between the piercing core and every cradle wall or floor.
   - **Law 4 · Tangent Arrowhead & Cog Clearance**: Arrowheads on curved orbital arcs must be constructed mathematically from the arc endpoint's exact forward unit tangent and outward normal (`t_hat`, `n_hat`), using a sculpted solid dart fused cleanly onto the arc tip (or an open chevron clearing the incoming ribbon by `>= 18 u`)—never folding back into the arc body. Likewise, radial teeth on split arcs must be cleanly inset from rounded arc tips (`>= 20°`) to avoid pinched crab-claw corners.
5. Deliver two pure-vector foreground polarities for every mark:
   - Dark ink master (`output/logos/<slug>.svg`, explicit fill `#121216`) for light/high-luminance bases (`white`, `yellow`, `green`).
   - Light ink reverse (`output/logos/<slug>-reverse.svg`, explicit fill `#F6F6F3`) for dark/deep-chroma bases (`black`, `red`, `blue`, `prism`).
   Use only closed `<path>` elements with explicit six-digit hex fills and `fill-rule="evenodd"` for true cutouts. Zero `<stroke>`, `<filter>`, `<image>`, or `<text>`.

## Create or reuse a layer

For a new app concept, sketch two distinct logo-grade silhouettes in one ink and select the clearer `32 px` read. Draw a transparent `256 × 256` square SVG obeying the `10°` slant-then-expand geometry, `17 u` ribbon thickness, `54..202` unsheared optical core, and all Four Craft Laws. Keep all gradients, specular top blooms, and `3.2 px` bevel rims strictly in the base layer.

Always run the bundled geometric craft auditor before composing or shipping:

```bash
python3 scripts/kinetic_audit.py output/logos/<slug>.svg --strict --overlaps
```

Confirm `0 error(s), 0 warning(s)` and verify that every reported `OVERLAP` pair is an intentional structural fusion (such as an arrow shaft meeting its dart head) rather than an accidental collision (such as a tray wall touching a penetrating arrow).

For a base color swap, reuse the foreground SVG verbatim—selecting the matching polarity (`-reverse.svg` on `black`, `red`, `blue`, `prism`; master `.svg` on `white`, `yellow`, `green`). The `prism` base uses the same top-lit volumetric dark obsidian surface as `black`, paired with a crisp `12 px` inside rainbow rim (`#A8F5E3` top-right cyan light source → `#FAF2CC` → `#FAB8D6` → `#A3C7FF` → `#94ABFC` bottom-left blue-violet, zero outer/inner glow) and a matching `gradientUnits="userSpaceOnUse"` `foreground-ink` gradient (`x1="208" y1="48" x2="48" y2="208"`). `compose_app_icon.py` automatically applies that single shared canvas-space gradient across every foreground `<path>` so multi-part icons share one unified light field aligned with the rim (in Figma, flatten all foreground vectors into one node before applying the gradient, with zero drop-shadow glow). Run the bundled composer with a fresh output filename (the script refuses to overwrite existing files; remove prior output first when iterating on the same name):

```bash
python3 scripts/compose_app_icon.py examples/logos/nova-orbit-reverse.svg --base black -o nova-orbit--black.svg
python3 scripts/compose_app_icon.py examples/logos/nova-orbit.svg --base white -o nova-orbit--white.svg
python3 scripts/compose_app_icon.py examples/logos/nova-orbit-reverse.svg --base prism --rounded -o nova-orbit--prism-preview.svg
```

Use `--rounded` only for separate platform preview renders; deliver full-bleed square SVGs for production handoff so iOS/macOS applies its native squircle mask cleanly. If composing manually in Figma or Illustrator, align foreground and base at `(0, 0)` without scaling and keep `background` and `foreground` groups separate.

## Worked decisions

- **Orbit Sync (`orbit-sync`)**: Rejected open wire chevrons whose inner wing folded back into the curved arc ribbon. Computed exact forward tangent and outward normal vectors at each arc tip, fusing sculpted solid aerodynamic dart heads cleanly onto opposing `120°` orbital arcs around a floating flared diamond core—zero overlap and unmistakable brand-mark polish.
- **Inbox Drop (`inbox-drop`)**: Rejected a U-tray with inward-curling top hooks that accidentally fused with the downward arrow wings. Opened the slanted U-cradle cleanly across the top and plunged a bold solid downward arrow deep into the open pocket with `> 25 u` halo clearance on left, right, and bottom.
- **Meridian Globe (`meridian-globe`)**: Rejected split internal meridian ribs that stopped `5.5 u` shy of the equator and left a visible hairline crack when zoomed in. Fused the continuous elliptical meridian and horizontal equator cleanly (`0 u` interior seam) while placing one decisive `30 u` stencil portal cut cleanly on the outer upper-right ring.
- **Tag Drop (`tag-drop`)**: Rejected hand-entered polyline endpoints that drifted off the 45-degree bottom-left diagonal. Constructed the exact 5-vertex 45-degree chamfered tag first, sliced the portal parametrically (`t = 0.14..0.72`) along the exact same parent edge for perfect collinear closure, and centered a solid flared diamond eyelet inside.
- **Audio Bars & Signal Wave (`audio-bars`, `signal-wave`)**: Rejected plain tilted UI sticks and generic radio antennas. Re-composed `audio-bars` with `#02 surge-frame` opposing diagonal brackets around three bold sound pillars, and `signal-wave` with `#01 nova-orbit` twin orbital wings cradling a bold vertical flared beacon diamond.

## Handoff

Deliver the transparent master (`#121216`) and reverse (`#F6F6F3`) foreground SVGs alongside full-bleed square combinations on `black` and `white` (plus any requested color base from `red`, `yellow`, `blue`, `green`, `prism`). Run `scripts/kinetic_audit.py --strict --overlaps`, visually inspect both a `4×` macro view (checking every joint, gap, and collinear break) and `64 px / 32 px / 16 px` renders, and explain how the new mark differs from its closest sibling in the collection.
