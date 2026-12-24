---
name: roblox-blender-pipeline
description: Model, UV, rig, bake and export from Blender or Maya to Roblox without scale, pivot or shading problems. Use when making custom meshes or fixing imports.
license: MIT
metadata:
  category: tools
---

# Blender pipeline

## Limits

- Up to 20,000 triangles per mesh. Aim far lower: 50 to 500 for small props, 500 to 3,000 for a hero prop, 5,000 to 10,000 for a main character.
- One material per mesh object.
- At most 4 bone influences per vertex. No weights on the root bone.
- One animation per exported file.

## Before export

1. Apply rotation and scale (Ctrl+A). Leftover scale is the cause of most import problems.
2. Put the origin where the object should turn: a door at its hinge, a prop at the bottom center.
3. Recalculate normals outside. Check with face orientation. Roblox hides back faces unless `DoubleSided` is on.
4. Close holes, remove hidden faces, and merge by distance.
5. Triangulate, or check that automatic triangulation looks right.
6. UVs inside the 0 to 1 square, with padding of 4 to 8 pixels.
7. Clear names. They become instance names.

## Export

FBX or glTF for textures and rigs, OBJ only for plain shapes. For FBX, set the scale so 1 Blender unit matches what you expect in studs, and test with a 1-unit cube first. For rigs: only deform bones, no leaf bones.

Import with Studio's **3D Importer**, and check scale, rig type and the warnings in the preview.

## Texture baking

Bake detail from a high-poly model to the normal map of a low-poly one. Use OpenGL normals (green up). Bake ambient occlusion into the color lightly. Export color, normal, roughness and metalness as separate files, and assign them to a `SurfaceAppearance`.

## After import

- `CollisionFidelity`: Box or Hull for small things. Precise only where players walk.
- `RenderFidelity`: Automatic.
- Repeated props use the **same** mesh asset, so they draw together.
- Modular kits: build on a fixed grid, such as 4 studs, with origins on a corner.

Looks faceted? Set shading to smooth, with sharp edges marked by angle. Inside out? Flip the normals. Tiny or huge? Scale was not applied.

## Related skills

`roblox-materials-textures`, `roblox-ugc-accessories`, `roblox-assets-packages`

## Official docs

- [General specifications](https://create.roblox.com/docs/art/modeling/specifications)
- [Export settings](https://create.roblox.com/docs/art/modeling/export-requirements)
- [Texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications)
- [Importer](https://create.roblox.com/docs/studio/importer)
