---
name: roblox-garden-growing
description: Build a garden or farm game with plots, real time crop growth that continues offline, seed shop restocks, mutations, harvest and selling. Use for grow a plant games, idle gardens, crop or animal farms.
license: MIT
metadata:
  category: games-simulator
---

# Garden and crop growing

A garden makes time visible. Players plant, leave and return to something bigger, and hope that this time it grew into something strange.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Weather, restocks and content are in `references/design.md`.

## Core loop

1. Buy a seed.
2. Plant it on your plot.
3. Watch it grow, or go and do something else.
4. Harvest, with a chance of a special form.
5. Sell, then buy better seeds, more soil and tools.
6. Show the garden to others.

The first harvest should be ready within 30 to 60 seconds.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Rare seed garden | Restocks and mutations | Shop excitement, looks |
| Working farm | Machines and fields | Driving, field feedback |
| Animal farm | Caring for creatures | Animals with character |
| Dig or pull | Surprise at the reveal | The moment of pulling |
| Garden defense | Plants that fight | Waves and placement |

## Build order

1. One soil patch, one seed, growth you can see.
2. Harvest and sell.
3. Saving with timestamps (`roblox-player-data`).
4. A shop with four seeds and restocks.
5. Mutations and weather.
6. Plot expansion and decoration (`roblox-placement-system`).

## The key system

Store when each plant was planted, not how grown it is. Growth is then correct after lag, a rejoin or a week away, with no timers to restore. Each plot is a Model in `workspace.Plots` with an `OwnerId` and soil parts named 1, 2, 3 and so on.

```luau
-- ServerScriptService/Garden.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Seed = { price: number, seconds: number, value: number }
type Plant = { seed: string, plantedAt: number, roll: number }
type Garden = { coins: number, seeds: { [string]: number }, plants: { [string]: Plant } }

local SEEDS: { [string]: Seed } = {
	Radish = { price = 10, seconds = 40, value = 18 },
	Pumpkin = { price = 120, seconds = 600, value = 320 },
	Moonflower = { price = 900, seconds = 3600, value = 3000 },
}

local remote = Instance.new("RemoteFunction")
remote.Name = "Garden"
remote.Parent = ReplicatedStorage

local gardens: { [Player]: Garden } = {}
local rng = Random.new()

local function soilOf(player: Player, slot: string): BasePart?
	for _, plot in workspace:WaitForChild("Plots"):GetChildren() do
		if plot:GetAttribute("OwnerId") == player.UserId then
			local soil = plot:FindFirstChild(slot)
			if soil and soil:IsA("BasePart") then
				return soil
			end
		end
	end
	return nil
end

local function progress(plant: Plant): number
	local age = os.time() - plant.plantedAt
	return math.clamp(age / SEEDS[plant.seed].seconds, 0, 1)
end

local function mutationOf(plant: Plant): (string, number)
	if plant.roll < 0.01 then
		return "Gold", 10
	elseif plant.roll < 0.08 then
		return "Giant", 3
	end
	return "Plain", 1
end

local function show(soil: BasePart, plant: Plant?)
	soil:SetAttribute("Seed", plant and plant.seed)
	soil:SetAttribute("PlantedAt", plant and plant.plantedAt)
	soil:SetAttribute("Seconds", plant and SEEDS[plant.seed].seconds)
end

remote.OnServerInvoke = function(player: Player, action: unknown, slot: unknown, seedName: unknown): { [string]: any }?
	local garden = gardens[player]
	if not garden or typeof(slot) ~= "string" then
		return nil
	end
	if action == "Buy" then
		local seed = SEEDS[slot]
		if not seed or garden.coins < seed.price then
			return nil
		end
		garden.coins -= seed.price
		garden.seeds[slot] = (garden.seeds[slot] or 0) + 1
		return { coins = garden.coins }
	end
	local soil = soilOf(player, slot)
	local character = player.Character
	if not soil or not character or (character:GetPivot().Position - soil.Position).Magnitude > 14 then
		return nil
	end
	local plant = garden.plants[slot]
	if action == "Plant" and typeof(seedName) == "string" then
		local held = garden.seeds[seedName] or 0
		if plant or held < 1 or not SEEDS[seedName] then
			return nil
		end
		garden.seeds[seedName] = held - 1
		local new: Plant = { seed = seedName, plantedAt = os.time(), roll = rng:NextNumber() }
		garden.plants[slot] = new
		show(soil, new)
		return { planted = seedName }
	elseif action == "Harvest" and plant and progress(plant) >= 1 then
		local name, factor = mutationOf(plant)
		garden.plants[slot] = nil
		garden.coins += SEEDS[plant.seed].value * factor
		show(soil, nil)
		return { seed = plant.seed, mutation = name, coins = garden.coins }
	end
	return nil
end

Players.PlayerAdded:Connect(function(player)
	-- load here, then call show() for each saved plant
	gardens[player] = { coins = 50, seeds = {}, plants = {} }
end)

Players.PlayerRemoving:Connect(function(player)
	gardens[player] = nil -- save first in a real game
end)
```

Clients grow the visual from `PlantedAt` and `Seconds` using `workspace:GetServerTimeNow()`. The mutation is rolled at planting and never sent early. Plot assignment is left to you.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First crop | 40 s |
| Range of crops | Under 1 minute to several hours |
| Profit | About double the seed price, more for long crops per harvest |
| Restock | Every 5 minutes |
| Plot | 9 patches, expandable |

## Map and interface

- The shop and seller sit in the middle, plots around them.
- Each patch shows name and time left when close.
- Ripe plants bounce or sparkle so they can be found at a glance.

## Money

Garden games sell extra plot space, auto collect, growth boosts, sprinklers, lucky tools and offline bonuses. See `references/games.md`. Seed packs with random contents, or paid mutation luck, follow `roblox-paid-random-items`.

## Common mistakes

- Plants that die while away. Punishment drives players off.
- Counting growth with a loop.
- A best crop that makes every other seed pointless.
- Hundreds of parts per plant.

## Test before launch

- Plant, leave, rejoin early and late.
- Harvest twice quickly.
- Fill every plot on a full server and check frame rate.

## Related skills

`roblox-player-data`, `roblox-placement-system`, `roblox-weather-daynight`, `roblox-economy-balance`, `roblox-inventory`, `roblox-notifications`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores)
- [Attributes](https://create.roblox.com/docs/scripting/attributes)
