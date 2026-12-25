---
name: roblox-rts-base-building
description: Build a strategy game with a base, an economy, squads that follow orders and fair battles. Use for army builders, military or medieval bases, map conquest and real-time commander games.
license: MIT
metadata:
  category: games-strategy
---

# Strategy bases and armies

A strategy game is about choosing. The player has less money, space and time than they would like, and the fun is deciding what to build now and where to send it.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. Gather: buildings pay out, or workers bring resources home.
2. Spend: another building, an upgrade or a squad.
3. Order: move troops to a point, attack, defend or hold.
4. Fight: units act on their own once they are near an enemy.
5. Take: a captured point or a wrecked building pays for the next step.

A decision should come up every 5 to 20 seconds. If the player only waits for money, the game is an idle tycoon with soldiers on top.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Army tycoon | Watching the base and ranks grow | Buttons, income, the march |
| Real-time commander | Outsmarting a rival | Selection, orders, unit counters |
| Map conquest | Painting the map and making alliances | Readable borders, diplomacy |
| Roll an army | Pulling a rare troop | Odds, merging, the battle view |
| Town and war | Building a city that can defend itself | Resource chains, build tools |

Choose one. A commander game needs matches that reset. A tycoon needs a base that lasts.

## Build order

1. Gray boxes: one barracks, one unit type, one move order. Does ordering a squad feel crisp?
2. Combat between two squads, run by the server.
3. A second and third unit that counter each other.
4. Income buildings and placement (`roblox-placement-system`).
5. Capture points, a win condition and a match reset (`roblox-round-system`).
6. Saved unlocks between matches (`roblox-player-data`).
7. Bots, so one player in an empty server still has a fight.

## The key system

Units are rows of numbers on the server, not Humanoids. The client sends an order with unit ids and a point. The server checks that the units belong to that player, moves them on a fixed tick and resolves the combat. Clients only draw.

```luau
-- ServerScriptService/Army.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

type Unit = { owner: Player, pos: Vector3, goal: Vector3, hp: number, cooldown: number }

local SPEED, RANGE, DAMAGE, RELOAD = 10, 8, 8, 1
local MAX_UNITS, MAX_ORDER, MAP_HALF, TICK = 40, 40, 512, 0.1

local orders = Instance.new("RemoteEvent")
orders.Name = "ArmyOrder"
orders.Parent = ReplicatedStorage
local snapshot = Instance.new("UnreliableRemoteEvent")
snapshot.Name = "ArmyState"
snapshot.Parent = ReplicatedStorage

local units: { [number]: Unit } = {}
local lastOrder: { [Player]: number } = {}
local nextId = 0

local function spawnUnit(owner: Player, at: Vector3): number?
	local count = 0
	for _, unit in units do
		if unit.owner == owner then
			count += 1
		end
	end
	if count >= MAX_UNITS then
		return nil -- check this before taking money
	end
	nextId += 1
	units[nextId] = { owner = owner, pos = at, goal = at, hp = 100, cooldown = 0 }
	return nextId
end

orders.OnServerEvent:Connect(function(player: Player, ids: unknown, target: unknown)
	if typeof(ids) ~= "table" or typeof(target) ~= "Vector3" or target ~= target then
		return
	end
	if math.abs(target.X) > MAP_HALF or math.abs(target.Z) > MAP_HALF then
		return
	end
	local now = os.clock()
	if now - (lastOrder[player] or 0) < 0.15 then
		return
	end
	lastOrder[player] = now
	local list = ids :: { unknown }
	for i = 1, math.min(#list, MAX_ORDER) do
		local id = list[i]
		local unit = if typeof(id) == "number" then units[id] else nil
		if unit and unit.owner == player then
			-- a spiral keeps the squad from stacking on one spot
			local angle, radius = i * 2.4, 2.5 * math.sqrt(i - 1)
			local offset = Vector3.new(math.cos(angle) * radius, 0, math.sin(angle) * radius)
			unit.goal = Vector3.new(target.X, unit.pos.Y, target.Z) + offset
		end
	end
end)

local function nearestEnemy(unit: Unit): Unit?
	local best: Unit?, bestDistance = nil, RANGE
	for _, other in units do
		local distance = (other.pos - unit.pos).Magnitude
		if other.owner ~= unit.owner and other.hp > 0 and distance <= bestDistance then
			best, bestDistance = other, distance
		end
	end
	return best
end

local function step()
	local packet: { { number } } = {}
	for id, unit in units do
		unit.cooldown = math.max(unit.cooldown - TICK, 0)
		local enemy = nearestEnemy(unit)
		if enemy then
			if unit.cooldown == 0 then
				unit.cooldown = RELOAD
				enemy.hp -= DAMAGE
			end
		else
			local gap = unit.goal - unit.pos
			if gap.Magnitude > 0.1 then
				unit.pos += gap.Unit * math.min(SPEED * TICK, gap.Magnitude)
			end
		end
		table.insert(packet, { id, unit.owner.UserId, unit.pos.X, unit.pos.Z, unit.hp })
	end
	for id, unit in units do
		if unit.hp <= 0 then
			units[id] = nil
		end
	end
	for first = 1, #packet, 20 do -- unreliable events drop large payloads
		snapshot:FireAllClients(table.move(packet, first, math.min(first + 19, #packet), 1, {}))
	end
end

local elapsed = 0
RunService.Heartbeat:Connect(function(dt)
	elapsed = math.min(elapsed + dt, 0.5)
	while elapsed >= TICK do
		elapsed -= TICK
		step()
	end
end)

Players.PlayerRemoving:Connect(function(player)
	lastOrder[player] = nil
	for id, unit in units do
		if unit.owner == player then
			units[id] = nil
		end
	end
end)

local spawner = Instance.new("BindableFunction")
spawner.Name = "SpawnUnit" -- your barracks script calls this after payment
spawner.OnInvoke = spawnUnit
spawner.Parent = game:GetService("ServerStorage")
```

