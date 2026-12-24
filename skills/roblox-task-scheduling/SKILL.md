---
name: roblox-task-scheduling
description: Use the task library, RunService frame events, debounces and cooldowns correctly. Use when writing loops, timers, delays or per-frame updates, or when code freezes or runs at the wrong time.
license: MIT
metadata:
  category: foundations
---

# Task scheduling

| Call | Meaning |
| --- | --- |
| `task.spawn(f, ...)` | Run now, return here when it yields |
| `task.defer(f, ...)` | Run later in this resumption cycle |
| `task.delay(n, f, ...)` | Run after n seconds |
| `task.wait(n)` | Pause this thread, returns the actual time waited |
| `task.cancel(thread)` | Stop a waiting thread |

`task.wait()` resumes no sooner than the next Heartbeat, and longer waits overshoot slightly. Compute timers from `os.clock()`, not by adding up waits.

## Frame events, in frame order

`RunService.PreRender` (client, camera and visuals), `PreAnimation`, `PreSimulation` (before physics, apply forces), `PostSimulation` (after physics), `Heartbeat` (general work). Always multiply rates by the `deltaTime` argument. Keep these handlers small.

## Debounce and cooldown

```luau
local part = script.Parent :: BasePart
local Players = game:GetService("Players")
local COOLDOWN = 1
local lastUse: { [Player]: number } = {}

part.Touched:Connect(function(hit)
	local player = Players:GetPlayerFromCharacter(hit.Parent)
	if not player then
		return
	end
	local now = os.clock()
	if now - (lastUse[player] or -math.huge) < COOLDOWN then
		return
	end
	lastUse[player] = now
	print(player.Name, "used the pad")
end)

Players.PlayerRemoving:Connect(function(player)
	lastUse[player] = nil
end)
```

Timestamps beat a shared `isBusy` boolean. They are per player and cannot get stuck when the handler errors.

## Loops

- Every `while true do` needs a yield on every path, or the script times out.
- Give loops an exit: `while model.Parent do`.
- One loop that updates 200 coins is cheaper than 200 scripts with a loop each.
- For a countdown shared with clients, replicate the end time using `workspace:GetServerTimeNow()` and let clients draw it. Do not fire a remote every second.

## Related skills

`roblox-events-cleanup`, `roblox-performance`

## Official docs

- [Schedule code](https://create.roblox.com/docs/scripting/scheduler)
- [Debounce patterns](https://create.roblox.com/docs/scripting/debounce)
- [task](https://create.roblox.com/docs/reference/engine/libraries/task)
