---
name: roblox-cinematic-vfx
description: Build large set-piece effects such as portals, rifts, black holes and boss summons with layered beams, particles, debris, light and grading. Use when effects should look epic or cinematic.
license: MIT
metadata:
  category: art
---

# Cinematic VFX

Big effects look expensive because of **contrast and layers**, not particle counts. The rule: the darkest dark touches the brightest bright. A black core with a white-hot edge reads from any distance.

## Layers, from the inside out

Build them in this order. Judge the still picture after each one:

| Layer | What | How in Roblox |
| --- | --- | --- |
| 1. Void | Pure black shape, simple outline | Mesh or thin slabs, black Neon so that light does not affect it |
| 2. Interior | Slow swirl or drifting stars | Rotating decal or a single large particle with `RotSpeed` |
| 3. Edge | Thin, white-hot, jagged | Chain of `Beam` objects along the outline, `LightEmission` 1 |
| 4. Edge flames | Short streaks leaving the edge | Particles with a stretched `Squash`, moving outwards |
| 5. Glow | Orange halo fading to red | One big soft particle behind, `ZOffset` negative |
| 6. Rays | Wide soft wedges of light | 6 to 10 faint beams from the center, slowly turning |
| 7. Debris | Rocks drifting inwards | 10 to 25 meshes, lit on the side of the rift |
| 8. Leading shapes | Cables, pillars, roots, broken ground | Large shapes that point at the center |
| 9. Ground | Mist and embers | Few large, soft, slow particles |

## Color as temperature

Center to outside: white `#FFF4E0`, yellow-orange `#FFB05A`, orange `#F0641E`, deep red `#8E1B14`, then the background. Each step is wider and dimmer than the one before.

Make the background the opposite: dark and cool (`#1D2430`), low in detail. The same rift against a bright blue sky looks like a sticker. For ice or magic, shift the hue and keep the same steps from white to dark.

## The world must react

This is what separates a set piece from a particle demo:

- Rocks, walls and characters get a warm rim from a strong `PointLight` or `SpotLight` in the center.
- Cracks, cables, fallen pillars and even people **point towards it**.
- Dust, cloth and debris move towards it, faster when closer.
- Atmosphere color shifts slightly to the effect's color while it is open.

## Frame it

Put the camera low, 2 to 4 studs up, looking up 10 to 20 degrees, FOV 55 to 70. Put a small person in the foreground for scale, and something large and dark at the edges as a frame. Keep the effect near the middle with a third of the screen calm.

## Timing for a rift

| Time | Event |
| --- | --- |
| 0.0 | Sounds drop, air shivers, light dims by 20% |
| 0.4 | A thin vertical white line, 1 frame wide |
| 0.6 | Line opens with overshoot, flash, shake, ring of dust |
| 0.6 to 1.2 | Edge at full brightness, rocks lift |
| 1.2 on | Loop: edge flickers, interior turns at 10 to 20 degrees a second, debris drifts |
| Close | Everything pulled in for 0.5 s, line, one last spark, silence |

## Rift from code

Works without any uploaded texture. Replace the plain beams with your own streak texture afterwards.

