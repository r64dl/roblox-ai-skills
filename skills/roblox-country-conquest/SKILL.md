---
name: roblox-country-conquest
description: Build a map conquest or nation strategy game with provinces, troop growth, attacks, income, buildings, alliances and clear readable maps. Use for territory wars, grand strategy, map painting or nation roleplay.
license: MIT
metadata:
  category: games-strategy
---

# Map conquest and nation games

The map is the whole story. A player sees their color, the neighbors' colors and the borders between, and every decision is about where to push next.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Economy, diplomacy, map building and moderation are in `references/design.md`.

## Core loop

1. Pick a starting region.
2. Grow troops and money over time.
3. Choose how much to send and where.
4. Take land, which raises income, and defend the new border.
5. Deal with neighbors: trade, truce or attack.
6. Win or fall, then a new round.

A round of 10 to 25 minutes works for public servers. Persistent worlds need much more moderation and design.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Fast expansion | Clicking land and snowballing | Instant response, clear numbers |
| Grand strategy | Research, generals, eras | Depth and a teaching path |
| Front line battles | Encircling and flanking | Unit movement |
| Country builder | Growing a self-sufficient land | Production chains |
| Map roleplay | Characters and alliances | Social tools and rules |

## Build order

1. Twenty provinces, one troop number each, click to attack. Is taking a neighbor satisfying?
2. Growth, income and a win condition.
3. Bots for unclaimed nations.
4. Two buildings with a real choice between them.
5. Diplomacy with fixed actions.
6. More maps, eras, cosmetics and records (`roblox-player-data`).

## The key system

The server holds the map as a graph of provinces with neighbors. Clients send one intent: move a share of troops from one province to an adjacent one.

```luau
-- ServerScriptService/Conquest.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Province = { owner: number, troops: number, cap: number, neighbors: { [string]: boolean } }

local map: { [string]: Province } = {
	North = { owner = 0, troops = 20, cap = 100, neighbors = { Middle = true } },
	Middle = { owner = 0, troops = 20, cap = 150, neighbors = { North = true, South = true } },
	South = { owner = 0, troops = 20, cap = 100, neighbors = { Middle = true } },
}
local DEFENSE, GROWTH = 1.2, 0.04

local remote = Instance.new("RemoteEvent")
remote.Name = "Conquest"
remote.Parent = ReplicatedStorage
local nextOrder: { [Player]: number } = {}

local function publish(id: string)
	local p = map[id]
	remote:FireAllClients("Province", id, p.owner, math.floor(p.troops))
end

local function claim(player: Player, id: string)
	for _, p in map do
		if p.owner == player.UserId then
			return -- already in the game
		end
	end
	local p = map[id]
	if p.owner == 0 then
		p.owner = player.UserId
		publish(id)
	end
end

local function attack(player: Player, fromId: string, toId: string, share: number)
	local from, to = map[fromId], map[toId]
	if not from or not to or from.owner ~= player.UserId or not from.neighbors[toId] then
		return
	end
	local sent = math.floor(from.troops * share)
	if sent < 1 then
		return
	end
	from.troops -= sent
	if to.owner == player.UserId then
		local moved = math.min(sent, math.max(to.cap - to.troops, 0))
		to.troops += moved
		from.troops += sent - moved
	else
		local strength = to.troops * DEFENSE
		if sent > strength then
			to.owner = player.UserId
			to.troops = math.min(sent - strength, to.cap)
		else
			to.troops -= sent / DEFENSE
		end
	end
	publish(fromId)
	publish(toId)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, a: unknown, b: unknown, c: unknown)
	local now = os.clock()
	if now < (nextOrder[player] or 0) or typeof(a) ~= "string" or not map[a] then
		return
	end
	nextOrder[player] = now + 0.15
	if action == "Claim" then
		claim(player, a)
	elseif action == "Attack" and typeof(b) == "string" and map[b] and a ~= b then
		if typeof(c) == "number" and c == c then
			attack(player, a, b, math.clamp(c, 0.1, 1))
		end
	elseif action == "Sync" then
		for id, p in map do
			remote:FireClient(player, "Province", id, p.owner, math.floor(p.troops))
		end
	end
end)

task.spawn(function()
	while true do
		task.wait(1)
		for id, p in map do
			if p.owner ~= 0 and p.troops < p.cap then
				-- Growth is fastest around half full and never stops completely.
				local room = 1 - p.troops / p.cap
				p.troops = math.min(p.troops + 1 + p.troops * GROWTH * room, p.cap)
				publish(id)
			end
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	nextOrder[player] = nil
	for id, p in map do
		if p.owner == player.UserId then
			p.owner = 0
			publish(id)
		end
	end
end)
```

A client calls `Sync` once after its map UI loads. With hundreds of provinces, collect changes and send one batch a few times a second (`roblox-network-optimization`).

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Defender bonus | 1.2 |
| Growth tick | 1 s |
| Provinces per human | 8 to 15 |
| Opening safety | 60 s where players cannot attack players |
| Attack share choices | 25, 50, 100 percent |
| Round end | Holding 60 percent of land, or time |

## Map and interface

- Large flat shapes, strong borders and a number on each province.
- Patterns or emblems on top of colors.
- Tap source, then tap target. Show the predicted result before confirming.
- A leaderboard by land and an alert when you are attacked.

## Money

These games mostly sell unit and map skins, extra research slots or speed, custom nation names, map editors, private server controls and VIP. `references/games.md` lists real prices. Paid speed and extra slots decide wars, so keep ranked rounds equal. Custom names and flags must be filtered (`roblox-text-filtering`). Prefer invented nations and fictional worlds. Real wars, leaders, hate symbols and current conflicts can break rules and upset players, so read `roblox-content-policy` before using history.

## Common mistakes

- A player wiped out in two minutes with nothing left to do.
- The leader snowballing with no brake.
- Tiny provinces that fingers cannot tap.
- Alliances that exist only in chat.
- Ten systems shown at once on the first screen.

## Test before launch

- Order from land you do not own and to land that is not adjacent.
- Spam orders.
- A large nation leaves mid war.
- Select provinces on a phone.
- A full round with bots only, to see that it ends.

## Related skills

`roblox-round-system`, `roblox-text-filtering`, `roblox-content-policy`, `roblox-ui-design`, `roblox-network-optimization`, `roblox-moderation-bans`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
