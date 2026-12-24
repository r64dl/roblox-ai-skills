---
name: roblox-low-poly-dioramas
description: Build faceted low-poly islands, villages and dioramas with clean color, story props and believable structure. Use for floating islands, lobbies, simulator maps and cozy or fantasy scenes.
license: MIT
metadata:
  category: art
---

# Low poly dioramas

The style works because every object is simple and **every flat face catches light differently**. One flat color per material, no textures, and shape does the rest.

## Compose the island

- **Outline**: an uneven oval, with one bulge and one bite. Never a circle or a square.
- **Three heights**: a low meadow, a middle terrace, and one or two hills. Put the tallest landmark on the highest hill.
- **Two or three landmarks** with different silhouettes, such as one wide (barn), one tall and round (lighthouse), one tall and open (crane). Place them in a triangle, not a line.
- **One river or path** crossing diagonally. It joins the landmarks, and it needs a source and an end, such as a waterfall over the edge.
- **Trees frame the edge.** They sit behind and beside the landmarks, not in front.
- **An underside**: grass lip 2 to 4 studs thick, then dirt, then dark rock tapering to uneven spikes. An island without one looks like a plate.
- **Small floating rocks and clouds** around it, for scale and depth.
- Leave about a third of the ground empty. Calm grass makes the props readable.

## Palette

| Job | Example | Rule |
| --- | --- | --- |
| Grass | `#6E9E3F` and two neighbors | Vary by 5 to 8% per face, never random hues |
| Rock | `#6B6B73`, darker below | Slightly blue, so that it recedes |
| Wood | `#6E4427`, `#8F5E36` | Dark for beams, light for planks |
| Path | `#C9B083` | Light, so the eye follows it |
| Water | `#4FA3D9` | The only large cool area |
| Accent | `#D9583B` roofs, flags or flowers | Under 10%, repeated in three places |
| Glow | `#FFD9A0` windows, lanterns | Tiny, warm, near doors |

Repeating the accent color around the scene is what ties it together. One or two trees in a warmer color help.

## Shape recipes

- **Pine**: 4 to 6 stacked cones, each about 80% of the one below, with a zigzag lower rim. Rotate every tier.
- **Round tree**: 3 to 5 overlapping low-poly balls, never one. The trunk splits before it enters the leaves, and flares at the ground.
- **Rock**: an icosphere with 40 to 80 faces, squashed and rotated. Always group in threes: large, medium, small. Sink each by a quarter.
- **Roof tiles**: overlapping rows of slabs with three shades, each turned by 1 to 2 degrees. Overhang the walls by 1 to 1.5 studs.
- **Timber house**: stone base, pale walls, dark beams standing 0.2 studs proud, window boxes. Beams must look as if they hold something up.
- **Clouds**: 4 to 8 faceted balls of different sizes on a slightly bent line, flat underneath.
- **Props tell a story**: a boat with nets, a rack of drying fish, a stool with a mug. Three props that belong together beat ten random ones.

## Faceted ground from code

Two wedges make any triangle. That gives real facets without leaving Studio. For a finished map, model the ground as a mesh in Blender instead, which is much cheaper to draw.

