---
name: roblox-rng-rolling
description: Build a roll for rarity game with server rolls, exact displayed odds, luck boosts, pity, auto roll, a collection index and crafting sinks. Use for aura RNG, roll for army or cars, or any 1 in N chase game.
license: MIT
metadata:
  category: games-simulator
---

# Roll for rarity games

One button, a moment of suspense and a result with a number on it. The game lasts only if old results stay useful and the next rare one always feels possible.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Sinks, content and reveal design are in `references/design.md`.

## Core loop

1. Press roll.
2. A short animation builds up.
3. The reveal shows name, rarity and odds.
4. Equip, keep or turn it into something.
5. Spend what you earned on luck, speed or a new area.
6. Roll again, or set auto roll and chat.

Early rolls should take 2 to 4 seconds, with something new every few rolls in the first ten minutes.

## Pick a version

| Version | What a roll gives | Must be excellent |
| --- | --- | --- |
| Aura RNG | A visual effect to show off | Effects and cutscenes |
| Roll an army | Units that fight | Combat that uses them |
| Roll for plants or cars | Income objects | The base or garden |
| Roll to fight | A fighting style | Balance across rarities |
| Trait RNG | A number such as height | A world that uses it |

The last three age better, because the result does something.

## Build order

1. A roll button, a table of ten results and server rolls.
2. A reveal that makes rare feel rare.
3. An index of found and unfound.
4. Saving (`roblox-player-data`).
5. A use for duplicates.
6. Luck, pity and auto roll.

## The key system

Each entry is "1 in N". The server checks from rarest to most common, and the same function that rolls also produces the displayed odds, so the two cannot disagree.

```luau
-- ServerScriptService/Rolls.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Entry = { name: string, oneIn: number }

local TABLE: { Entry } = { -- rarest first, last entry has oneIn 1
	{ name = "Eclipse", oneIn = 100000 },
	{ name = "Aurora", oneIn = 5000 },
	{ name = "Ember", oneIn = 250 },
	{ name = "Tide", oneIn = 20 },
	{ name = "Spark", oneIn = 4 },
	{ name = "Pebble", oneIn = 1 },
}
local COOLDOWN, PITY_AT, PITY_INDEX = 2, 600, 3

local rng = Random.new()
local nextRoll: { [Player]: number } = {}
local dry: { [Player]: number } = {}
local found: { [Player]: { [string]: number } } = {}

local remote = Instance.new("RemoteFunction")
remote.Name = "Roll"
remote.Parent = ReplicatedStorage

-- exact chance of each result at a given luck, in table order
local function odds(luck: number): { number }
	local chances: { number } = {}
	local left = 1
	for index, entry in TABLE do
		local p = if index == #TABLE then 1 else math.min(1, luck / entry.oneIn)
		chances[index] = left * p
		left *= 1 - p
	end
	return chances
end

local function pick(luck: number, best: number): number
	local chances = odds(luck)
	local last = math.min(best, #TABLE)
	local total = 0
	for index = 1, last do
		total += chances[index]
	end
	local ticket = rng:NextNumber() * total
	for index = 1, last do
		ticket -= chances[index]
		if ticket < 0 then
			return index
		end
	end
	return last
end

remote.OnServerInvoke = function(player: Player, action: unknown): { [string]: any }?
	local luck = math.clamp(tonumber(player:GetAttribute("Luck")) or 1, 1, 10)
	if action == "Odds" then
		local list: { [string]: number } = {}
		for index, chance in odds(luck) do
			list[TABLE[index].name] = chance * 100
		end
		return { odds = list, luck = luck, pityAt = PITY_AT, pity = dry[player] or 0 }
	elseif action ~= "Roll" then
		return nil
	end
	local now = os.clock()
	if now < (nextRoll[player] or 0) then
		return nil
	end
	nextRoll[player] = now + COOLDOWN
	local misses = (dry[player] or 0) + 1
	-- pity: the roll is drawn only from results at this rarity or better
	local index = pick(luck, if misses >= PITY_AT then PITY_INDEX else #TABLE)
	dry[player] = if index <= PITY_INDEX then 0 else misses
	local entry = TABLE[index]
	local bag = found[player] or {}
	found[player] = bag
	bag[entry.name] = (bag[entry.name] or 0) + 1
	return { name = entry.name, oneIn = entry.oneIn, count = bag[entry.name] }
end

Players.PlayerRemoving:Connect(function(player)
	nextRoll[player], dry[player], found[player] = nil, nil, nil
end)
```

Save `dry` and `found` in a real game, or leaving resets pity. The "1 in N" name is the base figure. With luck, or with pity, the true chance differs, so show the live percentages.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Roll cooldown | 2 to 3 s, upgradable to about 1 |
| Entries at launch | 30 to 60 |
| Top rarity | Reached server-wide every few hours |
| Pity | A guaranteed rare every 20 to 30 minutes of rolling |
| Luck potion | 2 times for 10 minutes |

## Map and interface

- Roll button low and central, result in the middle, auto roll beside it.
- A skip toggle, and a longer scene only for truly rare results.
- An odds button labeled with words, open before any purchase.

## Money

Games here sell quick roll, extra luck, auto roll, VIP, potions and starter packs, as `references/games.md` shows. This is the part to get right. Roblox treats luck boosts, pity and Robux-bought currency used on rolls as paid random items. Show numeric odds for every outcome, update them when a boost is active, and check `ArePaidRandomItemsRestricted` with PolicyService for each player. Read `roblox-paid-random-items`.

## Common mistakes

- Odds text that does not match the code.
- Rarity that only changes a color.
- Duplicates with no use.
- Announcing so many rare results that nobody looks.

## Test before launch

- Run a million rolls and compare with `odds`.
- Spam the function, and rejoin mid cooldown.
- Check a restricted player cannot buy luck.

## Related skills

`roblox-paid-random-items`, `roblox-loot-tables`, `roblox-inventory`, `roblox-player-data`, `roblox-cinematic-vfx`, `roblox-economy-balance`

## Official docs

- [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items)
- [PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService)
- [Developer products](https://create.roblox.com/docs/production/monetization/developer-products)
