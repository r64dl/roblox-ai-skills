---
name: roblox-npc-pathfinding
description: Move NPCs around obstacles with PathfindingService, waypoints, jumps, costs and re-pathing. Use when an NPC should walk to a point, follow a player, or gets stuck.
license: MIT
metadata:
  category: characters
---

# Npc pathfinding

```luau
local PathfindingService = game:GetService("PathfindingService")

local AGENT = {
	AgentRadius = 2.5,
	AgentHeight = 6,
	AgentCanJump = true,
	Costs = { Water = 20, Danger = math.huge },
}

local function walkTo(npc: Model, goal: Vector3): boolean
	local humanoid = npc:FindFirstChildOfClass("Humanoid") :: Humanoid
	for _ = 1, 3 do -- try again if the way becomes blocked
		local path = PathfindingService:CreatePath(AGENT)
		local ok = pcall(function()
			path:ComputeAsync(npc:GetPivot().Position, goal)
		end)
		if not ok or path.Status ~= Enum.PathStatus.Success then
			return false
		end
		local waypoints = path:GetWaypoints()
		local current, blocked = 2, false
		local connection = path.Blocked:Connect(function(index)
			if index >= current then
				blocked = true
			end
		end)
		for index = 2, #waypoints do -- the first is where we already stand
			current = index
			local waypoint = waypoints[index]
			if waypoint.Action == Enum.PathWaypointAction.Jump then
				humanoid.Jump = true
			end
			humanoid:MoveTo(waypoint.Position)
			local reached = humanoid.MoveToFinished:Wait() -- false after 8 seconds
			if not reached or blocked or humanoid.Health <= 0 then
				blocked = true
				break
			end
		end
		connection:Disconnect()
		if humanoid.Health <= 0 then
			return false
		end
		if not blocked then
			return true
		end
	end
	return false
end

print(walkTo)
```

## Chasing a moving target

- With clear line of sight and level ground, skip pathfinding and call `MoveTo(target)` every 0.1 to 0.2 seconds. It is cheaper and smoother.
- Otherwise recompute every 0.5 to 1 second, or when the target has moved more than about 8 studs. Never every frame.
- Stagger updates across NPCs so 50 of them do not compute at once.

## Shaping paths

- `PathfindingModifier` with a `Label` in a volume, plus `Costs`, makes areas preferred or forbidden. `PassThrough = true` lets paths go through doors that will open.
- `PathfindingLink` joins two attachments for ladders, jumps, boats or teleporters.
- Turn on navigation mesh display in Studio to see what the agent sees.

## Stuck?

- `AgentRadius` is too large for the doorway, or too small so it scrapes corners.
- The goal is inside a wall or in the air. Raycast it down to the floor first.
- The NPC stutters near players: call `SetNetworkOwner(nil)` on its root part.
- Its parts are anchored.

## Related skills

`roblox-enemy-ai`, `roblox-network-ownership`

## Official docs

- [Pathfinding](https://create.roblox.com/docs/characters/pathfinding)
- [PathfindingService](https://create.roblox.com/docs/reference/engine/classes/PathfindingService)
