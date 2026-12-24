---
name: roblox-terrain
description: Generate and edit Roblox terrain from scripts or the editor, including islands, caves, water and materials. Use for landscapes, heightmaps, noise worlds or destructible ground.
license: MIT
metadata:
  category: world
---

# Terrain

Terrain is a grid of 4-stud voxels. Each has a material and an occupancy from 0 to 1, and occupancy is what makes slopes smooth.

## Simple shapes

`workspace.Terrain:FillBlock(cframe, size, material)`, `FillBall(center, radius, material)`, `FillCylinder`, `FillWedge`, and `ReplaceMaterial(region, 4, from, to)`. Fill with `Enum.Material.Air` to dig.

## Bulk generation

`WriteVoxels` with whole chunks is much faster than thousands of `FillBlock` calls.

```luau
local terrain = workspace.Terrain
local CHUNK = 32 -- voxels per side, so 128 studs
local HEIGHT = 16 -- voxels tall
local SEED = 42

local function writeChunk(chunkX: number, chunkZ: number)
	local materials = table.create(CHUNK)
	local occupancy = table.create(CHUNK)
	for x = 1, CHUNK do
		materials[x], occupancy[x] = table.create(HEIGHT), table.create(HEIGHT)
		for y = 1, HEIGHT do
			materials[x][y], occupancy[x][y] = table.create(CHUNK), table.create(CHUNK)
		end
		for z = 1, CHUNK do
			local worldX, worldZ = chunkX * CHUNK + x, chunkZ * CHUNK + z
			local noise = math.noise(worldX / 40, worldZ / 40, SEED) * 5 + math.noise(worldX / 12, worldZ / 12, SEED) * 1.5
			local surface = 7 + noise
			for y = 1, HEIGHT do
				occupancy[x][y][z] = math.clamp(surface - y + 1, 0, 1)
				materials[x][y][z] = if surface - y > 2 then Enum.Material.Rock else Enum.Material.Grass
			end
		end
	end
	local corner = Vector3.new(chunkX * CHUNK, 0, chunkZ * CHUNK) * 4
	local region = Region3.new(corner, corner + Vector3.new(CHUNK, HEIGHT, CHUNK) * 4)
	terrain:WriteVoxels(region, 4, materials, occupancy)
end

for x = 0, 3 do
	for z = 0, 3 do
		writeChunk(x, z)
		task.wait()
	end
end
```

## Tips

- `math.noise` returns 0 at whole-number inputs. Always divide by a non-integer-friendly scale.
- Align regions to 4 studs, or use `Region3:ExpandToGrid(4)`.
- Color materials with `terrain:SetMaterialColor(material, color)`. Style water with `WaterColor`, `WaterTransparency`, `WaterWaveSize`.
- Grass blades (`Decoration`) look good and cost frames on phones.
- Combine terrain for ground with mesh rocks and cliffs for sharp shapes. Hide seams with props.

## Related skills

`roblox-procedural-generation`, `roblox-lighting`

## Official docs

- [Environmental terrain](https://create.roblox.com/docs/parts/terrain)
- [Terrain Editor](https://create.roblox.com/docs/studio/terrain-editor)
- [Terrain](https://create.roblox.com/docs/reference/engine/classes/Terrain)
