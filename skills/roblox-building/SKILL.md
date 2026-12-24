---
name: roblox-building
description: Build maps from parts, unions, meshes and packages with clean scale, pivots and structure. Use when generating or scripting builds, houses, props or maps, or when a build looks off.
license: MIT
metadata:
  category: world
---

# Building

## Scale

A default character is roughly 5 to 6 studs tall. Good starting sizes:

| Thing | Studs |
| --- | --- |
| Door opening | 5 wide × 8 tall |
| Ceiling | 12 to 14 |
| Corridor width | 8 to 12 |
| Stair step | 1 tall × 1.5 to 2 deep |
| Table height | 3 |
| Road lane | 14 to 18 |

Go larger than real life. The camera sits behind the character and needs room.

## Building by script

```luau
local function part(props: { [string]: any }, parent: Instance): Part
	local new = Instance.new("Part")
	new.Anchored = true
	new.TopSurface = Enum.SurfaceType.Smooth
	new.BottomSurface = Enum.SurfaceType.Smooth
	for key, value in props do
		(new :: any)[key] = value
	end
	new.Parent = parent
	return new
end

local function room(origin: CFrame, size: Vector3, parent: Instance): Model
	local model = Instance.new("Model")
	model.Name = "Room"
	local t = 1 -- wall thickness
	local wall = Enum.Material.Concrete
	part({ Name = "Floor", Size = Vector3.new(size.X, t, size.Z), CFrame = origin * CFrame.new(0, -t / 2, 0), Material = Enum.Material.WoodPlanks }, model)
	for _, side in { -1, 1 } do
		part({ Name = "WallX", Size = Vector3.new(t, size.Y, size.Z), CFrame = origin * CFrame.new(side * (size.X + t) / 2, size.Y / 2, 0), Material = wall }, model)
	end
	part({ Name = "WallBack", Size = Vector3.new(size.X + 2 * t, size.Y, t), CFrame = origin * CFrame.new(0, size.Y / 2, (size.Z + t) / 2), Material = wall }, model)
	model.WorldPivot = origin
	model.Parent = parent
	return model
end

room(CFrame.new(0, 1, 0), Vector3.new(30, 14, 24), workspace)
```

## Quality checklist

- Anchor everything that does not move. Unanchored maps collapse and cost physics time.
- No two faces share a plane, or they flicker. Offset trims by 0.05.
- Snap to a grid (1 stud, then 0.5 for detail) so pieces line up.
- Group into named Models with a sensible pivot. Turn repeated props into Packages.
- Break up big flat walls with trims, beams, windows and depth. Vary three shades of one color.
- Reuse the same MeshPart many times rather than many unique ones. Identical meshes draw together cheaply.
- Turn off `CanCollide`, `CanTouch`, `CanQuery` and `CastShadow` on tiny decoration.
- Use simple shapes for collision: `CollisionFidelity` Box or Hull unless players need the exact shape.

## Free models

Search every inserted model for scripts first. Delete any you do not understand.

## Related skills

`roblox-level-design`, `roblox-lighting`, `roblox-assets-packages`, `roblox-performance`, `roblox-art-direction`, `roblox-low-poly-dioramas`

## Official docs

- [Parts](https://create.roblox.com/docs/parts)
- [Solid modeling](https://create.roblox.com/docs/parts/solid-modeling)
- [Packages](https://create.roblox.com/docs/projects/assets/packages)
