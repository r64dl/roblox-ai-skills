---
name: roblox-memory-leaks
description: Track down memory that keeps growing on client or server from connections, tables, instances and threads. Use when a server slows after hours or memory never falls.
license: MIT
metadata:
  category: performance
---

# Memory leaks

## Confirm

Developer Console (F9), Memory. Compare minute 5 and minute 30 with the same number of players. Growing `LuaHeap` means tables and closures. Growing `InstanceCount` means objects kept alive. Growing graphics textures mean new content each time.

Then take Luau heap snapshots before and after repeating a suspicious action 20 times, and compare them.

## Usual suspects

| Leak | Fix |
| --- | --- |
| `table[player] = ...` never removed | Clear it in `PlayerRemoving` |
| Connection to a long-lived object (`RunService`, a service) made per character or per menu | Store it, disconnect at the end |
| `Parent = nil` rather than `Destroy()` | `Destroy()` |
| Clone kept in a table after it was destroyed | Remove the entry |
| `while true` loop for an object that has gone | `while object.Parent do` |
| New `AnimationTrack` or `Sound` for each use | Load once, reuse |
| A cache with no limit | Limit it, or remove old entries |
| `BindToRenderStep` never unbound | `UnbindFromRenderStep` |

```luau
-- Quick check: which per-player tables outlive their players?
local Players = game:GetService("Players")
local watched: { [string]: { [any]: any } } = {}

local function watch(name: string, tbl: { [any]: any })
	watched[name] = tbl
end

task.spawn(function()
	while true do
		task.wait(60)
		for name, tbl in watched do
			local stale = 0
			for key in tbl do
				if typeof(key) == "Instance" and key:IsA("Player") and key.Parent ~= Players then
					stale += 1
				end
			end
			if stale > 0 then
				warn(`{name} still holds {stale} players who left`)
			end
		end
	end
end)

print(watch)
```

## Notes

- `Debris:AddItem` is fine for effects. It does destroy the object.
- Weak tables (`__mode = "k"`) do not dependably free instance keys. Clear them yourself.
- Player characters and `Player` objects are cleaned up depending on workspace settings. Do not hold references to them.
- Some growth in the first minutes is normal. A leak continues without end.
- Regular server restarts hide a leak. They are a bandage, not a cure.

## Related skills

`roblox-events-cleanup`, `roblox-performance`, `roblox-debugging`

## Official docs

- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
- [Memory usage](https://create.roblox.com/docs/studio/optimization/memory-usage)
- [Developer Console](https://create.roblox.com/docs/studio/developer-console)
