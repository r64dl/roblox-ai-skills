---
name: roblox-civilization-survival
description: Build a tribe or village survival game where players found settlements, gather and share stockpiles, take jobs, advance through ages, trade and fight rival towns. Use for civilization, dynasty and tribe games.
license: MIT
metadata:
  category: games-rpg
---

# Tribes, villages and civilizations

The draw of this type is seeing a place exist because people built it. One player cannot do everything, so strangers become farmers, builders, guards and leaders, and the town remembers them.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Ages, diplomacy and persistence are in `references/design.md`.

## Core loop

1. Join a village or found one.
2. Gather food and materials.
3. Deposit into the shared stockpile or build for yourself.
4. Take on a job that others need.
5. Advance the town to a new age, which opens new work.
6. Trade with neighbors, or defend against them.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Lineage town | Being born into a village, growing old | Roles and social play |
| Tribe PvP | Raids and clan pride | Fair combat and base defense |
| Peaceful builder | A town that grows prettier | Building tools |
| Territory conquest | A map that changes color | Clear map and alliances |
| Village leader | Guiding computer villagers | Villager behavior and choices |

## Build order

1. Gather wood and food, with a hunger bar gentle enough to ignore for a while.
2. Found a town hall, join it, deposit to a stockpile.
3. Placement for houses and farms (`roblox-placement-system`).
4. Jobs with one clear action each.
5. One age upgrade that changes how the town looks.
6. Raids or trade, only after building feels good.

## The key system

The server holds each town: who belongs, what is stored, who may take from it and when it may advance. Every change goes through one function so that two players cannot spend the same wood.

```luau
-- ServerScriptService/Towns.luau (ModuleScript)
export type Rank = "Leader" | "Builder" | "Member"
export type Town = {
	name: string,
	hall: Vector3,
	age: number,
	stock: { [string]: number }, -- "Wood", "Food" and "Stone"
	members: { [number]: Rank },
}
type Cost = { [string]: number }

local AGES: { { name: string, cost: Cost, people: number } } = {
	{ name = "Camp", cost = {}, people = 1 },
	{ name = "Village", cost = { Wood = 200, Food = 100 }, people = 3 },
	{ name = "Town", cost = { Wood = 600, Food = 300, Stone = 250 }, people = 5 },
}
local CARRY_LIMIT, DEPOSIT_RANGE, TOWN_SPACING = 60, 25, 200

local Towns = {}
local list: { Town } = {}

local function townOf(userId: number): Town?
	for _, town in list do
		if town.members[userId] then
			return town
		end
	end
	return nil
end

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function isResource(value: unknown): boolean
	return value == "Wood" or value == "Food" or value == "Stone"
end

-- filteredName must already have passed through text filtering.
function Towns.found(player: Player, filteredName: string): Town?
	local root = rootOf(player)
	if not root or townOf(player.UserId) then
		return nil
	end
	for _, other in list do
		if (other.hall - root.Position).Magnitude < TOWN_SPACING then
			return nil
		end
	end
	local town: Town = {
		name = filteredName,
		hall = root.Position,
		age = 1,
		stock = { Wood = 0, Food = 0, Stone = 0 },
		members = { [player.UserId] = "Leader" },
	}
	table.insert(list, town)
	return town
end

-- Gathering scripts add to the backpack attribute. Only this function moves it to the town.
function Towns.deposit(player: Player, resource: unknown): number
	local town, root = townOf(player.UserId), rootOf(player)
	if not town or not root or not isResource(resource) then
		return 0
	end
	if (root.Position - town.hall).Magnitude > DEPOSIT_RANGE then
		return 0
	end
	local kind = resource :: string
	local key = "Carry" .. kind
	local carried = math.clamp(math.floor(tonumber(player:GetAttribute(key)) or 0), 0, CARRY_LIMIT)
	player:SetAttribute(key, 0)
	town.stock[kind] += carried
	return carried
end

function Towns.advance(player: Player): boolean
	local town = townOf(player.UserId)
	if not town or town.members[player.UserId] ~= "Leader" then
		return false
	end
	local nextAge = AGES[town.age + 1]
	if not nextAge then
		return false
	end
	local people = 0
	for _ in town.members do
		people += 1
	end
	if people < nextAge.people then
		return false
	end
	for resource, amount in nextAge.cost do
		if town.stock[resource] < amount then
			return false
		end
	end
	for resource, amount in nextAge.cost do
		town.stock[resource] -= amount
	end
	town.age += 1
	return true
end

function Towns.leave(userId: number)
	local town = townOf(userId)
	if not town then
		return
	end
	local rank = town.members[userId]
	town.members[userId] = nil
	local heir, builder = next(town.members), nil :: number?
	for id, other in town.members do
		if other == "Builder" then
			builder = id
		end
	end
	if not heir then
		table.remove(list, table.find(list, town) :: number)
	elseif rank == "Leader" then
		town.members[builder or heir] = "Leader"
	end
end

return Towns
```

None of these functions yields, so each one finishes before the next request starts. Keep it that way: save the town after changing it, not in the middle. Call `leave` from `PlayerRemoving` if towns last only as long as the server.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Hunger from full to empty | 12 to 20 minutes |
| First hut | Under 3 minutes solo |
| Second age | 15 to 25 minutes with 3 players |
| Carry limit | 60, so trips matter |
| Town spacing | Far enough that building never overlaps |
| Raid warning | At least 2 minutes, and none for new towns for 15 |

## Map and interface

- Give each town a banner and color visible from a distance.
- Place resources so that towns meet at the middle.
- Show the next age, what it needs and who can contribute.

## Money

Games of this type mostly sell less hunger, more carrying, faster growth or building, extra character slots, cosmetics and clan features. `references/games.md` lists real prices. In a game with raids, keep purchases away from damage and health, or free towns stop existing.

## Common mistakes

- A new player with nothing to do but be attacked.
- A leader who can empty the stockpile or exile everyone.
- Unfiltered town names and signs.
- Hunger so fast that nobody has time to build.
- A server where one giant town wins in the first hour.

## Test before launch

- Deposit from across the map, and twice in one frame.
- Have the leader leave.
- Fill a server with towns and check part count.
- Watch a lone new player for ten minutes.

## Related skills

`roblox-placement-system`, `roblox-building`, `roblox-text-filtering`, `roblox-moderation-bans`, `roblox-datastores`, `roblox-inventory`

## Official docs

- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
