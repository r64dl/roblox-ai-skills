---
name: roblox-factory-automation
description: Build a factory or automation game with droppers, conveyors, processors, sellers, bottlenecks and offline production. Use for conveyor tycoons, product factories or planning-style industry games.
license: MIT
metadata:
  category: games-building-vehicles
---

# Factories and automation

A factory game hands the player a machine to improve. The pleasure is seeing goods move, finding the slow step and fixing it.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. Produce a raw item.
2. Carry it through steps that each add value.
3. Sell it.
4. Buy a faster, bigger or new machine.
5. Watch a new bottleneck appear and solve that one.

Early on, the player should do one step by hand, so the first automation feels like a gift.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Button tycoon | A factory that rises piece by piece | Pacing and spectacle |
| Free layout | Placing droppers and upgraders | Build tools and item variety |
| Hand-made then hired | Crafting a product | The minigames and the handover |
| Planner | Ratios and chains | Information screens and logistics |
| Worker shift | Doing a station in a team | Clear tasks and a shared goal |

## Build order

1. A source, one belt and a seller, with cubes.
2. A processor that doubles value but is slower than the source.
3. An upgrade for each of the three.
4. Saving of bought machines and placement (`roblox-player-data`, `roblox-tycoon`).
5. A second product that needs two inputs.
6. Rebirth, offline production and visiting.

## The key system

Do not use physics parts as inventory. Parts fall off belts, stack up and cost the server. Simulate each line as buffers and rates, and let clients draw items that match.

```luau
-- ServerScriptService/Factory.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Machine = { rate: number, progress: number, held: number, capacity: number, value: number, level: number }
type Line = { machines: { Machine }, cash: number }

local TICK, MAX_LEVEL = 0.5, 25
local upgrade = Instance.new("RemoteFunction")
upgrade.Name = "UpgradeMachine"
upgrade.Parent = ReplicatedStorage

local lines: { [Player]: Line } = {}

local function machine(rate: number, value: number): Machine
	return { rate = rate, progress = 0, held = 0, capacity = 20, value = value, level = 1 }
end

local function step(line: Line, dt: number)
	-- walk from the seller back to the source so room frees up before it is needed
	for index = #line.machines, 1, -1 do
		local current = line.machines[index]
		local nextOne = line.machines[index + 1]
		local available = if index == 1 then math.huge else current.held
		local room = if nextOne then nextOne.capacity - nextOne.held else math.huge
		current.progress = math.min(current.progress + current.rate * current.level * dt, current.capacity)
		local moved = math.floor(math.min(current.progress, available, room))
		if moved > 0 then
			current.progress -= moved
			if index > 1 then
				current.held -= moved
			end
			if nextOne then
				nextOne.held += moved
			else
				line.cash += moved * current.value
			end
		end
	end
end

local function priceOf(level: number): number
	return math.floor(50 * 1.35 ^ (level - 1))
end

upgrade.OnServerInvoke = function(player: Player, index: unknown): (boolean, number)
	local line = lines[player]
	if not line or typeof(index) ~= "number" or index ~= index or index % 1 ~= 0 then
		return false, 0
	end
	local target = line.machines[index]
	if not target or target.level >= MAX_LEVEL then
		return false, 0
	end
	local price = priceOf(target.level)
	if line.cash < price then
		return false, price
	end
	line.cash -= price
	target.level += 1
	return true, target.level
end

local function added(player: Player)
	-- source, processor, seller: the seller's value is the price of a finished item
	lines[player] = { machines = { machine(1, 0), machine(0.6, 0), machine(2, 5) }, cash = 0 }
end
Players.PlayerAdded:Connect(added)
for _, player in Players:GetPlayers() do
	added(player)
end
Players.PlayerRemoving:Connect(function(player)
	lines[player] = nil
end)

task.spawn(function()
	while true do
		local dt = task.wait(TICK)
		for player, line in lines do
			step(line, dt)
			player:SetAttribute("Cash", math.floor(line.cash))
			for index, current in line.machines do
				player:SetAttribute("Held" .. index, current.held)
			end
		end
	end
end)
```

A full buffer in front of a machine is the bottleneck. Publish it and draw a pile there, so players read the problem without a menu. No remote can create items or money.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First sale | Within 15 seconds |
| First automation | After 1 to 2 minutes |
| Level price growth | 1.3 to 1.5 times per level |
| Value per processing step | 1.5 to 3 times |
| Buffer size | 20 items |
| Items drawn per line | Under 30 |
| Offline cap | 4 to 8 hours of current income |

## Map and interface

- Lay the line so it reads left to right, or around the player's plot in one loop.
- Put each upgrade button beside its machine with price and effect.
- Show income per minute, and what it becomes after the purchase.
- Color inputs and outputs differently and add arrows made of parts.
- Keep the seller visible from spawn.

## Money

These games often sell double cash, faster belts or droppers, auto collect or auto buy, extra plots and special machines. `references/games.md` lists prices. Sell speed and looks, keep every machine type reachable by play, and if machines come from random boxes bought with paid currency, follow `roblox-paid-random-items`.

## Common mistakes

- Physical drops that lag the server.
- Upgrading the source when the processor is the limit, with no hint.
- Long waits with nothing to do or decide.
- Numbers that explode past what the interface can format.
- Saving position data in world coordinates, so plots break.

## Test before launch

- Send bad indexes, NaN and repeated upgrade calls.
- Fill every buffer and confirm nothing is lost or created.
- Leave and rejoin, then compare machines and cash.
- Fill the server with finished factories on a phone.
- Ask a new player which machine is slowest.

## Related skills

`roblox-tycoon`, `roblox-placement-system`, `roblox-player-data`, `roblox-economy-balance`, `roblox-luau-performance`, `roblox-shop-tycoon`

## Official docs

- [Remote events and functions](https://create.roblox.com/docs/scripting/events/remote)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
- [Performance optimization](https://create.roblox.com/docs/performance-optimization)
