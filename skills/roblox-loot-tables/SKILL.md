---
name: roblox-loot-tables
description: Create weighted random drops, rarity tiers, luck and pity systems with testable odds. Use for chests, enemy drops, fishing, eggs or random rewards.
license: MIT
metadata:
  category: systems
---

# Loot tables

```luau
--!strict
export type Entry = { id: string, weight: number, rarity: number }
local Loot = {}

function Loot.roll(entries: { Entry }, random: Random, luck: number?): Entry
	local multiplier = luck or 1
	local total = 0
	local weights = table.create(#entries)
	for index, entry in entries do
		-- luck raises rare entries only, common ones keep their weight
		weights[index] = entry.weight * (if entry.rarity >= 3 then multiplier else 1)
		total += weights[index]
	end
	local pick = random:NextNumber() * total
	for index, entry in entries do
		pick -= weights[index]
		if pick < 0 then
			return entry
		end
	end
	return entries[#entries]
end

function Loot.odds(entries: { Entry }): { [string]: number }
	local total = 0
	for _, entry in entries do
		total += entry.weight
	end
	local result = {}
	for _, entry in entries do
		result[entry.id] = entry.weight / total * 100
	end
	return result
end

-- Check the table by simulating it
local TABLE: { Entry } = {
	{ id = "Coal", weight = 70, rarity = 1 },
	{ id = "Ruby", weight = 25, rarity = 2 },
	{ id = "Star", weight = 5, rarity = 3 },
}
local random, counts = Random.new(1), {} :: { [string]: number }
for _ = 1, 100000 do
	local id = Loot.roll(TABLE, random).id
	counts[id] = (counts[id] or 0) + 1
end
print(counts, Loot.odds(TABLE))

return Loot
```

## Rules

- Roll on the server only. The client learns the result.
- Weights do not need to add up to 100. Compute the displayed percentages from the same table, so they cannot disagree.
- If a roll can be bought with Robux, or with currency bought with Robux, showing odds and following region rules is required. Luck boosts must show the changed odds.

## Pity

Count failures in player data. Guarantee the rare item at N, or raise its weight gradually after some point. At 1% there is a 37% chance of no success in 100 tries, so without pity many players will feel cheated.

## Expected value

Average reward per roll is the sum of chance × value. Compare it with the cost and time of a roll before you release it.

## Related skills

`roblox-paid-random-items`, `roblox-inventory`, `roblox-economy-balance`

## Official docs

- [Random](https://create.roblox.com/docs/reference/engine/datatypes/Random)
