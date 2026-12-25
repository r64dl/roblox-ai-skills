---
name: roblox-creative-building
description: Build a home building and decorating game with plots, furniture placement, painting, budgets, saving and visiting. Use for house builders, dream home roleplay, interior design or renovation games.
license: MIT
metadata:
  category: games-building-vehicles
---

# Creative building and homes

A home game gives the player a lot, a catalog and time. There is no win screen. The reward is a place that looks like theirs and a friend saying so.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. Earn a little, through jobs, challenges or time.
2. Pick something from the catalog.
3. Place, turn, recolor and adjust it.
4. Stand back and look.
5. Invite someone in.
6. Get a new idea and go again.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Free builder | Total control | Tools: move, rotate, paint, copy, undo |
| Home life | Living in what you made | Furniture that does something |
| Client design | Meeting a brief | Judging and clear requests |
| Renovation | Turning a wreck around | Cleaning and repair feel |
| Build contest | A theme and an audience | Fair voting |

## Build order

1. One flat lot, a floor tile and a wall, with a ghost preview.
2. Rotate, delete and undo.
3. Twenty furniture items that fit a grid, some sittable.
4. Saving and loading the lot (`roblox-player-data`).
5. Paint and materials, a second floor and doors.
6. Money, visiting, permissions and contests.

## The key system

The lot is saved as a list of items with positions relative to the lot. The server checks each placement with its own catalog: bounds, overlap, money and count. Overlap is computed from the list, so it needs no physics.

```luau
-- ServerScriptService/Homes.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Def = { width: number, depth: number, price: number, layer: string }
type Item = { kind: string, x: number, z: number, turn: number }
type Home = { money: number, items: { [number]: Item }, count: number, nextId: number, last: number }

local CATALOG: { [string]: Def } = {
	Rug = { width = 3, depth = 2, price = 20, layer = "floor" },
	Sofa = { width = 3, depth = 1, price = 80, layer = "object" },
	Table = { width = 2, depth = 2, price = 60, layer = "object" },
}
local LOT, LIMIT = 30, 300

local remote = Instance.new("RemoteFunction")
remote.Name = "Build"
remote.Parent = ReplicatedStorage

local homes: { [Player]: Home } = {}

local function footprint(item: Item): (number, number)
	local def = CATALOG[item.kind]
	if item.turn % 2 == 1 then
		return def.depth, def.width
	end
	return def.width, def.depth
end

local function fits(home: Home, item: Item): boolean
	local width, depth = footprint(item)
	if item.x < 0 or item.z < 0 or item.x + width > LOT or item.z + depth > LOT then
		return false
	end
	for _, other in home.items do
		if CATALOG[other.kind].layer == CATALOG[item.kind].layer then
			local w, d = footprint(other)
			if item.x < other.x + w and other.x < item.x + width and item.z < other.z + d and other.z < item.z + depth then
				return false
			end
		end
	end
	return true
end

local function whole(value: unknown): number?
	if typeof(value) == "number" and value == value and value % 1 == 0 and math.abs(value) < 1000 then
		return value
	end
	return nil
end

remote.OnServerInvoke = function(player: Player, action: unknown, a: unknown, b: unknown, c: unknown, d: unknown): (boolean, number?)
	local home = homes[player]
	if not home or os.clock() - home.last < 0.1 then
		return false, nil
	end
	home.last = os.clock()
	if action == "Place" and typeof(a) == "string" then
		local def = CATALOG[a]
		local x, z, turn = whole(b), whole(c), whole(d)
		if not def or not x or not z or not turn or turn < 0 or turn > 3 then
			return false, nil
		end
		local item: Item = { kind = a, x = x, z = z, turn = turn }
		if home.count >= LIMIT or home.money < def.price or not fits(home, item) then
			return false, nil
		end
		home.money -= def.price
		home.count += 1
		home.nextId += 1
		home.items[home.nextId] = item
		player:SetAttribute("Money", home.money)
		return true, home.nextId
	elseif action == "Remove" then
		local id = whole(a)
		local item = id and home.items[id]
		if not id or not item then
			return false, nil
		end
		home.items[id] = nil
		home.count -= 1
		home.money += CATALOG[item.kind].price -- full refund keeps experiments free
		player:SetAttribute("Money", home.money)
		return true, id
	end
	return false, nil
end

local function added(player: Player)
	homes[player] = { money = 500, items = {}, count = 0, nextId = 0, last = 0 }
	player:SetAttribute("Money", 500)
end
Players.PlayerAdded:Connect(added)
for _, player in Players:GetPlayers() do
	added(player)
end
Players.PlayerRemoving:Connect(function(player)
	homes[player] = nil
end)
```

The client shows the ghost and calls this function. The same folder of models is used to draw each accepted item on the lot.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Grid | 1 stud or half a block, with 90 degree turns |
| Lot | 30 by 30 cells, expansions later |
| Item limit | 300 per lot, raised after phone tests |
| Catalog at launch | 40 to 80 items in 6 groups |
| Starting money | Enough to furnish one room |
| Sell back | Full price, or full for the first few minutes |

## Map and interface

- A street of lots so people see each other's homes.
- Catalog with pictures, groups, search and recent items.
- A build mode camera that looks down and hides upper floors.
- A clear switch between build and live modes.
- An example house new players can walk through.

## Money

Passes in these games often sell bigger lots, more floors, premium furniture or materials, extra save slots and higher item limits. `references/games.md` lists prices. Keep walls, floors, doors and basic furniture free of real money. Sell style, never the ability to undo.

## Common mistakes

- Placement that fights the camera on touch.
- Saving world positions, so a home breaks on a different lot.
- Visitors able to delete things.
- Player text and pictures shown unfiltered.
- A catalog where everything good is locked for days.

## Test before launch

- Send overlapping, negative, fractional and huge placements.
- Load a full lot on a low phone and measure the time.
- Change servers and lots, then compare the house.
- Try to block doors and trap a visitor.
- Ask a first-time player to build a room without help.

## Related skills

`roblox-building`, `roblox-placement-system`, `roblox-player-data`, `roblox-content-policy`, `roblox-text-filtering`, `roblox-social-features`, `roblox-voxel-sandbox`

## Official docs

- [3D dragging](https://create.roblox.com/docs/ui/3D-drag-detectors)
- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
