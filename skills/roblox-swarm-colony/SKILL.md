---
name: roblox-swarm-colony
description: Build a swarm, colony or army game where one player commands many units that gather, fight and multiply. Use for bee hives, ant nests, army tycoons, troop rolling or follower armies.
license: MIT
metadata:
  category: games-simulator
---

# Swarms, colonies and armies

The joy is scale: one small start becomes a crowd that moves when you say so. The engineering problem is the same thing, because hundreds of characters per player will stop any server.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. Send units out to gather or fight.
2. They return with resources, visibly carrying them.
3. Spend at home: hatch, recruit or build.
4. The swarm grows or specialises.
5. A harder field or enemy opens.

Orders should be simple and the results busy. A player gives one command every few seconds and watches many things happen.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Hive collector | A named roster with personalities | Unit variety, fields, quests |
| Ant colony | A nest that digs deeper | Tunnels, castes, food chain |
| Army tycoon | A base that pours out troops | Production, parade views, raids |
| Roll an army | The next rare recruit | Odds, reveals, unit display |
| Commander battles | Formations against players | Orders, readability, team balance |

## Build order

1. Ten followers that trail the player smoothly on the client.
2. One resource patch and a gather order handled by the server as numbers.
3. A home that turns resources into more units.
4. Three unit types with different jobs.
5. Saving as counts and levels (`roblox-player-data`).
6. Enemies or rival colonies, only after gathering feels good.

## The key system

Units are not characters. The server stores how many of each a player owns and what each squad is doing. Each client draws small models that act out that data. One loop on the server settles every squad.

```luau
-- ServerScriptService/Swarm.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Squad = { node: BasePart, size: number, arrives: number, carried: number }
type Colony = { units: number, food: number, squads: { Squad } }

local SPEED, CARRY, RATE, MAX_SQUADS, RANGE = 16, 5, 1, 3, 250

local order = Instance.new("RemoteEvent")
order.Name = "Order"
order.Parent = ReplicatedStorage

local colonies: { [Player]: Colony } = {}

local function idle(colony: Colony): number
	local busy = 0
	for _, squad in colony.squads do
		busy += squad.size
	end
	return colony.units - busy
end

local function publish(player: Player, colony: Colony)
	player:SetAttribute("Food", math.floor(colony.food))
	player:SetAttribute("IdleUnits", idle(colony))
end

local function added(player: Player)
	colonies[player] = { units = 10, food = 0, squads = {} }
	publish(player, colonies[player])
end
Players.PlayerAdded:Connect(added)
for _, player in Players:GetPlayers() do
	added(player)
end
Players.PlayerRemoving:Connect(function(player)
	colonies[player] = nil
end)

order.OnServerEvent:Connect(function(player: Player, node: unknown, count: unknown)
	local colony = colonies[player]
	if not colony or typeof(node) ~= "Instance" or typeof(count) ~= "number" or count ~= count then
		return
	end
	local folder = workspace:FindFirstChild("Nodes")
	if not folder or not node:IsA("BasePart") or node.Parent ~= folder then
		return
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return
	end
	local distance = (node.Position - root.Position).Magnitude
	local size = math.floor(math.min(count, idle(colony)))
	if distance > RANGE or size < 1 or #colony.squads >= MAX_SQUADS then
		return
	end
	local travel = distance / SPEED
	table.insert(colony.squads, { node = node, size = size, arrives = os.clock() + travel, carried = 0 })
	publish(player, colony)
	order:FireClient(player, "Send", node, size, travel)
end)

task.spawn(function()
	while true do
		local dt = task.wait(0.5)
		local now = os.clock()
		for player, colony in colonies do
			for index = #colony.squads, 1, -1 do
				local squad = colony.squads[index]
				if now < squad.arrives then
					continue
				end
				local left = tonumber(squad.node:GetAttribute("Amount")) or 0
				local room = squad.size * CARRY - squad.carried
				local take = math.max(0, math.min(left, room, squad.size * RATE * dt))
				squad.node:SetAttribute("Amount", left - take)
				squad.carried += take
				if squad.carried >= squad.size * CARRY or left - take <= 0 then
					colony.food += squad.carried
					table.remove(colony.squads, index)
					order:FireClient(player, "Return", squad.node, squad.size)
					publish(player, colony)
				end
			end
		end
	end
end)
```

This sample pays on finishing to stay short. In a full game add a return timer before crediting food. Because every squad reads and writes the node's `Amount` in one thread without yielding, two players can never take the same crumb.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Starting units | 5 to 10 |
| First new unit | Within 30 seconds |
| Gather trip | 8 to 20 seconds |
| Drawn units | 30 per player nearby, 150 on one screen |
| Unit cost growth | 1.12 to 1.18 times per unit owned |
| Squads at once | 1 at the start, up to 3 or 4 |
| Battle length | 20 to 60 seconds |

When a player owns more than you draw, show the count over the swarm and let bigger or rarer units stand in for many.

## Map and interface

- Keep home in sight of the first field.
- Tap a field or enemy to send units. Show the path briefly.
- Always show idle units. Idle workers are the most common lost income.
- Color and shape mark sides. Never rely on color alone in battles.
- Give one button that recalls everything.

## Money

Passes seen here add auto roll, faster rolling, cash and luck multipliers, unit speed, floor colors and special insects. `references/games.md` shows prices. Rolled units are random items when paid currency is involved, so read `roblox-paid-random-items`. Offer cosmetics for the whole swarm: hats, trails, banners and nest themes are seen by everyone.

## Common mistakes

- One `Humanoid` per unit.
- Replicating unit positions every frame.
- Raids that destroy what an absent or new player built.
- Hundreds of units that all look alike, so upgrades are invisible.
- War themes drawn from real conflicts or real armed forces. Invent your own factions.

## Test before launch

- Order more units than owned, negative counts, NaN, and a part that is not a node.
- Send three squads to one node with little food left and check the totals.
- Leave with squads out, rejoin, and confirm no units were lost.
- Run a full server with every player at 500 units on a low phone.
- Watch whether players understand why the swarm stopped.

## Related skills

`roblox-tycoon`, `roblox-pets`, `roblox-loot-tables`, `roblox-luau-performance`, `roblox-network-optimization`, `roblox-unit-tower-defense`, `roblox-content-policy`

## Official docs

- [Performance optimization](https://create.roblox.com/docs/performance-optimization)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