```luau
--!strict
local RunService = game:GetService("RunService")

local WHITE, ORANGE, RED = Color3.fromRGB(255, 244, 224), Color3.fromRGB(255, 130, 50), Color3.fromRGB(150, 28, 20)

local function still(part: BasePart)
	part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch, part.CastShadow = true, false, false, false, false
end

-- The outline is a tall diamond with uneven sides, in the X-Y plane of `at`.
local function outline(height: number, width: number, steps: number, random: Random): { Vector3 }
	local points: { Vector3 } = {}
	for _, side in { 1, -1 } do
		for index = 0, steps - 1 do
			local t = index / steps
			local y = (0.5 - t) * height * side
			local x = (1 - math.abs(t * 2 - 1) ^ 1.3) * width / 2 * side
			if index > 0 then
				x += random:NextNumber(-0.05, 0.05) * width
			end
			table.insert(points, Vector3.new(x, y, 0))
		end
	end
	return points
end

local function edgeBeam(from: Attachment, to: Attachment, width: number, color: Color3, transparency: number, order: number): Beam
	local beam = Instance.new("Beam")
	beam.Attachment0, beam.Attachment1 = from, to
	beam.FaceCamera, beam.Segments = true, 1
	beam.LightEmission, beam.LightInfluence = 1, 0
	beam.Color, beam.Transparency = ColorSequence.new(color), NumberSequence.new(transparency)
	beam.Width0, beam.Width1, beam.ZOffset = width, width, order
	beam.Parent = from
	return beam
end

local function rift(at: CFrame, height: number, width: number, seed: number): (Model, () -> ())
	local random = Random.new(seed)
	local model = Instance.new("Model")
	model.Name = "Rift"

	local root = Instance.new("Part")
	still(root)
	root.Transparency, root.Size, root.CFrame = 1, Vector3.one, at
	root.Parent = model
	local light = Instance.new("PointLight")
	light.Color, light.Range, light.Brightness = ORANGE, 60, 8
	light.Parent = root

	-- Void: horizontal black slats that fill the diamond
	local points = outline(height, width, 10, random)
	local slats = 40
	for index = 1, slats do
		local t = (index - 0.5) / slats
		local slat = Instance.new("Part")
		still(slat)
		slat.Material, slat.Color = Enum.Material.Neon, Color3.new(0, 0, 0)
		slat.Size = Vector3.new((1 - math.abs(t * 2 - 1) ^ 1.3) * width * 0.96, height / slats + 0.02, 0.1)
		slat.CFrame = at * CFrame.new(0, (0.5 - t) * height, 0)
		slat.Parent = model
	end

	-- Edge: three beams per side, white over orange over red
	local corners: { Attachment } = {}
	for index, point in points do
		local corner = Instance.new("Attachment")
		corner.Name = `Edge{index}`
		corner.Position = point
		corner.Parent = root
		corners[index] = corner
	end
	local beams: { { beam: Beam, width: number } } = {}
	for index, corner in corners do
		local after = corners[index % #corners + 1]
		for _, layer in { { 0.16, WHITE, 0, 0.3 }, { 0.5, ORANGE, 0.35, 0.2 }, { 1.4, RED, 0.7, 0.1 } } :: { { any } } do
			table.insert(beams, { beam = edgeBeam(corner, after, layer[1], layer[2], layer[3], layer[4]), width = layer[1] })
		end
	end

	-- Debris: mostly small, drifting around the rift
	type Rock = { part: BasePart, angle: number, reach: number, y: number, speed: number, spin: CFrame }
	local rocks: { Rock } = {}
	for index = 1, 18 do
		local part = Instance.new("Part")
		still(part)
		local size = 0.4 + 2 * random:NextNumber() ^ 3
		part.Material, part.Color = Enum.Material.Slate, Color3.fromRGB(52, 42, 44)
		part.Size = Vector3.new(size, size * 0.8, size * 1.2)
		part.Parent = model
		rocks[index] = {
			part = part,
			angle = random:NextNumber(0, math.pi * 2),
			reach = width * random:NextNumber(0.9, 2.2),
			y = random:NextNumber(-0.45, 0.45) * height,
			speed = random:NextNumber(0.05, 0.2),
			spin = CFrame.Angles(random:NextNumber(0, 6), random:NextNumber(0, 6), 0),
		}
	end

	local clock = 0
	local connection = RunService.PreRender:Connect(function(dt)
		clock += dt
		for index, item in beams do
			local flicker = 1 + 0.35 * math.noise(clock * 9, index * 0.37)
			item.beam.Width0, item.beam.Width1 = item.width * flicker, item.width * flicker
		end
		light.Brightness = 8 + 2 * math.noise(clock * 6, 0.5)
		for _, rock in rocks do
			local angle = rock.angle + clock * rock.speed
			local spot = Vector3.new(math.cos(angle) * rock.reach, rock.y + math.sin(clock * 0.6 + rock.angle) * 0.6, math.sin(angle) * rock.reach * 0.5)
			rock.part.CFrame = at * CFrame.new(spot) * rock.spin * CFrame.Angles(clock * rock.speed, 0, 0)
		end
	end)
	model.Parent = workspace
	return model, function()
		connection:Disconnect()
		model:Destroy()
	end
end

return rift
```

The rift is flat. Turn it towards the main view, or add a second, narrower one at 90 degrees.

## Hanging cables and chains

Repeat one short mesh along a sagging curve: `y = sag * 4 * t * (t - 1)`. For chains, turn every second link by 90 degrees. Make the pieces 1.5 to 3 studs long, since thin ones vanish at a distance, and tint the end near the light.

## Grading

- `BloomEffect`: intensity 0.6 to 1, size 20 to 30, threshold about 1.2 to 1.6, so that only the edge blooms.
- `ColorCorrectionEffect`: contrast 0.1 to 0.2, slightly warm tint, only while the effect is active.
- If the edge looks like a fat blurry worm, the bloom is too strong. The white line must stay thin.

## Keep it fast

- One hero effect at a time. Run it on the client only.
- Overlapping transparent layers cost most when they fill the screen. At close range, turn off the halo and rays first.
- A guide for phones: under 60 particles alive, 1 or 2 lights without shadows, half the debris.
- Reuse rocks and beams. Stop updates when it is off screen or over 300 studs away.
- Reduce flicker and shake when the player asks for it, and never exceed three strong flashes a second.

## Check

- Pause on any frame. Is it a good picture?
- In grayscale, is the core darkest and the edge brightest?
- Hide the particles. Does it still work with the shape, edge and light alone? If not, fix those before adding more.

## Related skills

`roblox-vfx`, `roblox-energy-weapons`, `roblox-lighting`, `roblox-cutscenes`, `roblox-performance`

## Official docs

- [Beams](https://create.roblox.com/docs/effects/beams)
- [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)
- [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects)
- [Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere)
