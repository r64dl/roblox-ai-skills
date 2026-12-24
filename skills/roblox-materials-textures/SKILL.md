---
name: roblox-materials-textures
description: Use materials, MaterialVariants, SurfaceAppearance PBR maps, decals and texture budgets. Use when styling surfaces, importing textures, or when textures look blurry or use too much memory.
license: MIT
metadata:
  category: world
---

# Materials textures

## Choose

| Need | Use |
| --- | --- |
| Standard surface on parts or terrain | Built-in `Material`, the cheapest in memory |
| Custom tiling surface everywhere | `MaterialVariant` in `MaterialService` |
| Unique mesh with its own UVs | `SurfaceAppearance` (color, normal, roughness, metalness) |
| Poster or sign | `Decal` |
| Repeating image | `Texture` with `StudsPerTileU` and `StudsPerTileV` |

## Texture rules

- Maximum is 4096×4096, but memory is what matters. Guide: 256 for a 5-stud object, 512 for 10, 1024 for 20 or more.
- Upload PNG, JPG, TGA or BMP. Normal maps must be OpenGL tangent space. If bumps look inverted, flip the green channel.
- Roughness and metalness are single-channel grayscale. Metalness is almost always 0 or 1.
- One material per mesh object. Combine small props into a shared atlas so they can draw together.
- Tint one neutral texture with `Color` rather than uploading five colored copies.

## Alpha

`SurfaceAppearance.AlphaMode`: `Overlay` lets part color show through and `Transparency` cuts it out. Layers of partly transparent surfaces are slow, so use solid geometry where you can.

## Swap all built-in materials

Create MaterialVariants and use the override settings in Material Manager. The whole map changes style without editing any part.

## Cohesion

Choose one direction (smooth low-poly, realistic, toy plastic) and one palette of 5 to 7 colors. A realistic brick next to flat neon looks like a mistake. Keep the same texture density on neighboring objects.

## Related skills

`roblox-building`, `roblox-blender-pipeline`, `roblox-performance`

## Official docs

- [Materials](https://create.roblox.com/docs/parts/materials)
- [PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance)
- [Texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications)
- [Textures and decals](https://create.roblox.com/docs/parts/textures-decals)