```luau
--!strict
local THICKNESS = 0.4

local function wedge(size: Vector3, cframe: CFrame, color: Color3, parent: Instance)
	local part = Instance.new("WedgePart")
	part.Anchored = true
	part.Material = Enum.Material.SmoothPlastic
	part.Color = color
	part.Size = size
	part.CFrame = cframe
	part.Parent = parent
end

-- Fill the triangle a, b, c. The longest side is split at a right angle.
local function triangle(a: Vector3, b: Vector3, c: Vector3, color: Color3, parent: Instance)
	local ab, ac, bc = b - a, c - a, c - b
	local abd, acd, bcd = ab:Dot(ab), ac:Dot(ac), bc:Dot(bc)
	if abd > acd and abd > bcd then
		c, a = a, c
	elseif acd > bcd and acd > abd then
		a, b = b, a
	end
	ab, ac, bc = b - a, c - a, c - b
	local right = ac:Cross(ab).Unit
	local up = bc:Cross(right).Unit
	local back = bc.Unit
	local height = math.abs(ab:Dot(up))
	wedge(Vector3.new(THICKNESS, height, math.abs(ab:Dot(back))), CFrame.fromMatrix((a + b) / 2, right, up, back), color, parent)
	wedge(Vector3.new(THICKNESS, height, math.abs(ac:Dot(back))), CFrame.fromMatrix((a + c) / 2, -right, up, -back), color, parent)
end

local GRASS, DIRT, ROCK = Color3.fromRGB(110, 158, 63), Color3.fromRGB(104, 78, 60), Color3.fromRGB(84, 86, 96)

local function island(center: Vector3, radius: number, seed: number, parent: Instance): Model
	local model = Instance.new("Model")
	model.Name = "Island"
	local random = Random.new(seed)
	local SIDES, RINGS = 18, 5

	local function outline(side: number): number
		return radius * (0.85 + 0.3 * math.noise(math.cos(side / SIDES * math.pi * 2) * 1.3, math.sin(side / SIDES * math.pi * 2) * 1.3, seed + 0.5))
	end
	-- ring 0 is the middle, RINGS is the edge, higher numbers go under the island
	local points: { [number]: { [number]: Vector3 } } = {}
	for ring = 0, RINGS + 2 do
		points[ring] = {}
		for side = 0, SIDES - 1 do
			local angle = side / SIDES * math.pi * 2
			local reach, y = outline(side), 0
			if ring <= RINGS then
				local share = ring / RINGS
				reach *= share
				-- hills in the middle, flat towards the edge
				local x, z = math.cos(angle) * share, math.sin(angle) * share
				y = (1 - share * share) * radius * 0.15 * (1 + 1.4 * math.noise(x * 1.7, z * 1.7, seed + 0.25))
			elseif ring == RINGS + 1 then
				y = -3 -- grass lip
			else
				reach *= 0.62
				y = -radius * (0.28 + 0.12 * random:NextNumber())
			end
			points[ring][side] = center + Vector3.new(math.cos(angle) * reach, y, math.sin(angle) * reach)
		end
	end
	local function shade(base: Color3): Color3
		local h, s, v = base:ToHSV()
		return Color3.fromHSV(h, s, math.clamp(v + random:NextNumber(-0.05, 0.05), 0, 1))
	end
	for ring = 0, RINGS + 1 do
		local base = if ring <= RINGS then GRASS else DIRT
		for side = 0, SIDES - 1 do
			local after = (side + 1) % SIDES
			local a, b = points[ring][side], points[ring][after]
			local c, d = points[ring + 1][side], points[ring + 1][after]
			if ring > 0 then
				triangle(a, b, c, shade(base), model)
			end
			triangle(b, c, d, shade(base), model)
		end
	end
	local tip = center - Vector3.new(0, radius * 0.7, 0)
	for side = 0, SIDES - 1 do
		triangle(points[RINGS + 2][side], points[RINGS + 2][(side + 1) % SIDES], tip, shade(ROCK), model)
	end
	model.Parent = parent
	return model
end

island(Vector3.new(0, 40, 0), 60, 7, workspace)
```

## Light it

Soft sun from one side, `ClockTime` 9 or 16, light blue-gray fog that matches the sky, a cool `OutdoorAmbient`, and shadows on. Facets vanish under flat light, so check that each hill has a bright side and a dark side.

## Check

- Black silhouette test: can you name every landmark?
- Is any color used once only? Repeat it, or remove it.
- Do the stairs, doors and fences fit a player?
- Does every structure have legs, beams or a wall that could carry it?
- Are hundreds of tiny grass blades one mesh, not hundreds of parts?

## Related skills

`roblox-art-direction`, `roblox-building`, `roblox-terrain`, `roblox-blender-pipeline`

## Official docs

- [Meshes](https://create.roblox.com/docs/parts/meshes)
- [General specifications](https://create.roblox.com/docs/art/modeling/specifications)
- [Global lighting](https://create.roblox.com/docs/environment/lighting)
