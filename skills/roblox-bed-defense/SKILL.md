---
name: roblox-bed-defense
description: Build a team bed or base defense game with island generators, block bridging, layered defenses, a respawn that ends when the base falls, and match shops. Use for bed battles, sky island fights, egg or core defense PvP.
license: MIT
metadata:
  category: games-action
---

# Bed and base defense

Each team has one thing that lets it come back to life. Protect it and you can take risks. Lose it and every fall is final. That single rule turns a block fight into a story with a middle and an ending.

`references/games.md` lists real games of this kind. `references/design.md` covers the map, economy, block types, team balance, controls and updates.

## Core loop

1. Spawn on your team island.
2. Collect currency from your generator.
3. Buy blocks, tools and weapons.
4. Wrap your base and bridge toward the middle or an enemy.
5. Break an enemy base while someone guards yours.
6. Last team standing wins, then a new match starts.

Plan for 10 to 18 minute matches. An eliminated player must be able to leave for a new match at once.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Four teams of two or four | Alliances and betrayals | Map symmetry |
| Two large teams | Roles and big pushes | Spawning and respawn pacing |
| Solo sky islands | Looting and one life | Fast queue |
| Kit mode | A special ability per player | Balance |

## Build order

1. Two islands, one bed each, placing and breaking blocks on a grid.
2. Generator, shop with wool, wood and a sword.
3. Bed rules, respawn, void fall and a winner.
4. Upgrades and a shared middle generator.
5. Four teams and a queue (`roblox-round-system`, `roblox-teleport-matchmaking`).
6. Kits only after the plain version is fun.

## The key system

Blocks live in a server grid. Placing requires reach, a supporting neighbor and stock. Breaking takes several hits by block type. Only blocks that players placed can be broken, and the bed rule decides who respawns.

```luau
-- ServerScriptService/Blocks.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local CELL, REACH, PLACE_GAP, HIT_GAP, LIMIT = 3, 18, 0.15, 0.25, 60
local TOUGHNESS: { [string]: number } = { Wool = 2, Wood = 5, Stone = 10 }

local remote = Instance.new("RemoteEvent")
remote.Name = "Blocks"
remote.Parent = ReplicatedStorage
local folder = Instance.new("Folder")
folder.Name = "PlacedBlocks"
folder.Parent = workspace

local grid: { [string]: { part: Part, hits: number } } = {}
local placedAt: { [Player]: number } = {}
local hitAt: { [Player]: number } = {}

local function key(cell: Vector3): string
	return `{cell.X},{cell.Y},{cell.Z}`
end

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	return if root and root:IsA("BasePart") and humanoid and humanoid.Health > 0 then root else nil
end

local function supported(cell: Vector3): boolean
	for _, step in { Vector3.xAxis, Vector3.yAxis, Vector3.zAxis } do
		if grid[key(cell + step)] or grid[key(cell - step)] then
			return true
		end
	end
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = { workspace:WaitForChild("Islands") }
	return #workspace:GetPartBoundsInBox(CFrame.new(cell * CELL), Vector3.one * (CELL + 0.4), params) > 0
end

local function free(position: Vector3): boolean
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { folder }
	return #workspace:GetPartBoundsInBox(CFrame.new(position), Vector3.one * (CELL - 0.2), params) == 0
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, cell: unknown, kind: unknown)
	local root = rootOf(player)
	if not root or typeof(cell) ~= "Vector3" or cell ~= cell or cell.Magnitude > 1000 then
		return
	end
	cell = Vector3.new(math.round(cell.X), math.round(cell.Y), math.round(cell.Z))
	local position = cell * CELL
	if (position - root.Position).Magnitude > REACH then
		return
	end
	local now = os.clock()
	local id = key(cell)
	if action == "Place" and typeof(kind) == "string" and TOUGHNESS[kind] then
		local stock = tonumber(player:GetAttribute(kind)) or 0
		if now - (placedAt[player] or 0) < PLACE_GAP or grid[id] or stock < 1 then
			return
		end
		if position.Y > LIMIT or not supported(cell) or not free(position) then
			return
		end
		placedAt[player] = now
		player:SetAttribute(kind, stock - 1)
		local part = Instance.new("Part")
		part.Size = Vector3.one * CELL
		part.Position = position
		part.Anchored = true
		part.Material = if kind == "Stone" then Enum.Material.Slate elseif kind == "Wood" then Enum.Material.WoodPlanks else Enum.Material.Fabric
		part.Color = player.TeamColor.Color
		part.Parent = folder
		grid[id] = { part = part, hits = TOUGHNESS[kind] }
	elseif action == "Hit" and grid[id] and now - (hitAt[player] or 0) >= HIT_GAP then
		hitAt[player] = now
		local block = grid[id]
		block.hits -= 1
		if block.hits <= 0 then
			grid[id] = nil
			block.part:Destroy()
		else
			block.part.Transparency = 0.3 * (1 - block.hits / 10)
		end
	end
end)

local beds = workspace:WaitForChild("Beds")
local function onCharacter(player: Player, character: Model)
	local humanoid = character:WaitForChild("Humanoid", 10)
	if humanoid and humanoid:IsA("Humanoid") then
		humanoid.Died:Connect(function()
			local team = player.Team
			local bedStands = team ~= nil and beds:FindFirstChild(team.Name) ~= nil
			task.delay(5, function()
				if player.Parent and bedStands and player.Character == character then
					player:LoadCharacterAsync()
				elseif player.Parent and not bedStands then
					player:SetAttribute("Eliminated", true)
				end
			end)
		end)
	end
end
Players.PlayerAdded:Connect(function(player)
	player.CharacterAdded:Connect(function(character)
		onCharacter(player, character)
	end)
end)
Players.PlayerRemoving:Connect(function(player)
	placedAt[player], hitAt[player] = nil, nil
end)
```

Set `Players.CharacterAutoLoads` to false so only this rule and your round script spawn people. A bed is a model named after its team inside `Beds`. Destroy it on the server when an enemy breaks through, and announce it loudly. Respawn is decided at the moment of death, so a player who died while the bed stood still returns.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Team generator | 1 iron every 1.5 s |
| Middle generator | A rarer gem every 20 to 30 s |
| Wool | 16 blocks for 4 iron |
| Respawn | 5 s |
| Teams | 4 teams of 2 to 4 |
| Sudden end | Beds vanish at minute 15 |

## Map and interface

- Make islands identical and equally far from the middle.
- Leave a gap that takes 10 to 15 seconds to bridge.
- Show each team's bed status at the top with a shape as well as a color.
- Show a ghost block where the next one will go.
- A shop keeper with one screen beats a long menu in a fight.

## Money

This genre commonly sells kits, a VIP pass, block and finisher skins, and battle passes. Kits that add power decide matches, so either keep them sidegrades that free players can earn, or offer a free rotation and a no-kit mode. Never sell match currency that buys stronger gear.

## Common mistakes

- Blocks placed in mid air or inside players.
- Breakable map pieces, so islands vanish.
- A generator that keeps paying a defeated team.
- Long matches where eliminated players watch for ten minutes.
- Teams filled unevenly by friends joining.

## Test before launch

- Place far away, without stock, inside a player and at extreme height.
- Break a bed while its owner is respawning.
- Leave as the last member of a team. The match must still end.
- Run a full match with 16 players and watch part counts.

## Related skills

`roblox-round-system`, `roblox-placement-system`, `roblox-teleport-matchmaking`, `roblox-melee-combat`, `roblox-secure-remotes`, `roblox-shop`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Collisions](https://create.roblox.com/docs/workspace/collisions)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
