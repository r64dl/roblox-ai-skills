---
name: roblox-procedural-generation
description: Generate dungeons, mazes, worlds and random layouts from a seed on the server. Use for roguelikes, infinite maps, random rooms or daily-seed challenges.
license: MIT
metadata:
  category: world
---

# Procedural generation

Generate on the server from a seed, log the seed, and use a separate `Random` for each concern. Then a bug can be replayed exactly, and adding loot does not change the layout.

## Separate layout from building

Compute the layout as plain data, validate it, and only then create instances. Data can be tested in milliseconds and rejected when it is bad.

## Room dungeon on a grid

```luau
type Cell = { x: number, z: number, doors: { [string]: boolean }, depth: number }
local DIRECTIONS = {
	{ name = "North", x = 0, z = -1, opposite = "South" },
	{ name = "South", x = 0, z = 1, opposite = "North" },
	{ name = "East", x = 1, z = 0, opposite = "West" },
	{ name = "West", x = -1, z = 0, opposite = "East" },
}

local function generate(seed: number, roomCount: number): { [string]: Cell }
	local random = Random.new(seed)
	local start: Cell = { x = 0, z = 0, doors = {}, depth = 0 }
	local cells: { [string]: Cell } = { ["0,0"] = start }
	local list = { start }
	while #list < roomCount do
		local from = list[random:NextInteger(math.max(1, #list - 3), #list)] -- favors recent rooms, so longer paths
		local direction = DIRECTIONS[random:NextInteger(1, 4)]
		local x, z = from.x + direction.x, from.z + direction.z
		local key = `{x},{z}`
		if cells[key] then
			from = list[random:NextInteger(1, #list)] -- avoid getting boxed in
			x, z = from.x + direction.x, from.z + direction.z
			key = `{x},{z}`
		end
		if not cells[key] then
			local cell: Cell = { x = x, z = z, doors = { [direction.opposite] = true }, depth = from.depth + 1 }
			from.doors[direction.name] = true
			cells[key] = cell
			table.insert(list, cell)
		end
	end
	return cells
end

local layout = generate(12345, 12)
print(layout["0,0"].depth)
```

Put the boss in the deepest cell, treasure in cells with one door, and shops halfway. Every room connects to an existing one, so everything is reachable.

## Building

- Clone room templates from `ServerStorage`. Position them with `PivotTo` and mark doorways with attachments.
- Build a few rooms per frame. Parent each finished model once.
- Put players in only when their first rooms exist.

## Which method

| Want | Use |
| --- | --- |
| Hills, biomes | Layered `math.noise` |
| Perfect maze | Depth-first carving |
| Rooms and doors | Grid growth, as above |
| Caves | Cellular automata |
| Scattered trees | Poisson disc, or a jittered grid |

## Related skills

`roblox-terrain`, `roblox-loot-tables`, `roblox-streaming`

## Official docs

- [Random](https://create.roblox.com/docs/reference/engine/datatypes/Random)
- [math](https://create.roblox.com/docs/reference/engine/libraries/math)
