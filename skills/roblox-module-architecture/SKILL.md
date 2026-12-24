---
name: roblox-module-architecture
description: Structure a Roblox codebase as services and controllers with an explicit startup order. Use when a project outgrows loose scripts, has circular requires, or needs a lightweight framework.
license: MIT
metadata:
  category: foundations
---

# Module architecture

Each server system is a service, each client system is a controller, and both are plain ModuleScripts. A single entry script starts them in two phases: `init` (set up own state, no calls to others) and then `start` (free to use others).

```luau
-- ServerScriptService/Main (Script)
local modules = {}
for _, child in script.Parent.Services:GetChildren() do
	if child:IsA("ModuleScript") then
		modules[child.Name] = require(child) :: any
	end
end

for name, module in modules do
	if module.init then
		local ok, err = xpcall(module.init, debug.traceback)
		if not ok then
			error(`{name}.init failed: {err}`)
		end
	end
end

for _, module in modules do
	if module.start then
		task.spawn(module.start)
	end
end
```

```luau
-- ServerScriptService/Services/CoinService (ModuleScript)
--!strict
local Players = game:GetService("Players")

local CoinService = {}
local balances: { [Player]: number } = {}

function CoinService.init()
	Players.PlayerRemoving:Connect(function(player)
		balances[player] = nil
	end)
end

function CoinService.add(player: Player, amount: number)
	balances[player] = (balances[player] or 0) + amount
end

function CoinService.get(player: Player): number
	return balances[player] or 0
end

return CoinService
```

## Rules

- One module, one responsibility. Other modules call its functions and never edit its tables.
- Put constants and content (items, waves, prices) in data modules. Adding a sword should not touch code.
- Dependencies point one way: features use core services, and core services never require features. Break a cycle by firing a signal, or by moving the shared part to a third module.
- Do not yield at the top level of a module. It blocks everyone who requires it.
- Handle players who joined before your `PlayerAdded` connection: connect, then loop over `Players:GetPlayers()`.

## Framework or not

Plain modules are enough for most games. If the project already uses a framework, follow it. Check that any community framework is still maintained before adopting it.

## Related skills

`roblox-project-structure`, `roblox-events-cleanup`

## Official docs

- [Reuse code](https://create.roblox.com/docs/scripting/module)
