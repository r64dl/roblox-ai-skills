---
name: roblox-ui-design
description: Make Roblox UI look professional with hierarchy, color, type, spacing, icons and game feel. Use when UI looks amateur, cluttered or default, or when choosing a visual style.
license: MIT
metadata:
  category: ui
---

# Ui design

## Decide first

Write one line: genre, mood and three words. "Pet simulator, joyful, chunky, bright, bouncy." Every choice follows from it.

| Style | Shapes | Type | Color |
| --- | --- | --- | --- |
| Simulator | Big rounded, thick dark stroke | Heavy, stroked | Saturated, one color per category |
| Tactical | Square, thin lines | Condensed, uppercase labels | Dark neutrals with one accent |
| Horror | Almost no UI | Thin or worn | Desaturated, red only for danger |
| Cozy | Soft rounded, paper-like | Rounded | Warm pastels |

## Rules that lift any screen

1. **One main action per screen.** Biggest, brightest, once.
2. **Spacing from a set**: 4, 8, 12, 16, 24, 32. Never random gaps.
3. **Three text sizes** at most: title, body, caption. Body at least 16 on phones.
4. **One font family**, two weights.
5. **60/30/10**: background, secondary surface, accent.
6. **Contrast**: light text on dark, or the reverse. Add a stroke over the 3D world.
7. **Group by closeness** before adding boxes and lines.
8. **Icons with labels** unless the icon is universal.
9. **Consistent meaning**: green confirms, red cancels or warns, gold is premium. Never swap them.

## Details

- `UICorner` radii should nest: the inner radius is the outer radius minus the padding.
- Use `UIStroke` with a darker shade of the fill, not pure black.
- A subtle `UIGradient` from top to bottom (5 to 10% change) adds depth. Rainbow gradients remove it.
- Use 9-slice images for textured panels, so corners do not stretch.
- Show numbers shortened (1.2K, 3.4M) and aligned.
- Design the empty, loading, locked and cannot-afford states too.

## HUD

Show only what the player needs in the next 10 seconds: health, currency, objective. Everything else goes behind a button. Test by squinting at a screenshot: what stands out should be what matters.

## Related skills

`roblox-ui-layout`, `roblox-ui-styling`, `roblox-ui-animation`, `roblox-accessibility`, `roblox-showcase-ui`

## Official docs

- [UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design)
- [UI appearance modifiers](https://create.roblox.com/docs/ui/appearance-modifiers)
- [UI 9-slice design](https://create.roblox.com/docs/ui/9-slice)
