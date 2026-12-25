---
name: roblox-scavenger-hunt
description: Build find-them-all games with hidden collectibles, server-checked pickup, a saved index, hints, difficulty tiers and new areas. Use for collect-the-items, secret hunting, seasonal egg style hunts and hidden object games.
license: MIT
metadata:
  category: games-puzzle-story
---

# Scavenger hunts

The map is the puzzle and the index is the promise. A player sees 3 of 80 found and wants the fourth. Each find should feel like noticing something, not like walking over every square.

Invent your own collectibles. Hunts built on famous characters or memes use things other people own; see the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Hiding spot design, data and controls are in `references/design.md`.

## Core loop

1. Look around and spot something odd.
2. Work out how to reach it.
3. Touch or tap it.
4. A card shows its name and rarity and the count rises.
5. Check the index for silhouettes and hints.
6. Open a new area after enough finds.

The first find should happen in under 15 seconds, and early finds every 20 to 40 seconds.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Open map collect | Exploring and secrets | Spot variety and the index |
| One object per level | Quick wins | A new trick each level |
| Hidden object scene | Careful looking | Art density and fair targets |
| Morph collect | Wearing what you find | Characters worth wearing |
| Seasonal hunt | A limited visit | Clear dates and a fair total |

## Build order

1. One small area with ten items of rising difficulty.
2. Server pickup check and saved set (`roblox-player-data`).
3. Index screen with silhouettes and hints.
4. Badges at milestones (`roblox-badges`).
5. A second area with its own trick.
6. Events and a map of what is left.

## The key system

Each collectible is a part in one folder with a unique `Id` attribute. The server notices who is near, records it once and tells only that player. The part stays for everyone else, and the client fades it for its owner.

```luau
-- ServerScriptService/Hunt.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Item = { id: string, part: BasePart, area: string }

local PICKUP, HINT_WAIT = 7, 60

local remote = Instance.new("RemoteEvent")
remote.Name = "Hunt"
remote.Parent = ReplicatedStorage

local items: { Item } = {}
local seenIds: { [string]: boolean } = {}
for _, child in workspace:WaitForChild("Collectibles"):GetChildren() do
	local id, area = child:GetAttribute("Id"), child:GetAttribute("Area")
	if child:IsA("BasePart") and typeof(id) == "string" and typeof(area) == "string" then
		assert(not seenIds[id], `two collectibles share the id {id}`)
		seenIds[id] = true
		table.insert(items, { id = id, part = child, area = area })
	end
end

local found: { [Player]: { [string]: boolean } } = {}
local nextHint: { [Player]: number } = {}

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function count(set: { [string]: boolean }): number
	local total = 0
	for _, item in items do
		if set[item.id] then
			total += 1
		end
	end
	return total
end

local function collect(player: Player, item: Item)
	local set = found[player]
	if not set or set[item.id] then
		return
	end
	set[item.id] = true
	remote:FireClient(player, "Found", item.id, count(set), #items)
end

local function load(player: Player)
	local set: { [string]: boolean } = {} -- fill from the saved profile before assigning
	found[player] = set
	remote:FireClient(player, "Index", set, #items)
end

task.spawn(function()
	while true do
		task.wait(0.2)
		for player, set in found do
			local root = rootOf(player)
			if not root then
				continue
			end
			for _, item in items do
				if not set[item.id] and (item.part.Position - root.Position).Magnitude <= PICKUP then
					collect(player, item)
				end
			end
		end
	end
end)

remote.OnServerEvent:Connect(function(player: Player, action: unknown)
	local set, root = found[player], rootOf(player)
	if not set or not root then
		return
	end
	if action == "Index" then
		remote:FireClient(player, "Index", set, #items)
	elseif action == "Hint" and os.clock() >= (nextHint[player] or 0) then
		local best: Item? = nil
		local bestDistance = math.huge
		for _, item in items do
			local distance = (item.part.Position - root.Position).Magnitude
			if not set[item.id] and distance < bestDistance then
				best, bestDistance = item, distance
			end
		end
		if best then
			nextHint[player] = os.clock() + HINT_WAIT
			remote:FireClient(player, "Hint", best.area, math.floor(bestDistance / 25 + 0.5) * 25)
		end
	end
end)

Players.PlayerAdded:Connect(load)
for _, player in Players:GetPlayers() do
	task.spawn(load, player)
end

Players.PlayerRemoving:Connect(function(player)
	found[player], nextHint[player] = nil, nil -- save first
end)
```

Checking distance on the server means a client cannot claim an item. A player who teleports by cheating can still reach it, so guard badges and boards with movement checks (`roblox-anti-cheat`). The hint gives an area and a rough distance, not the spot.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Items at launch | 40 to 80 |
| Easy, medium, hard, secret | 40, 35, 20, 5 percent |
| Pickup radius | 6 to 8 studs |
| Items in the first view from spawn | 2 or 3 |
| Finds to open area two | About 60 percent of area one |
| Free hint | Once a minute |

## Map and interface

- Dense small places beat large empty ones.
- Show count found for the whole game and for the current area.
- The index shows silhouettes, names after finding, and one riddle line.
- Give landmarks names so players can tell each other where to look.

## Money

Passes seen on hunts are speed and gravity items, grapples, flying, radars, teleports, troll gear and extra equip slots. `references/games.md` lists real prices. Movement toys are fun, but check that they do not make hidden spots pointless. A paid radar is help; a required one is a toll.

## Common mistakes

- Items that are only invisible, with nothing to reason about.
- Duplicate ids, so one find counts for two.
- Lost progress after an update renames ids.
- Secrets that need a jump only experts can make, gating new areas.
- Items that keep showing after collection.

## Test before launch

- Collect, rejoin and collect again.
- Join with a full index. Nothing should pop.
- Run a script that lists all ids and compares them with the index.
- Watch a new player for five minutes without helping.

## Related skills

`roblox-level-design`, `roblox-player-data`, `roblox-badges`, `roblox-attributes-tags`, `roblox-streaming`, `roblox-daily-rewards`

## Official docs

- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Badges](https://create.roblox.com/docs/production/publishing/badges)
