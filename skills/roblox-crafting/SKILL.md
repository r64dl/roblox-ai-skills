---
name: roblox-crafting
description: Build crafting, smelting, upgrades and recipes with server checks and timers that continue offline. Use for survival, RPG or factory games.
license: MIT
metadata:
  category: systems
---

# Crafting

```luau
--!strict
type Recipe = { inputs: { [string]: number }, output: string, amount: number, seconds: number, station: string? }
type Job = { recipe: string, finishAt: number }
type Data = { items: { [string]: number }, jobs: { Job } }

local Recipes: { [string]: Recipe } = {
	IronBar = { inputs = { IronOre = 3, Coal = 1 }, output = "IronBar", amount = 1, seconds = 30, station = "Furnace" },
}
local MAX_JOBS = 3
local Crafting = {}

function Crafting.start(data: Data, id: string, station: string?): (boolean, string?)
	local recipe = Recipes[id]
	if not recipe then
		return false, "Unknown"
	end
	if recipe.station and recipe.station ~= station then
		return false, "WrongStation"
	end
	if #data.jobs >= MAX_JOBS then
		return false, "Busy"
	end
	for item, needed in recipe.inputs do -- check all first
		if (data.items[item] or 0) < needed then
			return false, "Missing"
		end
	end
	for item, needed in recipe.inputs do -- then take all
		data.items[item] -= needed
	end
	table.insert(data.jobs, { recipe = id, finishAt = os.time() + recipe.seconds })
	return true
end

function Crafting.collect(data: Data): { [string]: number }
	local made: { [string]: number } = {}
	local now = os.time()
	for index = #data.jobs, 1, -1 do
		local job = data.jobs[index]
		local recipe = Recipes[job.recipe]
		if recipe and now >= job.finishAt then
			table.remove(data.jobs, index)
			made[recipe.output] = (made[recipe.output] or 0) + recipe.amount
			data.items[recipe.output] = (data.items[recipe.output] or 0) + recipe.amount
		end
	end
	return made
end

return Crafting
```

Saving the finish time with `os.time()` makes timers continue while the player is offline. The server decides which station the player is standing at.

## Design

- Show missing ingredients and where to find them. Mark recipes that can be made now.
- Every early material needs a late-game use, or it becomes clutter.
- Three layers (raw, refined, final) are enough depth for most games.
- "Craft max" and hold-to-craft save hundreds of clicks.
- If upgrades can fail, show the chance. If Robux can affect it, the paid random item rules apply.

## Related skills

`roblox-inventory`, `roblox-economy-balance`, `roblox-loot-tables`

## Official docs

- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
