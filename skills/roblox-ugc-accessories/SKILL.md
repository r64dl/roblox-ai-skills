---
name: roblox-ugc-accessories
description: Create and publish avatar items such as hats, hair and layered clothing for the Marketplace. Use when making UGC or fixing validation errors.
license: MIT
metadata:
  category: tools
---

# Ugc accessories

Access requirements, fees and price limits change. Check the policy and fee pages before planning a business around them.

## Two kinds

| | Rigid | Layered |
| --- | --- | --- |
| Examples | Hats, glasses, swords on the back | Shirts, jackets, trousers, hair that follows the body |
| Needs | One mesh and an attachment | A skinned mesh with inner and outer cages |
| Triangle limit | 4,000 | 4,000 |

## Rigid

1. Model around an official Roblox mannequin, at its scale.
2. One mesh, one material, one texture, usually up to 1024 × 1024.
3. Origin and rotation applied, front facing correctly.
4. Import, then use the **Accessory Fitting Tool** to choose the type and attachment point.
5. Test on several body types, with different heads and hair.

## Layered

1. Start from Roblox's template with rig and cages.
2. Shape the clothing over the body, copy weights, and clean up shoulders and hips.
3. The **inner cage** matches the body beneath, and the **outer cage** encloses your garment. Never add or remove cage vertices, and never change their UVs.
4. Names end in `_InnerCage` and `_OuterCage`.
5. Test on large, small and blocky bodies, in running, sitting and jumping poses.

## Validation failures

Too many triangles, item outside the size limit for its type, more than one material, missing or changed cage, wrong attachment name, or leftover scripts and extra objects.

## Selling

- Original designs only. No brands, characters or copies of other creators' items.
- The first image matters most: clean background, good light, worn by an attractive avatar.
- Make matching sets, follow seasons, and price similarly to comparable items.
- Know the upload cost and commission before choosing a price.

## Related skills

`roblox-blender-pipeline`, `roblox-avatar-appearance`

## Official docs

- [Marketplace overview](https://create.roblox.com/docs/marketplace)
- [Rigid accessory specifications](https://create.roblox.com/docs/avatar/rigid-accessories/specifications)
- [Layered accessory specifications](https://create.roblox.com/docs/avatar/layered-accessories/specifications)
- [Marketplace policy](https://create.roblox.com/docs/marketplace/marketplace-policy)
- [Marketplace fees and commissions](https://create.roblox.com/docs/marketplace/marketplace-fees-and-commissions)
