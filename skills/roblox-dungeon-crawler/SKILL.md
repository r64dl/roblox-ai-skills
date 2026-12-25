---
name: roblox-dungeon-crawler
description: Build a dungeon crawler or raid game with party lobbies, randomized rooms, clear-to-open doors, boss phases, difficulty tiers and personal loot. Use for dungeon runs, roguelite descents and raid bosses.
license: MIT
metadata:
  category: games-rpg
---

# Dungeon crawlers and raids

A dungeon is a short trip with a clear end. A party goes in together, pushes through rooms that get worse, beats something large and comes out with loot. The next run should feel a little different and a little easier.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Difficulty tiers, loot data and boss design are in `references/design.md`.

## Core loop

1. Gather a party and pick a dungeon and difficulty.
2. Clear a room. The door opens.
3. Choose: a side room for treasure or straight ahead.
4. Beat the boss by learning its patterns.
5. Open the chest and compare the drop with what you wear.
6. Upgrade, then run a harder tier.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Gear runs | Better numbers every run | Drop screen and upgrade path |
| Roguelite descent | A new build each time | Upgrade choices, room variety |
| Raid | A hard boss beaten as a team | Attack patterns and roles |
| Extraction | Leaving with loot before it is lost | Risk choices |
| Dungeon builder | Defending your own halls | Trap and monster placement |

## Build order

1. One hand-built room with three enemies and a door that opens when they fall.
2. Three rooms and a boss. Is one run fun solo?
3. Room shuffling from a seed (`roblox-procedural-generation`).
4. Chest, gear and upgrades (`roblox-loot-tables`, `roblox-inventory`).
5. A lobby with party pads, then a reserved server per run (`roblox-teleport-matchmaking`).
6. Difficulty tiers, a second dungeon, daily modifiers.

## The key system

The server builds the floor from a seed, counts who is alive in each room and opens the way. Clients never report that a room is clear.

```luau
-- ServerScriptService/DungeonRun.server.luau
-- ServerStorage.Rooms holds folders Start, Combat, Treasure and Boss of room models.
-- A room has a PrimaryPart floor, a part named Door, and Attachments named SpawnPoint.
local Players = game:GetService("Players")
local ServerStorage = game:GetService("ServerStorage")

local rooms = ServerStorage:WaitForChild("Rooms")
local enemyTemplate = ServerStorage:WaitForChild("Enemy") :: Model

local SPACING = 90
local rng = Random.new()

local function plan(length: number, random: Random): { string }
	local kinds = { "Start" }
	local sinceTreasure = 0
	for _ = 1, length do
		sinceTreasure += 1
		if sinceTreasure > 2 and random:NextNumber() < 0.35 then
			table.insert(kinds, "Treasure")
			sinceTreasure = 0
		else
			table.insert(kinds, "Combat")
		end
	end
	table.insert(kinds, "Boss")
	return kinds
end

local function build(kind: string, index: number, random: Random): Model
	local choices = (rooms:FindFirstChild(kind) :: Folder):GetChildren()
	local room = choices[random:NextInteger(1, #choices)]:Clone() :: Model
	room:PivotTo(CFrame.new(0, 100, -SPACING * index))
	room.Parent = workspace
	return room
end

local function partyInside(room: Model): boolean
	local floor = room.PrimaryPart
	if not floor then
		return false
	end
	for _, player in Players:GetPlayers() do
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if root and root:IsA("BasePart") then
			local offset = floor.CFrame:PointToObjectSpace(root.Position)
			if math.abs(offset.X) < floor.Size.X / 2 and math.abs(offset.Z) < floor.Size.Z / 2 then
				return true
			end
		end
	end
	return false
end

local function fillRoom(room: Model, size: number)
	local alive = 0
	local health = 1 + 0.6 * (size - 1) -- more players, tougher enemies
	for _, point in room:GetDescendants() do
		if not point:IsA("Attachment") or point.Name ~= "SpawnPoint" then
			continue
		end
		local enemy = enemyTemplate:Clone()
		local humanoid = enemy:FindFirstChildOfClass("Humanoid")
		if not humanoid then
			enemy:Destroy()
			continue
		end
		humanoid.MaxHealth *= health
		humanoid.Health = humanoid.MaxHealth
		enemy:PivotTo(point.WorldCFrame + Vector3.new(0, 3, 0))
		enemy.Parent = room
		alive += 1
		local counted = false
		local function down()
			if not counted then
				counted = true
				alive -= 1
			end
		end
		humanoid.Died:Once(down)
		enemy.Destroying:Once(down) -- fell out of the world, or cleaned up
	end
	while alive > 0 do
		task.wait(0.25)
	end
end

local function run(seed: number, length: number)
	local random = Random.new(seed)
	local built: { Model } = {}
	for index, kind in plan(length, random) do
		table.insert(built, build(kind, index, random))
	end
	for index, room in built do
		while not partyInside(room) do
			if #Players:GetPlayers() == 0 then
				return
			end
			task.wait(0.25)
		end
		fillRoom(room, math.clamp(#Players:GetPlayers(), 1, 4))
		workspace:SetAttribute("RoomsCleared", index)
		local door = room:FindFirstChild("Door")
		if door then
			door:Destroy()
		end
	end
	workspace:SetAttribute("RunComplete", true) -- the loot script watches this
end

if #Players:GetPlayers() == 0 then
	Players.PlayerAdded:Wait()
end
task.wait(5) -- let the rest of the party arrive
run(rng:NextInteger(1, 1_000_000), 6)
```

Rooms touch end to end here, so build each one 90 studs long with doors at both ends. Add your own wipe check so a fallen party returns to the lobby, and set a time limit so an abandoned run closes.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Run length | 6 to 12 minutes |
| Rooms before the boss | 5 to 8 |
| Party size | 1 to 4, with health scaled by 0.6 per extra player |
| Boss attacks | 3, plus one new one at half health |
| Power gain per tier | Gear from tier n makes tier n plus 1 possible, not easy |
| Revives | 1 each, or a teammate stands close for 5 seconds |

## Map and interface

- Light the exit of every cleared room so nobody asks where to go.
- Show party health on the side and boss health on top.
- The chest screen compares the new item with the worn one, with one button to equip.

## Money

Games of this type mostly sell drop and gold boosts, extra storage, experience boosts, a VIP perk set and in several, extra chest items or class rerolls. `references/games.md` lists real prices. Keep raid clears earned by play, and show odds for any paid random reward (`roblox-paid-random-items`).

## Common mistakes

- Enemies that only gain health on higher tiers.
- One player sprinting ahead and locking others out.
- Loot everyone can grab, so the fastest wins.
- A boss whose attacks cannot be seen under party effects.
- Losing a whole run to one disconnect.

## Test before launch

- Kill the last enemy by knocking it off the map. The door must open.
- Have the party leader leave at the boss.
- Generate 1,000 plans and check each one is possible.
- Run with one player and with four and compare time.
- Try to claim the chest twice.

## Related skills

`roblox-procedural-generation`, `roblox-enemy-ai`, `roblox-teleport-matchmaking`, `roblox-loot-tables`, `roblox-inventory`, `roblox-action-rpg`

## Official docs

- [Teleport between places](https://create.roblox.com/docs/projects/teleport)
- [Pathfinding](https://create.roblox.com/docs/characters/pathfinding)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
