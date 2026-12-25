---
name: roblox-sea-island-survival
description: Build island, raft and one block survival with resource gathering, grid expansion, needs, night threats and escape goals. Use for stranded island, raft at sea, sky block and one block games.
license: MIT
metadata:
  category: games-survival
---

# Island, raft and one block survival

The player starts with almost nothing surrounded by nothing. Every plank is visible progress, and the edge of the world is one step away.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Data, events and controls are in `references/design.md`.

## Core loop

1. Gather: catch debris, chop, fish or break the block.
2. Expand: add a tile and make room.
3. Build: water, food, storage, a bench.
4. Defend or endure the night and the weather.
5. Reach something new: an island, a layer, a wreck.
6. Aim for rescue, a far shore or the biggest base.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Raft at sea | A home that floats and grows | Debris, building, water threats |
| Stranded island | Exploring and escaping | Map secrets, camp, the boat |
| One block | Surprise from a single spot | Phase pacing, drops |
| Sky islands | Calm building and farming | Grid tools, saves |
| Raft raiding | Defending from players | Fair raids, protection |

Invent your own blocks, creatures and story. A voxel look is common; copying another game's textures or monsters is not yours to do.

## Build order

1. One tile, one resource that returns, and placing a second tile.
2. Three materials and a crafting bench.
3. Thirst or hunger, one of them, with a gentle rate.
4. A threat that can damage a tile or a player.
5. A destination that needs a crafted thing.
6. Saved base for building versions (`roblox-player-data`).

## The key system

The server owns a grid of tiles and each player's materials. A tile may only be placed next to an existing one, and the source block gives its drop on a server cooldown.

```luau
-- ServerScriptService/Raft.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local TILE, LIMIT, REACH, HARVEST_TIME = 6, 200, 20, 1
local DROPS = { { item = "Wood", weight = 70 }, { item = "Scrap", weight = 25 }, { item = "Seed", weight = 5 } }

local base = workspace:WaitForChild("Raft") :: Model
local origin = base:GetPivot().Position
local source = base:WaitForChild("Source") :: BasePart

local action = Instance.new("RemoteFunction")
action.Name = "Raft"
action.Parent = ReplicatedStorage

local tiles: { [string]: Part } = {}
local count = 1
local bags: { [Player]: { [string]: number } } = {}
local ready: { [Player]: number } = {}
local rng = Random.new()

local function key(x: number, z: number): string
	return `{x}:{z}`
end

local function make(x: number, z: number)
	local part = Instance.new("Part")
	part.Anchored = true
	part.Size = Vector3.new(TILE, 1, TILE)
	part.Position = origin + Vector3.new(x * TILE, 0, z * TILE)
	part.Material = Enum.Material.WoodPlanks
	part.Parent = base
	tiles[key(x, z)] = part
end

make(0, 0)

local function close(player: Player, position: Vector3): boolean
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return root ~= nil and root:IsA("BasePart") and (root.Position - position).Magnitude <= REACH
end

local function harvest(player: Player): string?
	local now = os.clock()
	if now < (ready[player] or 0) or not close(player, source.Position) then
		return nil
	end
	ready[player] = now + HARVEST_TIME
	local roll = rng:NextNumber() * 100
	for _, drop in DROPS do
		roll -= drop.weight
		if roll <= 0 then
			local bag = bags[player] or {}
			bags[player] = bag
			bag[drop.item] = (bag[drop.item] or 0) + 1
			return drop.item
		end
	end
	return nil
end

local function place(player: Player, x: number, z: number): boolean
	if x ~= math.floor(x) or z ~= math.floor(z) or math.abs(x) > 30 or math.abs(z) > 30 then
		return false
	end
	local bag = bags[player]
	if not bag or (bag.Wood or 0) < 4 or count >= LIMIT or tiles[key(x, z)] then
		return false
	end
	local joined = tiles[key(x + 1, z)] or tiles[key(x - 1, z)] or tiles[key(x, z + 1)] or tiles[key(x, z - 1)]
	if not joined or not close(player, origin + Vector3.new(x * TILE, 0, z * TILE)) then
		return false
	end
	bag.Wood -= 4
	count += 1
	make(x, z)
	return true
end

action.OnServerInvoke = function(player: Player, verb: unknown, x: unknown, z: unknown): any
	if verb == "Harvest" then
		return harvest(player)
	elseif verb == "Place" and typeof(x) == "number" and typeof(z) == "number" then
		return place(player, x, z)
	end
	return nil
end

Players.PlayerRemoving:Connect(function(player)
	bags[player], ready[player] = nil, nil
end)
```

This is one shared raft. For private islands, keep a table of tiles per owner and check permission before every edit. If creatures destroy tiles, decide what happens to pieces that no longer connect; the simplest rule is that only edge tiles can be attacked and the center never can.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First new tile | Within 60 s |
| Tile cost | 2 to 6 wood |
| Need meter | Lasts 6 to 10 minutes from full |
| First night | After 4 to 6 minutes |
| New phase or island | Every 5 to 10 minutes |
| Server | 1 to 8 per base |

## Map and interface

- Keep the sea readable: debris bobbing in a clear current.
- Show a ghost tile in green or red before placing.
- Put day, needs and materials in one corner.
- Let distant islands show on the horizon as goals.
- After falling in, give a ladder or a short swim back.

## Money

Passes seen in `references/games.md` include bigger bags, starter packs, night vision, more drops, grappling tools, weapons, extra income in tycoon versions and premium profiles. Sell comfort and looks. A drop multiplier changes pacing, so tune the free rate first. Spins for powers paid with Robux or bought currency follow `roblox-paid-random-items`.

## Common mistakes

- Needs that drain so fast that building stops.
- Falling off with no way back.
- Friends able to delete each other's base.
- Thousands of unmerged blocks and drops.
- A one block sequence that is pure luck for key items.

## Test before launch

- Place far away, disconnected, on a taken cell and twice in one frame.
- Harvest in a tight loop.
- Fill the tile limit and measure memory.
- Join late and check you can still contribute.
- Build on a phone.

## Related skills

`roblox-placement-system`, `roblox-inventory`, `roblox-crafting`, `roblox-loot-tables`, `roblox-night-survival`, `roblox-train-frontier-survival`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Terrain](https://create.roblox.com/docs/parts/terrain)
- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