The nearest-enemy search compares every pair, which is fine for a few hundred units. Beyond that, sort units into grid cells and search only the neighbors. Units walk in straight lines, so keep early maps open or route squads along waypoints (`roblox-npc-pathfinding`). Move each drawn model smoothly toward its newest snapshot, and remove models that get no update for a second.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First unit | Within 30 s of joining |
| Unit cap | 40 per player, raised by houses or research |
| Income tick | Every 1 to 3 s, shown above the collector |
| Unit counters | A counter deals about 1.5 times damage |
| Base safety for new players | 5 to 10 minutes with no raids |
| Match length, commander mode | 12 to 20 minutes |
| Loot from a raid | 10 to 20% of stored money, never buildings |

## Map and interface

- Give each base a clear front, so attackers and defenders meet in a place you designed.
- Put two or three capture points between bases. They make players leave home.
- Color every unit, building and border by owner, and add a symbol for color-blind players.
- Show money, income, army count and cap at all times.
- Offer big buttons for "all", "infantry" and "tanks". Drag boxes are slow on a phone.

## Money

The passes seen in `references/games.md` include faster speed, double cash, extra unit or nation choices, custom colors and, in roll games, auto roll and luck. Sell comfort and looks. A pass that sells a stronger unit into player battles makes free players leave, so keep bought units inside a cost or cap budget that everyone has. Rolls bought with Robux, directly or through currency, must follow `roblox-paid-random-items`.

## Common mistakes

- One Humanoid per soldier, so the server crawls at 100 units.
- One best unit, which turns every army into the same army.
- Letting the client report damage, position or money.
- Offline raids that remove hours of building.
- A veteran attacking someone who joined a minute ago.
- Real wars or modern atrocities as themes. Invent your own factions.

## Test before launch

- Order another player's units, send huge lists and points off the map. Nothing should happen.
- Fill the server with the maximum units and read the server frame time.
- Leave in the middle of a battle. Your units and base must be cleared.
- Play a whole match on a phone with one thumb.
- Watch two new players: can each say why they lost?

## Related skills

`roblox-placement-system`, `roblox-tycoon`, `roblox-enemy-ai`, `roblox-network-optimization`, `roblox-secure-remotes`, `roblox-teleport-matchmaking`, `roblox-unit-tower-defense`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
