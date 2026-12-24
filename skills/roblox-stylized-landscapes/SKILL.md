---
name: roblox-stylized-landscapes
description: Create vivid dreamlike outdoor scenes with bold skies, colored grass fields, giant trees and glowing accents. Use for fantasy worlds, hangouts, showcase maps and thumbnails.
license: MIT
metadata:
  category: art
---

# Stylized landscapes

These scenes work through **color contrast on a huge scale**, with very simple shapes. Choose the colors of the sky and the ground together, before building.

## Choose a color plan

| Plan | Ground | Sky | Accent |
| --- | --- | --- | --- |
| Coral dusk | Coral and plum grass | Apricot glow turning to indigo | Pale green lights |
| Frost dawn | Pale blue and lilac | Peach horizon | Red berries |
| Golden field | Amber and rust | Turquoise | White flowers |
| Night garden | Teal and navy | Violet with stars | Cyan glow |

Rules:

- Ground: three neighboring hues, such as coral, rose and plum, mixed blade by blade. One hue looks like plastic.
- The sky moves from warm on the light side to cool on the other. This gives direction with no extra work.
- One small area of the opposite color, such as a teal tree crown over coral grass.
- Keep the player's surroundings lighter or darker than typical avatars. Test with a dark outfit and a light one.

## Compose in layers

1. **Foreground**: large grass blades at the bottom of the frame.
2. **Middle**: open field with the player's path, and a ribbon of flowers or stones leading in.
3. **Hero**: one giant tree off center, at a third of the frame, partly cut off by the top edge. That is what makes it feel enormous.
4. **Background**: a low hill line with small trees. Use smaller trees far away to stretch the distance.
5. **Sky**: at least a third of the picture, with large painted clouds.

Keep the horizon at a third, never in the middle. Slope the field gently, so that the grass is seen from above.

## Giant tree

- Trunk 8 to 15 studs wide against a 5.5-stud player, twisting, with 3 to 5 heavy limbs. Roots rise high enough to matter to a player.
- Smooth tapered limbs with a tinted gradient, warm where the light hits.
- A crown of dark leaf masses with visible light gaps. Loose leaves at the edge break up the outline.
- Hang a few things from it at different lengths, and let small lights follow the big curves, so that its shape shows at night.

## Grass that covers a field

Use one mesh with 20 to 40 blades and repeat it. Each blade is a tapered, bent triangle strip, dark at the root and bright at the tip. Place clumps from the client, around the camera only, with a fixed seed so that the field never changes.

```luau
--!strict
local RunService = game:GetService("RunService")

local CELL, RADIUS = 6, 72
local HUES = { Color3.fromRGB(232, 104, 84), Color3.fromRGB(196, 72, 98), Color3.fromRGB(122, 58, 112) }

local function startGrass(clump: MeshPart, ground: { Instance })
	local folder = Instance.new("Folder")
	folder.Name = "Grass"
	folder.Parent = workspace
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = ground
	local cells: { [string]: BasePart | false } = {}
	local spare: { BasePart } = {}

	local function place(x: number, z: number): BasePart | false
		local random = Random.new(x * 73856093 + z * 19349663)
		local spot = Vector3.new((x + random:NextNumber(-0.4, 0.4)) * CELL, 500, (z + random:NextNumber(-0.4, 0.4)) * CELL)
		local hit = workspace:Raycast(spot, Vector3.new(0, -1000, 0), params)
		if not hit or hit.Normal.Y < 0.7 then
			return false -- nothing here, or too steep
		end
		local part = table.remove(spare) or clump:Clone()
		part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch, part.CastShadow = true, false, false, false, false
		part.Size = clump.Size * random:NextNumber(0.8, 1.35)
		-- slow noise makes patches of color instead of confetti
		local patch = math.noise(x * 0.15, z * 0.15, 0.5) + random:NextNumber(-0.25, 0.25)
		part.Color = HUES[math.clamp(math.floor((patch + 0.5) * #HUES) + 1, 1, #HUES)]
		part.CFrame = CFrame.new(hit.Position) * CFrame.Angles(0, random:NextNumber(0, math.pi * 2), 0) * CFrame.new(0, part.Size.Y / 2, 0)
		part.Parent = folder
		return part
	end

	local lastX, lastZ = math.huge, math.huge
	RunService.Heartbeat:Connect(function()
		local position = workspace.CurrentCamera.CFrame.Position
		local cx, cz = math.round(position.X / CELL), math.round(position.Z / CELL)
		if cx == lastX and cz == lastZ then
			return
		end
		lastX, lastZ = cx, cz
		local reach = math.ceil(RADIUS / CELL)
		for key, part in cells do
			local x, z = string.match(key, "(-?%d+),(-?%d+)")
			local dx, dz = (tonumber(x) :: number) - cx, (tonumber(z) :: number) - cz
			if dx * dx + dz * dz > (reach + 1) ^ 2 then
				if part then
					part.Parent = nil
					table.insert(spare, part)
				end
				cells[key] = nil
			end
		end
		for x = cx - reach, cx + reach do
			for z = cz - reach, cz + reach do
				local key = `{x},{z}`
				if (x - cx) ^ 2 + (z - cz) ^ 2 <= reach * reach and cells[key] == nil then
					cells[key] = place(x, z)
				end
			end
		end
	end)
end

return startGrass
```

This makes about 450 clumps. Lower `RADIUS` on weak devices, and color the ground beneath like the grass, so that the edge of the grass is hard to see.

## Sky and light

- A custom `Sky` with painted clouds does more than any effect. Make the six faces from one panorama you drew or have a licence for.
- `Atmosphere.Color` the same as the horizon, so that the hills melt into it. `Density` 0.25 to 0.35.
- `ColorCorrectionEffect`: saturation 0.1 to 0.25. Beyond that, detail burns out to flat color.
- `BloomEffect` with a high threshold, so that only lamps glow and not the whole field.
- Tint `OutdoorAmbient` with the sky color. Gray shadows ruin the dream.

## Check

- Squint: do sky, field and tree separate into three values?
- Stand a player in it. Can you find them at once?
- Walk for a minute. Is there a new thing to see every 10 seconds?
- Test on a phone at low graphics. Grass is the first thing to reduce.

## Related skills

`roblox-art-direction`, `roblox-lighting`, `roblox-terrain`, `roblox-performance`

## Official docs

- [Global lighting](https://create.roblox.com/docs/environment/lighting)
- [Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere)
- [Skyboxes](https://create.roblox.com/docs/environment/skybox)
- [Environmental terrain](https://create.roblox.com/docs/parts/terrain)
