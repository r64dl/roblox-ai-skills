---
name: roblox-mining-digging
description: Build a mining, digging or drilling game with a server owned block grid made on demand, tool power, backpack limits, depth layers, ores and selling. Use for dig to find games, mine tycoons, drill games or hole digging.
license: MIT
metadata:
  category: games-simulator
---

# Mining and digging

Every swing removes something and might reveal something. Depth is the story: the deeper the hole, the stranger what comes out of it.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Layers, tools and hazards are in `references/design.md`.

## Core loop

1. Dig down or into a face.
2. Ore fills your backpack.
3. Return to the surface by ladder, rope or teleport.
4. Sell.
5. Buy a stronger tool or a bigger bag.
6. Go deeper, into a new layer.

A new player should find something shiny in the first 20 seconds and sell within two minutes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Block mine | Carving tunnels, ores | Performance, ore looks |
| Hole digging | Mystery at the bottom | Surprises and pacing |
| Crew drill | One machine, many jobs | Roles and dangers |
| Mine tycoon | Machines and hauling | Automation |
| Treasure dig | Finding rare objects | Detector and reveal |

## Build order

1. One block that breaks in three satisfying hits.
2. A grid that only creates blocks once they are exposed.
3. Backpack, sell pad and two tools.
4. Saving (`roblox-player-data`).
5. Layers with new colors and hardness.
6. Mine reset, then hazards or bosses.

## The key system

Creating a million blocks is impossible, so the server creates a block only when a neighbor is broken. It remembers dug cells, so nothing is made twice. The client only asks to hit a block.

```luau
-- ServerScriptService/Mine.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SIZE, WIDTH, REACH, SWING = 4, 24, 14, 0.25
local ORIGIN = Vector3.new(0, 0, 0)

local folder = Instance.new("Folder")
folder.Name = "Mine"
folder.Parent = workspace

local remote = Instance.new("RemoteEvent")
remote.Name = "Dig"
remote.Parent = ReplicatedStorage

local used: { [Vector3]: boolean } = {} -- made once, whether standing or dug
local cellOf: { [BasePart]: Vector3 } = {}
local nextSwing: { [Player]: number } = {}
local rng = Random.new()

local function kindFor(depth: number): (string, number, number)
	-- name, health, value
	if depth >= 3 and rng:NextNumber() < 0.02 then
		return "Crystal", 8, 60
	elseif rng:NextNumber() < 0.08 then
		return "Copper", 3, 8
	elseif depth < 10 then
		return "Dirt", 2, 1
	end
	return "Stone", 5, 3
end

local function make(cell: Vector3)
	if used[cell] or cell.Y < 0 or cell.X < 0 or cell.X >= WIDTH or cell.Z < 0 or cell.Z >= WIDTH then
		return
	end
	used[cell] = true
	local name, health, value = kindFor(cell.Y)
	local block = Instance.new("Part")
	block.Name = name
	block.Size = Vector3.one * SIZE
	block.Position = ORIGIN + Vector3.new(cell.X, -cell.Y, cell.Z) * SIZE
	block.Anchored = true
	block:SetAttribute("Health", health)
	block:SetAttribute("Value", value)
	cellOf[block] = cell
	block.Parent = folder
end

local NEIGHBORS = { Vector3.xAxis, -Vector3.xAxis, Vector3.yAxis, -Vector3.yAxis, Vector3.zAxis, -Vector3.zAxis }

remote.OnServerEvent:Connect(function(player: Player, block: unknown)
	if typeof(block) ~= "Instance" or not block:IsA("BasePart") then
		return
	end
	local cell = cellOf[block]
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local now = os.clock()
	if not cell or not character or not humanoid or humanoid.Health <= 0 then
		return
	end
	if now < (nextSwing[player] or 0) or (character:GetPivot().Position - block.Position).Magnitude > REACH then
		return
	end
	local bag = tonumber(player:GetAttribute("Bag")) or 0
	local capacity = tonumber(player:GetAttribute("Capacity")) or 25
	if bag >= capacity then
		return
	end
	nextSwing[player] = now + SWING
	local power = math.max(tonumber(player:GetAttribute("Power")) or 1, 1)
	local health = (tonumber(block:GetAttribute("Health")) or 0) - power
	if health > 0 then
		block:SetAttribute("Health", health)
		return
	end
	local value = tonumber(block:GetAttribute("Value")) or 0
	cellOf[block] = nil
	block:Destroy()
	player:SetAttribute("Bag", bag + 1)
	player:SetAttribute("BagValue", (tonumber(player:GetAttribute("BagValue")) or 0) + value)
	for _, step in NEIGHBORS do
		if cell.Y > 0 or step.Y >= 0 then
			make(cell + step)
		end
	end
end)

for x = 0, WIDTH - 1 do
	for z = 0, WIDTH - 1 do
		make(Vector3.new(x, 0, z))
	end
end

Players.PlayerRemoving:Connect(function(player)
	nextSwing[player] = nil
end)
```

Selling is a server check that the player stands at the seller, then pays `BagValue` and clears both. Add a mine reset that destroys the folder contents, clears `used` and `cellOf`, moves players out and rebuilds the top.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Block size | 4 studs |
| Hits for first dirt | 2 |
| Bag | 25, about 30 s of digging |
| First tool upgrade | After the first or second sale |
| New layer | Every 3 to 6 minutes early |
| Mine reset | Every 10 to 15 minutes, with warnings |

## Map and interface

- Show depth, bag fill and value at all times.
- A clear way up from anywhere, such as a surface button.
- Ores must stand out by shape as well as color in the dark.

## Money

Mining games sell bigger backpacks, double cash or power, auto sell, drills, vision tools and luck. `references/games.md` lists prices. Luck that changes what a dig yields, bought with Robux, is covered by `roblox-paid-random-items`.

## Common mistakes

- Thousands of unanchored or shadowed blocks.
- Players trapped with no way out.
- Every layer looking brown.
- The client naming what it mined.

## Test before launch

- Hit a distant block, spam the remote and dig with a full bag.
- Let 20 players dig for an hour and watch memory.
- Reset while someone is at the bottom.

## Related skills

`roblox-terrain`, `roblox-performance`, `roblox-streaming`, `roblox-loot-tables`, `roblox-crafting`, `roblox-tycoon`

## Official docs

- [Terrain](https://create.roblox.com/docs/parts/terrain)
- [Performance optimization](https://create.roblox.com/docs/performance-optimization)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
