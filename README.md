# Village house — entrance porch (mudroom / air lock)

A new project for the half-built village house. Its human entrance is the narrow door opening at the end of the building, next to the wide window opening.

## Outside porch options (B, C, D)

Open **[porch-3d.html](porch-3d.html)**. Use the buttons to switch option (B / C / D) and view (3D, Cutaway, Cut plan, plus a cut-height slider). The plan view shows a green fan: what someone at the middle of the wide window can see to the right. Three.js loads from a CDN, so it needs internet. Screenshots: `porch-<b|c|d>-<3d|cut|plan>.png`.

| | B · closed porch | C · corner porch (**recommended**) | D · veranda + glass lobby |
|---|---|---|---|
| Idea | Box right in front of the door | Box shifted toward the gable end; corner facing the window cut at 45° and glazed | Shaded veranda (ayvan) across the window + small lobby with a glass wall toward the window |
| Inside | ≈ 3.1 × 2.6 m ≈ 8 m² | ≈ 3.4 × 2.0 m ≈ 6.5 m² | Lobby ≈ 2.0 × 2.2 m ≈ 4.4 m² + veranda ≈ 5.2 × 2.4 m |
| View from the wide window (to the right) | ⚠ ~27°: a solid 2.8 m deep wall sits on the window edge | ~59°: 1 m clear, the glazed corner recedes | ~46° clear, then through the glass |
| Storage | Wardrobe, bench + drawers, tall shoe cabinet, hooks | Same, on the solid walls away from the window | Wardrobe, bench + drawers, shoe cabinet, hooks, outdoor bench |
| Climate | Air lock | Air lock; door canopy | Air lock **and** shade on the big window (less heat, less glare); 3 layers: veranda → lobby → house |
| Main risk | Kills the window view | Needs ~1.4 m free ground past the house corner (check site, end wall) | Biggest build (5 m beam, roof extension); lobby is compact; less daylight in the main room |

Design rules used for C and D: keep ≥ 1 m between the new mass and the window; turn the corner that faces the window (45° or glass); keep the solid storage walls on the far side; offset the outer and inner doors so there is no straight draught line.

### Option B details

Open **[porch-3d.html](porch-3d.html)** to explore it in 3D. It has three modes: 3D, Cutaway and Cut plan, plus a cut-height slider. It needs internet access to load Three.js. The screenshots are `porch-b-3d.png`, `porch-b-cut.png` and `porch-b-plan.png`.

- **Shell**: about 3.5 × 2.8 m outside (≈3.1 × 2.6 m, ≈8 m² inside) in front of the door, on a new foundation with a 45 cm plinth. Walls are 20 cm insulated block, 2.8 m high.
- **Roof**: a new insulated roof tucked under the existing 1 m overhang. Flash and seal the joint to the façade carefully.
- **Outer door**: 95 cm insulated door in the left side wall. It opens onto a landing with 3 steps and a boot scraper. Walkers turn 90°, so wind and dust don't blow straight in.
- **Inner door**: the existing door, fitted with seals and a closer. Keep only one door open at a time so the porch works as an air lock.
- **Inside**:
  - a dirty-zone mat well and hard tiles, then a **shoes-off line** with a 2 cm step
  - a bench with shoe drawers under a small window with a sun shade
  - a 60 cm sliding-door wardrobe on the end side
  - a tall shoe cabinet, coat hooks and a mirror
- **Checks before building**:
  - whether the extra built area needs a permit
  - the sun on the front wall (shade it, use light colours)
  - drainage away from the new foundation
  - whether the porch blocks light to the wide window. It doesn't: the porch starts on the pier to the right of the window.

The 2D drawings below (`plan`, `cutaway`, `front`) show **option A (inside vestibule)**. They are kept for reference.

---

## Reference: Option A — inside vestibule

### Inside vs outside

| | Option A — inside vestibule | Option B — porch added outside (**chosen**) |
|---|---|---|
| What | Two new light partitions (10 cm brick/block) inside the end bay create a ~3.0 × 2.6 m room behind the door | A new enclosed box in front of the door, under / beyond the roof overhang |
| Structure | None: uses the existing roof slab, end wall and façade | New foundation, walls or frame, roof and waterproofing joint to the house |
| Façade | Unchanged except for the door, transom, light and steps | Changes the front; may count as extra built area |
| Cost / time | Lowest | Higher |
| Trade-off | Uses ~8 m² of interior floor | Keeps interior space |

Option A works because the façade layout fits. Counting from the corner, the openings are column → narrow pier (~70 cm) → **door (~100 cm)** → pier (~110 cm) → wide window. The new side partition lands on the 110 cm pier, so **the wide window stays in the main room** and the vestibule gets solid walls on three sides.

## Layout (see `plan.png`)

- **Outer door** 100 × 215 cm: insulated, with weather seals, a drop-down seal at the bottom and a small vision panel. It opens inward and parks against the wardrobe side. A transom window above it brings daylight in.
- **Inner door** 90 cm: frosted glass with seals and a door closer, in the **side** partition into the main room. Walkers turn 90°, so outside air and views never pass straight into the house, and one door is closed before the other opens.
- **Dirty zone** by the door: a recessed coir mat well and hard porcelain tiles. The **shoes-off line** is a 2–3 cm step up into the clean zone, in the style of a Persian *kafsh-kan*.
- **Bench** (45 cm deep, 130 cm long) against the partition, with shoe drawers underneath, plus a coat-hook rail, shelf and mirror above.
- **Wardrobe** 60 cm deep on the end wall, with three sliding doors (no swing space needed), a hanging rail for coats, jackets and chadors, and a top box for seasonal items.
- **Tall shoe cabinet** 35 cm deep on the back partition, with tilt-out drawers, for everyday and guest shoes.
- **Outside**: a 1.4 × 1.2 m landing under the existing overhang, 3 steps of ~15 cm (the plinth is ~45 cm high), a boot scraper and a wall light.

## Thermal / dust tips (hot, dusty palm-grove climate)

- Insulate or seal the **outer** door rather than the partitions. Keep the inner door with seals and a closer.
- Don't put the air-conditioner outlet in the vestibule. A small vent (or the transom set to tilt) lets the room purge heat and shoe smells.
- Use washable floors (porcelain tiles) and a removable coir mat for sand and dust.
- If the end wall faces west or south, shade it: it heats the wardrobe wall in summer.

## Limitations

Every size is **estimated from one photo**. Measure the door, piers, plinth height and bay depth on site, then adjust `tools/draw.py`. Confirm partition loads and openings with the builder or engineer.

## Regenerate

`bash tools/render.sh` (needs Python 3 and Google Chrome). It writes `plan.svg/png`, `cutaway.svg/png` and `front.svg/png`.
