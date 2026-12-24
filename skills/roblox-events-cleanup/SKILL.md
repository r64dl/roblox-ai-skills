---
name: roblox-events-cleanup
description: Connect to events safely and clean up connections, instances and threads when their owner goes away. Use when wiring events, writing a custom signal, or fixing handlers that fire twice.
license: MIT
metadata:
  category: foundations
---

# Events cleanup

## Core habits

- Keep the `RBXScriptConnection` and call `:Disconnect()` when finished. Use `:Once` for single-use handlers.
- `Destroy()` disconnects connections on that instance and its descendants. It does not stop your threads, or connections on other objects such as `RunService`.
- Connect to `CharacterAdded` once per player, and also handle a character that already exists.
- Handlers may run deferred (`Workspace.SignalBehavior`). Do not rely on a handler running before the next line, and check that the instance still has a parent.

## A small cleanup helper

```luau
--!strict
local Cleaner = {}
Cleaner.__index = Cleaner

export type Cleaner = typeof(setmetatable({} :: { tasks: { any } }, Cleaner))

function Cleaner.new(): Cleaner
	return setmetatable({ tasks = {} :: { any } }, Cleaner)
end

function Cleaner.add<T>(self: Cleaner, item: T): T
	table.insert(self.tasks, item)
	return item
end

function Cleaner.clean(self: Cleaner)
	local tasks = self.tasks
	self.tasks = {}
	for index = #tasks, 1, -1 do
		local item = tasks[index]
		local kind = typeof(item)
		if kind == "RBXScriptConnection" then
			item:Disconnect()
		elseif kind == "Instance" then
			item:Destroy()
		elseif kind == "thread" then
			pcall(task.cancel, item)
		elseif kind == "function" then
			item()
		end
	end
end

return Cleaner
```

Community libraries such as Trove, Maid and Janitor do the same job. Use whichever the project already has.

## Per-player state

```luau
local Players = game:GetService("Players")

local function onCharacter(character: Model)
	local humanoid = character:WaitForChild("Humanoid") :: Humanoid
	humanoid.Died:Once(function()
		print(character.Name, "died")
	end)
end

local function onPlayer(player: Player)
	player.CharacterAdded:Connect(onCharacter)
	if player.Character then
		onCharacter(player.Character)
	end
end

Players.PlayerAdded:Connect(onPlayer)
for _, player in Players:GetPlayers() do
	task.spawn(onPlayer, player)
end
```

## Fires twice?

Look for a connection made inside another handler (each respawn or menu open adds one more), a script cloned with its parent, or a LocalScript in a ScreenGui whose `ResetOnSpawn` is on.

## Related skills

`roblox-memory-leaks`, `roblox-oop-patterns`

## Official docs

- [Events](https://create.roblox.com/docs/scripting/events)
- [Bindable events and callbacks](https://create.roblox.com/docs/scripting/events/bindable)
