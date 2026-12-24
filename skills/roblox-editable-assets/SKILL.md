---
name: roblox-editable-assets
description: Create and change meshes and images at runtime with EditableMesh and EditableImage. Use for drawing apps, deformation, procedural shapes, minimaps or custom graphs.
license: MIT
metadata:
  category: tools
---

# Editable assets

In published games these APIs fail until the owner turns on **Allow Mesh / Image APIs** (Studio > Experience Settings > Security, or the Creator Dashboard settings). Only assets you have permission for can be loaded. They use a lot of memory, so check the current limits, and handle `nil` when creation fails.

## Image: a minimap

```luau
local AssetService = game:GetService("AssetService")
local SIZE = 128

local function drawMap(label: ImageLabel, center: Vector3, studsAcross: number)
	local image = AssetService:CreateEditableImage({ Size = Vector2.new(SIZE, SIZE) })
	if not image then
		return -- out of memory budget
	end
	local pixels = buffer.create(SIZE * SIZE * 4)
	local step = studsAcross / SIZE
	for y = 0, SIZE - 1 do
		for x = 0, SIZE - 1 do
			local origin = center + Vector3.new((x - SIZE / 2) * step, 200, (y - SIZE / 2) * step)
			local hit = workspace:Raycast(origin, Vector3.new(0, -500, 0))
			local color = if hit then hit.Instance.Color else Color3.new()
			if hit and hit.Instance == workspace.Terrain then
				color = workspace.Terrain:GetMaterialColor(hit.Material)
			end
			local offset = (y * SIZE + x) * 4
			buffer.writeu8(pixels, offset, color.R * 255)
			buffer.writeu8(pixels, offset + 1, color.G * 255)
			buffer.writeu8(pixels, offset + 2, color.B * 255)
			buffer.writeu8(pixels, offset + 3, 255)
		end
		if y % 8 == 0 then
			task.wait() -- spread the raycasts over frames
		end
	end
	image:WritePixelsBuffer(Vector2.zero, Vector2.new(SIZE, SIZE), pixels)
	label.ImageContent = Content.fromObject(image)
end

print(drawMap)
```

`GetMaterialColor` raises an error for materials that terrain does not support, such as water, so handle those separately.

## Mesh: a custom shape

```luau
local AssetService = game:GetService("AssetService")

local function makeQuad(width: number, height: number): MeshPart?
	local mesh = AssetService:CreateEditableMesh()
	if not mesh then
		return nil
	end
	local a = mesh:AddVertex(Vector3.new(-width / 2, 0, -height / 2))
	local b = mesh:AddVertex(Vector3.new(width / 2, 0, -height / 2))
	local c = mesh:AddVertex(Vector3.new(width / 2, 0, height / 2))
	local d = mesh:AddVertex(Vector3.new(-width / 2, 0, height / 2))
	mesh:AddTriangle(a, c, b) -- counter-clockwise seen from the visible side
	mesh:AddTriangle(a, d, c)
	local ok, part = pcall(function()
		return AssetService:CreateMeshPartAsync(Content.fromObject(mesh))
	end)
	return if ok then part else nil
end

print(makeQuad)
```

## Rules

- Write whole buffers. Drawing pixel by pixel through calls is slow.
- Editable content does not replicate. Send the data, and let each client build it.
- Call `Destroy` on editable objects when finished, to return memory.
- Collision does not follow later vertex changes. Create the part again if it must.
- Drawings that other players can see are user content. Read the safety rules first: free drawing between strangers needs moderation.

## Related skills

`roblox-procedural-generation`, `roblox-luau-performance`

## Official docs

- [EditableMesh](https://create.roblox.com/docs/reference/engine/classes/EditableMesh)
- [EditableImage](https://create.roblox.com/docs/reference/engine/classes/EditableImage)
- [AssetService](https://create.roblox.com/docs/reference/engine/classes/AssetService)
