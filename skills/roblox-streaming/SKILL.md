---
name: roblox-streaming
description: Make scripts and maps work with instance streaming, and tune it for big worlds. Use when parts are missing on the client, WaitForChild hangs, or a large map uses too much memory.
license: MIT
metadata:
  category: world
---

# Streaming

Streaming is on by default in new places. The client then holds only nearby 3D content, so **a client script can never assume a Workspace part exists**.

## Safe client patterns

| Instead of | Do |
| --- | --- |
| `workspace.Map.Door.Handle` at the top of a script | React with a CollectionService tag when it streams in |
| Keeping a part reference forever | Check `part.Parent`, and handle removal |
| Measuring distance to a far part | Replicate its position as an attribute, or keep a data table |
| Sending a part to a client | Send an id or a position. The instance may arrive as `nil` |

## Per-model control

Set `Model.ModelStreamingMode`:

- `Atomic`: the whole model arrives together. Use for vehicles, doors and anything scripted as a unit.
- `Persistent`: never streams out. Use sparingly, for things every client always needs. Wait with `workspace.PersistentLoaded`.
- `PersistentPerPlayer`: persistent for players you add.
- `Nonatomic`: the default.

## Before moving a player far

```luau
-- Server
local function safeTeleport(player: Player, destination: CFrame)
	local character = player.Character
	if not character then
		return
	end
	pcall(function()
		player:RequestStreamAroundAsync(destination.Position, 5)
	end)
	if character.Parent then
		character:PivotTo(destination)
	end
end

print(safeTeleport)
```

## Tuning (set in Studio, not by script)

- `StreamingMinRadius`: raise only if things nearby pop in. It costs memory and bandwidth.
- `StreamingTargetRadius`: lower it to help phones.
- `StreamOutBehavior`: `Opportunistic` frees memory sooner.
- `ModelStreamingBehavior = Improved` for more efficient model streaming.
- `StreamingIntegrityMode`: pause rather than let players fall through missing ground.
- `Model.LevelOfDetail = SLIM` keeps distant models visible as light stand-ins.

Test with a small target radius in Studio. It exposes hidden assumptions fast.

## Related skills

`roblox-performance`, `roblox-attributes-tags`, `roblox-teleport-matchmaking`

## Official docs

- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Techniques and conversion](https://create.roblox.com/docs/workspace/streaming/techniques)
- [SLIM](https://create.roblox.com/docs/workspace/streaming/slim)
