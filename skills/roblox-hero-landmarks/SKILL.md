---
name: roblox-hero-landmarks
description: Design one memorable centerpiece, such as a giant themed tree, statue, gate or spawn monument, that players recognize at once. Use for lobbies, boss arenas, hubs and thumbnails.
license: MIT
metadata:
  category: art
---

# Hero landmarks

A landmark merges **one familiar thing** with **one surprising thing**: a lighthouse that is also a candle, a gate that is also a whale, a well that is also a teapot. The first gives players a word for it. The second makes them remember it.

## Design it

1. Write the fusion in one sentence. "An old lighthouse that has become a giant melting candle."
2. Choose who carries whom. One object is the **structure** (the tower), the other **wraps** it (wax running down the sides, a flame as the lamp, drips as steps). They must touch and interlock, not stand side by side.
3. Give it one **face**: a clock, a door, a mask, a window. Turn it to three-quarter view towards the spawn, a third of the total height, at or above the middle.
4. Build a line that makes the eye travel: base, face, then up and around to the top.
5. Finish with a **base** that joins it to the ground: a stone ring, plants, steps, roots.

## Proportions that work

| Part | Share |
| --- | --- |
| Base ring width | 0.7 to 0.9 of the total height |
| Main column | 0.3 to 0.45 of the width, flaring to double at the ground |
| Face | 0.3 of the height |
| Crown | Wider than the column by 2 to 3 times, roughly as wide as the base |
| One part that breaks the outline | Sticks out 15 to 25%, on one side only |

In studs, 30 to 45 tall suits a hub, and 80 or more suits a skyline.

## Color

- One big dark mass and one big light mass, such as stone `#4B5563` against cream `#EADFC8`. Light against dark is what makes the wrapping shape read.
- Use two shades of every large color: warmer in the light, cooler in the shade.
- One glowing accent in two or three places, with a soft light.
- Things to collect or press get strong colors that the structure does not use.
- A pale misty background in one hue. It lets the landmark stay the most saturated thing in view.

## Texture

One quiet pattern over everything, such as chips or brush strokes, at the same size on all parts. Large plates, bricks and planks should be real shapes, turned at slightly different angles, with a lighter upper edge.

## Curved parts from code

Horns, roots, tentacles, arches and wrapping bands are all the same thing: segments along a curve that get thinner.

```luau
--!strict
local function bezier(a: Vector3, b: Vector3, c: Vector3, d: Vector3, t: number): Vector3
	local u = 1 - t
	return a * (u * u * u) + b * (3 * u * u * t) + c * (3 * u * t * t) + d * (t * t * t)
end

-- A chain of blocks along the curve, from thick to thin.
local function taperedCurve(points: { Vector3 }, thick: number, thin: number, count: number, color: Color3, parent: Instance)
	for index = 1, count do
		local from = bezier(points[1], points[2], points[3], points[4], (index - 1) / count)
		local to = bezier(points[1], points[2], points[3], points[4], index / count)
		local width = thick + (thin - thick) * ((index - 0.5) / count)
		local part = Instance.new("Part")
		part.Anchored = true
		part.Material = Enum.Material.SmoothPlastic
		part.Color = color
		part.Size = Vector3.new(width, width, (to - from).Magnitude + width * 0.35) -- overlap hides the joints
		part.CFrame = CFrame.lookAt((from + to) / 2, to)
		part.Parent = parent
	end
end

local BAND = Color3.fromRGB(234, 223, 200)

-- Curved bands that hug a column: each starts behind it and ends in front.
local function bands(center: CFrame, columnRadius: number, count: number, spacing: number, parent: Instance)
	for index = 0, count - 1 do
		local level = center * CFrame.new(0, index * spacing, 0)
		local reach = columnRadius * 1.9
		for _, side in { -1, 1 } do
			taperedCurve({
				(level * CFrame.new(0, 1.5, columnRadius * 1.15)).Position,
				(level * CFrame.new(side * reach, 1.5, columnRadius * 0.9)).Position,
				(level * CFrame.new(side * reach, -0.5, -columnRadius * 0.7)).Position,
				(level * CFrame.new(side * columnRadius * 0.25, -2, -columnRadius * 1.2)).Position,
			}, 1.4, 0.35, 10, BAND, parent)
		end
	end
end

local model = Instance.new("Model")
model.Name = "BandedColumn"
local column = Instance.new("Part")
column.Shape = Enum.PartType.Cylinder
column.Anchored = true
column.Material = Enum.Material.Slate
column.Color = Color3.fromRGB(75, 85, 99)
column.Size = Vector3.new(26, 9, 9)
column.CFrame = CFrame.new(0, 13, 0) * CFrame.Angles(0, 0, math.rad(90))
column.Parent = model
bands(CFrame.new(0, 7, 0), 4.5, 4, 3.6, model)
model.Parent = workspace
```

## Bring it to life

A light that pulses over 3 seconds, cloth or plants swaying, 5 to 10 drifting motes, one small character with an idle animation. Keep the big shapes still.

## Check

- Name it from its shadow alone.
- Walk around it. The back needs one interesting thing too.
- Is the face visible from spawn, and not covered by decoration?
- Do interactive spots, such as buttons and stands, sit at player height with a clear way up?
- Merge the static pieces into a few meshes before release.

## Related skills

`roblox-art-direction`, `roblox-level-design`, `roblox-low-poly-dioramas`

## Official docs

- [Meshes](https://create.roblox.com/docs/parts/meshes)
- [General specifications](https://create.roblox.com/docs/art/modeling/specifications)
- [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)
