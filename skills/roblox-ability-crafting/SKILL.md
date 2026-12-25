---
name: roblox-ability-crafting
description: Build a game where players combine elements or forces into their own attacks, discover recipes, fill an ability book and test builds in an arena. Use for element fusion fighting, ability crafting and discover-by-mixing games.
license: MIT
metadata:
  category: games-action
---

# Combine and craft abilities

The promise is authorship. A player who mixes wind with shadow and gets something they did not expect owns that move in a way no shop item can match. Discovery and fighting feed each other: new mixes to try, and someone to try them on.

`references/games.md` shows real games of this kind. `references/design.md` covers recipe data, discovery, balance, rolls and updates.

Use your own element names, move names and characters. Many games here borrow from anime. Read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Core loop

1. Pick two or three ingredients.
2. See the new ability and its stats.
3. Try it on a dummy.
4. Take it into an arena.
5. Earn essence by fighting.
6. Unlock new ingredients, which multiplies the recipes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Fighting fusion | Making a move and winning with it | Balance |
| Discovery book | Finding every result | Surprise and the book screen |
| Co-op mixing | Solving with a friend | Communication |
| Rolled abilities | Luck and rarity | Honest odds and useful commons |
| Material sandbox | Watching things react | Simulation performance |

## Build order

1. Four elements and six pair results, all playable.
2. The combine screen with a preview.
3. A dummy, then an arena.
4. Saved discoveries and loadouts (`roblox-player-data`, `roblox-inventory`).
5. A third slot as a modifier.
6. New elements on a schedule.

## The key system

Do not hand write every ability. Each element contributes a few traits. The server combines the traits into a move, so twelve elements give 66 pairs without 66 scripts, and you can override the special ones by name.

```luau
-- ServerScriptService/Crafting.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Element = { damage: number, radius: number, speed: number, effect: string, cost: number }
type Ability = { name: string, damage: number, radius: number, speed: number, effects: { string }, cooldown: number }

local ELEMENTS: { [string]: Element } = {
	Heat = { damage = 30, radius = 5, speed = 70, effect = "Burn", cost = 3 },
	Wind = { damage = 14, radius = 9, speed = 110, effect = "Push", cost = 2 },
	Stone = { damage = 34, radius = 4, speed = 50, effect = "Stagger", cost = 3 },
	Frost = { damage = 18, radius = 6, speed = 75, effect = "Slow", cost = 2 },
}
local NAMED: { [string]: string } = { ["Heat+Wind"] = "Firestorm", ["Frost+Stone"] = "Glacier" }

local remote = Instance.new("RemoteFunction")
remote.Name = "Craft"
remote.Parent = ReplicatedStorage

local owned: { [Player]: { [string]: boolean } } = {}
local book: { [Player]: { [string]: Ability } } = {}
local craftedAt: { [Player]: number } = {}

local function build(first: string, second: string): (string, Ability)
	if second < first then
		first, second = second, first
	end
	local a, b = ELEMENTS[first], ELEMENTS[second]
	local recipe = `{first}+{second}`
	local damage = (a.damage + b.damage) / 2
	local radius = math.max(a.radius, b.radius)
	local speed = (a.speed + b.speed) / 2
	local effects = if a.effect == b.effect then { a.effect } else { a.effect, b.effect }
	local power = damage * (1 + radius / 20) + #effects * 6
	return recipe, {
		name = NAMED[recipe] or `{first} {second}`,
		damage = math.floor(damage),
		radius = radius,
		speed = math.floor(speed),
		effects = effects,
		cooldown = math.clamp(math.floor(power / 4), 4, 20),
	}
end

remote.OnServerInvoke = function(player: Player, first: unknown, second: unknown): (boolean, any)
	if typeof(first) ~= "string" or typeof(second) ~= "string" or first == second then
		return false, "Pick two different elements"
	end
	local mine, discovered = owned[player], book[player]
	if not mine or not discovered or not mine[first] or not mine[second] then
		return false, "Element not unlocked"
	end
	if os.clock() - (craftedAt[player] or 0) < 0.5 then
		return false, "Too fast"
	end
	craftedAt[player] = os.clock()
	local recipe, ability = build(first, second)
	if discovered[recipe] then
		return true, ability
	end
	local price = ELEMENTS[first].cost + ELEMENTS[second].cost
	local essence = tonumber(player:GetAttribute("Essence")) or 0
	if essence < price then
		return false, "Not enough essence"
	end
	player:SetAttribute("Essence", essence - price)
	discovered[recipe] = ability
	return true, ability
end

local function join(player: Player)
	owned[player] = { Heat = true, Wind = true }
	book[player] = {}
	player:SetAttribute("Essence", 10)
end
Players.PlayerAdded:Connect(join)
for _, player in Players:GetPlayers() do
	join(player)
end
Players.PlayerRemoving:Connect(function(player)
	owned[player], book[player], craftedAt[player] = nil, nil, nil
end)
```

Save recipe keys, not finished numbers, so a balance change reaches everyone. The function never yields between checking and spending essence, so two quick calls cannot both pay once. Your casting script reads the book and runs one projectile routine for all abilities (`roblox-projectiles`).

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Launch elements | 6, giving 15 pairs |
| First discovery | Within the first minute, free or cheap |
| New element | After 15 to 30 minutes of play |
| Loadout | 3 abilities |
| Cooldowns | 4 to 20 s from a power score |
| Server size | 12 to 20 |

## Map and interface

- A combine station with two large slots and a preview.
- The book shows unknown results as silhouettes with a hint.
- Testing dummies sit beside the station.
- Announce a first discovery to the player with a short reveal. Keep server-wide notices for rare ones.

## Money

Passes in the games checked sell extra ability sets or named special abilities, double experience or currency, early access, kill sounds, emote slots, storage and board themes in puzzle versions. Selling a stronger recipe decides fights. Sell looks, slots and speed of unlock. Random rolls bought with money need visible odds (`roblox-paid-random-items`).

## Common mistakes

- Combinations that only change color.
- One recipe that beats all others.
- Rules so hidden that players look them up and stop exploring.
- Trusting the client's ability stats at cast time.
- Adding elements faster than you can test the new pairs.

## Test before launch

- Craft with locked or invented names and the same element twice.
- Spam the craft call.
- Print every pair's numbers in one table and read it.
- Fight each pair against a few fixed builds.

## Related skills

`roblox-abilities`, `roblox-crafting`, `roblox-projectiles`, `roblox-inventory`, `roblox-loot-tables`, `roblox-vfx`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
