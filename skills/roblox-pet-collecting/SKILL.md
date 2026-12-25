---
name: roblox-pet-collecting
description: Build a pet hatching game with eggs, displayed hatch odds, unique pet copies, equip slots, multipliers, fusing and worlds. Use for hatch and collect simulators, egg hunting games or pet raising collections.
license: MIT
metadata:
  category: games-simulator
---

# Pet hatching and collecting

The egg is a wrapped present and the pet is proof of progress that walks beside you. Players stay when each hatch might help, and when they love at least one pet.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Data, fusing and follow code are in `references/design.md`.

## Core loop

1. Earn coins by an action: tapping, breaking, running or carrying.
2. Buy an egg with posted odds.
3. Watch it crack and meet the pet.
4. Equip the best few, which raises your earning.
5. Fuse or upgrade spares.
6. Open a new world with a better egg.

First hatch within one minute, ideally free.

## Pick a version

| Version | How eggs are earned | Must be excellent |
| --- | --- | --- |
| Simulator | Coins from tapping or breaking | Upgrade pacing |
| Fetch the egg | Take it from a guardian | The chase |
| Throw or launch | Land it far away | The throw |
| Raise and care | Over time | Affection, expression |
| Fuse collector | Buying, then combining | Inventory screen |

## Build order

1. Three pets that follow you nicely.
2. One egg with server rolls and an odds panel.
3. Inventory, equip and multiplier (`roblox-inventory`).
4. Saving (`roblox-player-data`).
5. Fusing and an index.
6. A second world.

## The key system

The server checks the player is at the egg, takes the coins, rolls and creates a pet with its own id. Equipping is checked against what the player owns. Egg stands are parts in `workspace.Eggs` named after the egg.

```luau
-- ServerScriptService/Pets.server.luau
local Players = game:GetService("Players")
local HttpService = game:GetService("HttpService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Drop = { pet: string, weight: number, multiplier: number }
type Pet = { kind: string, multiplier: number }
type Save = { coins: number, pets: { [string]: Pet }, equipped: { [string]: boolean }, count: number }

local EGGS: { [string]: { price: number, drops: { Drop } } } = {
	Meadow = { price = 100, drops = {
		{ pet = "Moss Pup", weight = 70, multiplier = 1.2 },
		{ pet = "Reed Frog", weight = 25, multiplier = 1.6 },
		{ pet = "Sun Stag", weight = 5, multiplier = 4 },
	} },
}
local SLOTS, CAPACITY = 3, 200

local remote = Instance.new("RemoteFunction")
remote.Name = "Pets"
remote.Parent = ReplicatedStorage

local saves: { [Player]: Save } = {}
local busy: { [Player]: number } = {}
local rng = Random.new()

local function roll(drops: { Drop }): Drop
	local total = 0
	for _, drop in drops do
		total += drop.weight
	end
	local ticket = rng:NextNumber() * total
	for _, drop in drops do
		ticket -= drop.weight
		if ticket < 0 then
			return drop
		end
	end
	return drops[#drops]
end

local function refresh(player: Player, save: Save)
	local bonus = 1
	for id in save.equipped do
		bonus += save.pets[id].multiplier - 1
	end
	player:SetAttribute("Multiplier", bonus)
	player:SetAttribute("Coins", save.coins)
end

local function nearEgg(player: Player, name: string): boolean
	local folder = workspace:FindFirstChild("Eggs")
	local stand = folder and folder:FindFirstChild(name)
	local character = player.Character
	return stand ~= nil and stand:IsA("BasePart") and character ~= nil
		and (character:GetPivot().Position - stand.Position).Magnitude < 14
end

remote.OnServerInvoke = function(player: Player, action: unknown, value: unknown): { [string]: any }?
	local save = saves[player]
	if not save or typeof(value) ~= "string" then
		return nil
	end
	if action == "Hatch" then
		local egg = EGGS[value]
		local now = os.clock()
		if not egg or now < (busy[player] or 0) or not nearEgg(player, value) then
			return nil
		end
		if save.coins < egg.price or save.count >= CAPACITY then
			return nil
		end
		busy[player] = now + 1
		local drop = roll(egg.drops)
		local id = HttpService:GenerateGUID(false)
		save.coins -= egg.price
		save.pets[id] = { kind = drop.pet, multiplier = drop.multiplier }
		save.count += 1
		refresh(player, save)
		return { id = id, pet = drop.pet, multiplier = drop.multiplier }
	elseif action == "Equip" then
		if not save.pets[value] then
			return nil
		end
		local used = 0
		for _ in save.equipped do
			used += 1
		end
		if save.equipped[value] then
			save.equipped[value] = nil
		elseif used < SLOTS then
			save.equipped[value] = true
		end
		refresh(player, save)
		return { equipped = save.equipped[value] == true }
	end
	return nil
end

Players.PlayerAdded:Connect(function(player)
	-- load saved data here
	saves[player] = { coins = 500, pets = {}, equipped = {}, count = 0 }
	refresh(player, saves[player])
end)

Players.PlayerRemoving:Connect(function(player)
	saves[player], busy[player] = nil, nil
end)
```

Coins, pet and count change together with no yield between, so a save never sees half a hatch. Disclose these weights as percentages before the purchase.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First egg | Free or 10 s of play |
| Pets per egg | 4 to 7 |
| Rarest in an egg | 1 to 5 percent early |
| Equip slots | 3, rising to 6 or more |
| Fuse | 3 to 5 copies make a better one |
| New world | Every 20 to 40 minutes early |

## Map and interface

- Eggs stand beside the area where you earn, with the pets shown above.
- The inventory needs sort, equip best and delete many, with a lock for favorites.
- Skip and multi hatch arrive as upgrades.

## Money

Pet games sell luck, more equipped pets, more storage, more eggs at once, auto hatch, auto farm and VIP, as `references/games.md` shows. Eggs bought with Robux or bought currency, and every luck boost, fall under `roblox-paid-random-items`. Show odds, update them when boosted and check PolicyService restrictions.

## Common mistakes

- Hundreds of pets that are the same cube in new colors.
- Numbers so large that no one can compare.
- Trading before item logs exist.
- Deleting a rare pet with one mistaken tap.

## Test before launch

- Hatch with a full bag, exact coins and two calls at once.
- Equip an id that is not yours.
- Watch 20 players with full pet teams on a phone.

## Related skills

`roblox-pets`, `roblox-inventory`, `roblox-paid-random-items`, `roblox-player-data`, `roblox-trading`, `roblox-creature-design`

## Official docs

- [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items)
- [PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
