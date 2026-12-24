---
name: roblox-placement-system
description: Let players place, rotate, move and save furniture or buildings on a grid with server checks. Use for housing, tycoons, tower defense or sandbox building.
license: MIT
metadata:
  category: systems
---

# Placement system

The client shows a ghost and sends item id, relative position and rotation. The server repeats every check and places the real object.

```luau
-- Shared module: used by both the preview and the server
--!strict
local Placement = {}
local GRID = 2

function Placement.snap(plot: BasePart, worldPoint: Vector3, rotation: number, size: Vector3): CFrame
	local steps = math.round(rotation / 90) % 4
	local footprint = if steps % 2 == 1 then Vector3.new(size.Z, size.Y, size.X) else size
	local point = plot.CFrame:PointToObjectSpace(worldPoint)
	local function axis(value: number, length: number, plotLength: number): number
		local limit = plotLength / 2 - length / 2
		-- align the edges, not the center, to grid lines
		local offset = (length / 2) % GRID
		local snapped = math.round((value - offset) / GRID) * GRID + offset
		return math.clamp(snapped, -limit, limit)
	end
	local x = axis(point.X, footprint.X, plot.Size.X)
	local z = axis(point.Z, footprint.Z, plot.Size.Z)
	return plot.CFrame * CFrame.new(x, plot.Size.Y / 2 + size.Y / 2, z) * CFrame.Angles(0, math.rad(steps * 90), 0)
end

function Placement.isFree(cframe: CFrame, size: Vector3, placed: Instance): boolean
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = { placed }
	-- shrink a little, so touching neighbors do not count
	return #workspace:GetPartBoundsInBox(cframe, size - Vector3.new(0.1, 0.1, 0.1), params) == 0
end

return Placement
```

## Server handler

1. The plot belongs to this player. Take the plot from the server's own table, not from the client.
2. The id exists, and the player owns one that is not placed.
3. Position is a finite `Vector3`, and rotation is a finite number.
4. Snap again, then test `isFree`. Items limit not reached.
5. Remove from inventory, clone, set the pivot, parent.

Models need an accurate bounding box. Add an invisible hitbox part as `PrimaryPart` and use its size.

## Saving

Store relative values: `{ id, x, z, r }` per item, with positions from `plot.CFrame:ToObjectSpace`. The same base then loads on any plot. Load in batches of about 20 per frame.

## Feel

- Green or red ghost, a soft click on each grid step, a pop on placing.
- Rotate with R, a shoulder button, or an on-screen button.
- Touch: drag the ghost, and confirm with a separate button.
- Undo and "pick up everything" prevent frustration.

## Related skills

`roblox-raycasting`, `roblox-player-data`, `roblox-tower-defense`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [CFrames](https://create.roblox.com/docs/workspace/cframes)
- [3D drag detectors](https://create.roblox.com/docs/ui/3D-drag-detectors)
