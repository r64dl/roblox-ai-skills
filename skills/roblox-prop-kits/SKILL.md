---
name: roblox-prop-kits
description: Plan and build a consistent set of props with variants, wear, decals and lighting, for places such as a hospital, lab, office or bunker. Use for horror maps, set dressing, asset packs and modular kits.
license: MIT
metadata:
  category: art
---

# Prop kits

One good chair is not a kit. A kit is 40 to 80 pieces that share scale, palette and wear, so that any ten of them make a believable room.

## Plan the list first

Cover every row before modeling, or rooms will feel empty in the same way:

| Group | Examples |
| --- | --- |
| Large, sets the place | Operating table, reception desk, server rack, boiler |
| Storage | Locker, shelf, medical cabinet, crate, fridge |
| Seats and surfaces | Office chair, bench, metal table, sofa |
| Light sources | Ceiling lamp, exit sign, caged lamp, old monitor |
| Architecture | Door frame, boarded door, vent, pillar, pipe run |
| Damage | Broken ceiling, rubble in three sizes, hole in the floor, hanging cables |
| Small clutter | Papers, boxes, trash bags, bottles, dead plant |
| Story | Overturned chair, scratches on a door, dropped keys, a half-eaten meal |
| Decals | Cracks, water stains, rust streaks, mold, puddles, floor markings, signs |

About ten hero props need care. The rest support them.

## Variants are cheap and worth it

- Two states of the same object: a closed and an open cabinet, a working and a dead lamp, a whole and a broken crate.
- A and B versions of anything that repeats, such as rubble, papers and shelves. Rotating and mirroring gives the rest.
- Shelves: one empty frame, and separate groups of contents to mix.

## Make it feel used

Damage follows cause. Decide what happened, then place it:

- **Edges and corners** lose paint first. Lighter metal or rust shows there.
- **Water runs down**: streaks start at bolts, seams and vents.
- **Hands** polish and dirty handles, switches and door edges.
- **Dirt gathers low** and in inner corners. Bake ambient occlusion lightly into the color map.
- **Gravity**: open doors hang, cushions sag, cables droop, papers lie flat with one curled corner.
- One telling detail per prop: a sticker, a label, a missing handle, a dent. One, not five.

Keep about 70% of each surface quiet.

## Palette for abandoned places

Desaturated blue-gray metal `#4E626B`, aged off-white `#B9B6A8`, brown wood `#6B4A30`, rust `#7C3F27`, near-black `#1C1E21`. Strong color only where it means something: red for danger, yellow for warnings, and one odd color for the thing that does not belong. If everything is rusty and red, nothing is frightening.

## Technical rules

- Scale to the player: locker 7 studs tall, table 3, door 8, chair seat 2.
- Pivot at the bottom center, or at the wall side for wall pieces, front along -Z.
- Share one or two texture atlases across the kit. Trim sheets suit metal and wood edges.
- Triangles: clutter 50 to 300, furniture 300 to 1,500, hero 1,500 to 5,000.
- Decals go on thin transparent parts or `Decal` objects, 0.02 studs off the wall to prevent flicker.
- Names in `PascalCase` with the variant at the end: `ShelfA`, `ShelfB`, `ShelfSmall`.
- Screens and lamps: put the light inside the model, so it moves with the prop.

## Contact sheet

Show every prop in the same light, from the same angle, with its name. Problems in scale and style show up at once. This lays out a folder in Studio:

```luau
--!strict
local function contactSheet(kit: Instance, origin: CFrame, columns: number, cell: number): Folder
	local sheet = Instance.new("Folder")
	sheet.Name = "ContactSheet"
	local models: { Model } = {}
	for _, child in kit:GetChildren() do
		if child:IsA("Model") then
			table.insert(models, child)
		end
	end
	table.sort(models, function(a, b)
		return a.Name < b.Name
	end)
	for index, model in models do
		local copy = model:Clone()
		local bounds, size = copy:GetBoundingBox()
		local column, row = (index - 1) % columns, (index - 1) // columns
		local spot = origin * CFrame.new(column * cell, size.Y / 2, row * cell) * CFrame.Angles(0, math.rad(30), 0)
		-- move by the bounding box, so a badly placed pivot does not matter
		copy:PivotTo(spot * bounds:ToObjectSpace(copy:GetPivot()))
		copy.Parent = sheet
		if math.max(size.X, size.Z) > cell * 0.9 then
			warn(`{model.Name} is wider than its cell: {size}`)
		end
	end
	sheet.Parent = workspace
	return sheet
end

local kit = game:GetService("ReplicatedStorage"):FindFirstChild("PropKit")
if kit then
	contactSheet(kit, CFrame.new(0, 0, 0), 9, 14)
end
```

## Dress a room

1. Place the large prop that says what the room was for.
2. Add storage along the walls, leaving the player's path clear.
3. Add one light source that explains the light.
4. Tell one event: an overturned chair, papers trailing to a door, scratches at the end.
5. Decals last: one large stain, two medium, a few small. Put them where water or feet would.
6. Leave one corner empty and dark.

Check that hiding places, doors and objectives still stand out from decoration. If players try to open every locker, make all lockers work or none.

## Related skills

`roblox-art-direction`, `roblox-assets-packages`, `roblox-materials-textures`, `roblox-blender-pipeline`, `roblox-horror`

## Official docs

- [General specifications](https://create.roblox.com/docs/art/modeling/specifications)
- [Textures and decals](https://create.roblox.com/docs/parts/textures-decals)
- [PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance)
- [Packages](https://create.roblox.com/docs/projects/assets/packages)
