---
name: roblox-forge-crafting
description: Build a mine and forge game where players dig ores, choose a recipe mix, hammer in a timing minigame and get weapons or tools with traits. Use for blacksmith RPGs, mining tycoons and forge simulators.
license: MIT
metadata:
  category: games-rpg
---

# Forge and mining progression

Mining gives raw chance, forging turns it into something personal. The player should be able to say "I made this", which means their choice of ore and their timing at the anvil both have to show in the result.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Ore tables, traits and the economy are in `references/design.md`.

## Core loop

1. Mine rocks. Harder rocks need a better pick.
2. Carry ore back and choose what goes in the crucible.
3. Smelt, pour and hammer.
4. See the item: shape, color, stats, trait.
5. Fight with it, mine with it or sell it.
6. Go deeper for ore that changes what you can make.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Forge and fight | Making the weapon you use | Weapons that feel different |
| Mine and sell | A growing bank balance | Upgrade pacing |
| Mining tycoon | Machines and hauling | Automation and layout |
| Shop keeper | Filling customer orders | Order variety |
| Endless depth | Seeing what is below | Layers and surprises |

## Build order

1. Hit a rock, get ore, with good sound and chips (`roblox-vfx`).
2. A sack limit and a seller.
3. Forge one sword shape from two ores, with no minigame.
4. Add the hammer timing and show its effect.
5. Saving, several shapes and traits (`roblox-crafting`, `roblox-inventory`).
6. A second mine layer and something to use the item on.

## The key system

The server takes the ore, runs the clock and scores each hammer strike. The client only says "strike". A better score raises quality inside a range that the ores decide.

```luau
-- ServerScriptService/Forge.server.luau
local HttpService = game:GetService("HttpService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Ore = { power: number, trait: string? }
type Job = { power: number, trait: string?, start: number, scores: { number }, last: number }

local ORES: { [string]: Ore } = {
	Copper = { power = 10 },
	Iron = { power = 18 },
	Emberstone = { power = 30, trait = "Burning" },
	Frostsilver = { power = 34, trait = "Chilling" },
}
local BATCH, STRIKES, BEAT = 6, 5, 1.2 -- one strike is due every BEAT seconds

local remote = Instance.new("RemoteFunction")
remote.Name = "Forge"
remote.Parent = ReplicatedStorage

local ores: { [Player]: { [string]: number } } = {} -- your mining and save code fills this
local jobs: { [Player]: Job } = {}

local function atAnvil(player: Player): boolean
	local anvil = workspace:FindFirstChild("Anvil")
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return anvil ~= nil and anvil:IsA("BasePart") and root ~= nil and root:IsA("BasePart")
		and (root.Position - anvil.Position).Magnitude <= 14
end

local function start(player: Player, mix: unknown): number?
	local owned = ores[player]
	if jobs[player] or not owned or typeof(mix) ~= "table" then
		return nil
	end
	local wanted: { [string]: number } = {}
	local total, power = 0, 0
	local traits: { [string]: number } = {}
	for name, count in mix :: { [unknown]: unknown } do
		if typeof(name) ~= "string" or typeof(count) ~= "number" then
			return nil
		end
		local ore = ORES[name]
		-- count % 1 rejects fractions, NaN and infinity
		if not ore or count % 1 ~= 0 or count < 1 or count > (owned[name] or 0) then
			return nil
		end
		wanted[name] = count
		total += count
		power += ore.power * count
		if ore.trait then
			traits[ore.trait] = (traits[ore.trait] or 0) + count
		end
	end
	if total ~= BATCH then
		return nil
	end
	for name, count in wanted do
		owned[name] -= count
	end
	local trait: string? = nil
	for name, count in traits do
		if count * 2 > BATCH then -- a trait needs a majority of the batch
			trait = name
		end
	end
	local now = workspace:GetServerTimeNow()
	jobs[player] = { power = power / BATCH, trait = trait, start = now + 2, scores = {}, last = 0 }
	return now + 2
end

local function strike(player: Player)
	local job = jobs[player]
	if not job then
		return nil
	end
	local now = workspace:GetServerTimeNow()
	local index = math.floor((now - job.start) / BEAT + 0.5)
	if index < 1 or index > STRIKES or index <= job.last then
		return nil
	end
	job.last = index
	local miss = math.abs(now - (job.start + index * BEAT))
	-- forgive 0.12 s of delay, then fade to zero
	table.insert(job.scores, math.clamp(1 - (miss - 0.12) / 0.35, 0, 1))
	return job.scores[#job.scores]
end

local function finish(player: Player)
	local job = jobs[player]
	if not job or workspace:GetServerTimeNow() < job.start + STRIKES * BEAT then
		return nil
	end
	jobs[player] = nil
	local sum = 0
	for _, score in job.scores do
		sum += score
	end
	local quality = sum / STRIKES -- missed strikes count as zero
	return {
		id = HttpService:GenerateGUID(false),
		damage = math.floor(job.power * (0.8 + 0.4 * quality)),
		quality = math.floor(quality * 100),
		trait = job.trait,
	}
end

remote.OnServerInvoke = function(player: Player, action: unknown, value: unknown): any
	if action ~= "Strike" and not atAnvil(player) then
		return nil
	end
	if action == "Start" then
		return start(player, value)
	elseif action == "Strike" then
		return strike(player)
	elseif action == "Finish" then
		return finish(player) -- add the item to the saved inventory here
	end
	return nil
end

Players.PlayerRemoving:Connect(function(player)
	jobs[player], ores[player] = nil, nil -- save ores before this in your game
end)
```

The arrival time includes network delay, which is why the window is forgiving. A script can strike perfectly, so keep the quality bonus modest.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Rock | 3 to 5 hits with the right pick |
| First forge | Within 3 minutes of joining |
| Forge sequence | 8 to 15 seconds, skippable for common items |
| Quality effect | 0.8 to 1.2 times base |
| New ore tier | Every 20 to 40 minutes early on |

## Map and interface

- Keep the mine entrance, anvil and seller in one view.
- Show the chance of each result before the ore is spent.
- Compare the new item with the equipped one.

## Money

Games of this type mostly sell better or faster forging, luck, extra ore drops, more storage and selling or forging from anywhere. `references/games.md` lists real prices. When a result is random and bought currency or Robux can feed it, follow `roblox-paid-random-items`.

## Common mistakes

- Ore that differs only in sell price.
- A minigame that is fun three times and dull thirty.
- Losing rare ore to an accidental tap.
- Inventory full of near identical swords.

## Test before launch

- Send negative, fractional and huge counts.
- Leave during a forge. Decide whether ore returns, and do it.
- Play the minigame with 250 ms of delay.
- Simulate a day of income against upgrade costs.

## Related skills

`roblox-crafting`, `roblox-inventory`, `roblox-loot-tables`, `roblox-economy-balance`, `roblox-player-data`, `roblox-action-rpg`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores)
