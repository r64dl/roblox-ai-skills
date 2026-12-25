---
name: roblox-monster-taming
description: Build a creature catching game with wild encounters, catch chances, unique stats, a team and storage, habitats and evolution, using your own creatures. Use for monster collectors, lasso taming and creature ranches.
license: MIT
metadata:
  category: games-rpg
---

# Monster catching and taming

The player meets a wild creature, decides it must be theirs and works to get it. Afterwards that one creature has a name, a history and a place on the team. Attachment is the product.

Invent your own creatures and catching tool. Look-alikes of famous creatures, capture balls or names can get a game removed. See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Creature data, habitats and trading are in `references/design.md`.

## Core loop

1. Explore a habitat and spot a creature.
2. Weaken, calm or outsmart it.
3. Try the catch, with a visible chance.
4. Raise it: levels, food, evolution.
5. Use the team in battles or jobs.
6. Fill the index and open the next habitat.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Adventure with battles | A story and a team | Types and battles |
| Lasso or chase taming | The struggle of the catch | Physics feel and animation |
| Egg heist | Sneaking past a guardian | Chase tension |
| Creature ranch | Income and collecting | Pens, offline earnings |
| Companion riding | Traveling on your creature | Movement |

## Build order

1. Three creatures that walk, flee and look different (`roblox-creature-design`).
2. One catch action with a server roll.
3. Team, storage and index, saved (`roblox-player-data`).
4. A reason to catch a second of the same kind: traits and sizes.
5. A use for the team: battles (`roblox-turn-based-rpg`) or jobs.
6. Habitats, evolution, then trading (`roblox-trading`).

## The key system

The server owns every wild creature, rolls its hidden potential when it spawns and decides each catch. The player sends only which creature they are throwing at.

```luau
-- ServerScriptService/Taming.server.luau
-- workspace.Wild holds models with a PrimaryPart and a Species attribute.
local HttpService = game:GetService("HttpService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Species = { rate: number, baseHealth: number }
type Caught = { id: string, species: string, level: number, potential: number, caughtAt: number }

local SPECIES: { [string]: Species } = {
	Mosshop = { rate = 0.6, baseHealth = 30 },
	Cinderpup = { rate = 0.35, baseHealth = 45 },
	Glasswing = { rate = 0.1, baseHealth = 70 },
}
local REACH, COOLDOWN, TEAM_SIZE, STORAGE = 30, 2, 4, 200
local BREAK_LIMIT = 3 -- failed throws before it flees

local remote = Instance.new("RemoteEvent")
remote.Name = "Taming"
remote.Parent = ReplicatedStorage

local teams: { [Player]: { Caught } } = {}
local boxes: { [Player]: { Caught } } = {}
local nextThrow: { [Player]: number } = {}
local claimed: { [Model]: boolean } = setmetatable({}, { __mode = "k" }) :: any
local fails: { [Model]: number } = setmetatable({}, { __mode = "k" }) :: any
local rng = Random.new()

-- Half health doubles the chance compared with no damage at all, roughly.
local function chance(model: Model, species: Species, snare: number): number
	local health = tonumber(model:GetAttribute("Health")) or species.baseHealth
	local missing = 1 - math.clamp(health / species.baseHealth, 0, 1)
	local calm = if model:GetAttribute("Calmed") == true then 1.3 else 1
	return math.clamp(species.rate * (0.5 + missing) * calm * snare, 0.02, 0.95)
end

local function store(player: Player, caught: Caught): boolean
	local team = teams[player] or {}
	local box = boxes[player] or {}
	teams[player], boxes[player] = team, box
	if #team < TEAM_SIZE then
		table.insert(team, caught)
		return true
	elseif #box < STORAGE then
		table.insert(box, caught)
		return true
	end
	return false
end

local function full(player: Player): boolean
	local team, box = teams[player], boxes[player]
	return team ~= nil and box ~= nil and #team >= TEAM_SIZE and #box >= STORAGE
end

remote.OnServerEvent:Connect(function(player: Player, target: unknown)
	local now = os.clock()
	if now < (nextThrow[player] or 0) then
		return
	end
	if typeof(target) ~= "Instance" or not target:IsA("Model") then
		return
	end
	local wild = workspace:FindFirstChild("Wild")
	if not wild or target.Parent ~= wild or claimed[target] then
		return
	end
	local name = target:GetAttribute("Species")
	if typeof(name) ~= "string" then
		return
	end
	local species = SPECIES[name]
	local body = target.PrimaryPart
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not species or not body or not root or not root:IsA("BasePart") then
		return
	end
	if (root.Position - body.Position).Magnitude > REACH then
		return
	end
	if full(player) then
		remote:FireClient(player, "StorageFull")
		return
	end
	nextThrow[player] = now + COOLDOWN
	claimed[target] = true -- nobody else can throw while this one is resolving
	local success = rng:NextNumber() < chance(target, species, 1)
	remote:FireAllClients("Throw", player, target, success)
	task.delay(1.5, function()
		if not target.Parent then
			return
		end
		if success and player.Parent == Players then
			local caught: Caught = {
				id = HttpService:GenerateGUID(false),
				species = name,
				level = tonumber(target:GetAttribute("Level")) or 1,
				potential = rng:NextInteger(0, 100),
				caughtAt = os.time(),
			}
			if store(player, caught) then
				remote:FireClient(player, "Caught", caught)
				target:Destroy()
				return
			end
		end
		fails[target] = (fails[target] or 0) + 1
		if fails[target] >= BREAK_LIMIT then
			target:Destroy() -- it escapes; your spawner will bring another
		else
			claimed[target] = nil
		end
	end)
end)

Players.PlayerRemoving:Connect(function(player)
	-- Save teams[player] and boxes[player] here before clearing.
	teams[player], boxes[player], nextThrow[player] = nil, nil, nil
end)
```

If rare creatures are contested, give each player their own wild spawns or a first-claim rule that is announced, or the fastest player takes everything.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First catch | Guaranteed, inside two minutes |
| Common catch chance | 60 to 80% after weakening |
| Rare catch chance | 10 to 25%, with pity |
| Species at launch | 24 to 30, in 4 habitats |
| Team size | 3 to 6 |
| Variant chance | 1 in 200 to 1 in 1,000, shown in the game |

## Map and interface

- Let creatures be seen before they are reached: on rocks, in water, overhead.
- Show name, level, catch chance and "new" above a target.
- The index shows silhouettes with a habitat hint.

## Money

Games of this type mostly sell storage, luck or rare variant charms, faster battles, experience boosts, extra snares and character packs. `references/games.md` lists real prices. Keep every species catchable by free players, and treat paid eggs and packs as `roblox-paid-random-items`.

## Common mistakes

- Creatures that are recolors of one body.
- A catch with no animation, so nothing is felt.
- One creature that beats everything.
- Duplicates with no use. Let them fuse, train others or be released for a reward.

## Test before launch

- Two players throw at one creature at once.
- Leave during the throw.
- Fill storage, then catch.
- Roll 100,000 catches and compare with the shown chance.

## Related skills

`roblox-creature-design`, `roblox-pets`, `roblox-loot-tables`, `roblox-turn-based-rpg`, `roblox-trading`, `roblox-procedural-animation`

## Official docs

- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores)
- [Pathfinding](https://create.roblox.com/docs/characters/pathfinding)
