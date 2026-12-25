---
name: roblox-liminal-backrooms
description: Build liminal horror with endless rooms, level design that unsettles, seeded generation, rare creatures and co-op escape goals. Use for backrooms, poolrooms, empty malls and other liminal exploration.
license: MIT
metadata:
  category: games-survival
---

# Liminal and endless room horror

The place is the monster. It looks familiar, has nobody in it and does not add up. Players walk on because each corner might finally explain something.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Level plans, creatures and controls are in `references/design.md`.

## Core loop

1. Arrive somewhere ordinary and wrong.
2. Explore and learn how this level behaves.
3. Find items, notes or switches.
4. Something notices you: hide, run or stay quiet.
5. Find the way down or out.
6. A new level with new rules.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Level by level escape | Discovery and chapters | Distinct levels, clear goals |
| Pure exploration | Mood and photographs | Architecture, sound, secrets |
| Extraction | Risking loot to go deeper | Carry limits, a way home |
| Survival | Holding out in the maze | Supplies, shelter |
| Player built mazes | Scaring friends | Safe editor, moderation |

The broad idea of endless yellow rooms is shared online, but particular films, videos, wikis, level write-ups and creature designs have authors with their own terms. Build your own places: a closed swimming school, a night ferry, a showroom that repeats. Read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Build order

1. One room kit, good lighting and a hum. Is walking alone already uneasy?
2. Generated layout with a fixed exit goal.
3. One thing to collect and one door it opens.
4. One creature, heard long before it is seen.
5. A second level that breaks a rule of the first.
6. Saved level unlocks (`roblox-player-data`).

## The key system

The server builds rooms around players from a seed and removes them when everyone has left. The same cell always comes out the same, so friends see one maze and a return path still exists. Each cell opens to the north or the west, which keeps the maze connected, and extra openings create loops to escape through.

```luau
-- ServerScriptService/Rooms.server.luau
local Players = game:GetService("Players")

local CELL, HEIGHT, LOAD, KEEP = 24, 12, 4, 6
local SEED = Random.new():NextInteger(1, 1_000_000)

local folder = Instance.new("Folder")
folder.Name = "Rooms"
folder.Parent = workspace

local built: { [string]: { x: number, z: number, model: Model } } = {}

local function block(model: Model, size: Vector3, position: Vector3, color: Color3)
	local part = Instance.new("Part")
	part.Anchored = true
	part.Size = size
	part.Position = position
	part.Color = color
	part.Material = Enum.Material.SmoothPlastic
	part.Parent = model
end

local function build(x: number, z: number)
	local key = `{x}:{z}`
	if built[key] then
		return
	end
	local rng = Random.new(SEED + x * 73856 + z * 19349663)
	local model = Instance.new("Model")
	model.Name = key
	local center = Vector3.new(x * CELL, 0, z * CELL)
	local wall = Color3.fromRGB(170, 190, 185)
	block(model, Vector3.new(CELL, 1, CELL), center - Vector3.yAxis * 0.5, Color3.fromRGB(90, 110, 110))
	block(model, Vector3.new(CELL, 1, CELL), center + Vector3.yAxis * (HEIGHT + 0.5), wall)

	local openNorth = rng:NextNumber() < 0.5
	local openWest = not openNorth
	if rng:NextNumber() < 0.3 then
		openNorth, openWest = true, true -- loops
	end
	local lift = Vector3.yAxis * HEIGHT / 2
	if not openNorth then
		block(model, Vector3.new(CELL, HEIGHT, 1), center + Vector3.new(0, 0, -CELL / 2) + lift, wall)
	end
	if not openWest then
		block(model, Vector3.new(1, HEIGHT, CELL), center + Vector3.new(-CELL / 2, 0, 0) + lift, wall)
	end
	if rng:NextNumber() < 0.25 then
		local offset = Vector3.new(rng:NextInteger(-6, 6), 0, rng:NextInteger(-6, 6))
		block(model, Vector3.new(3, HEIGHT, 3), center + offset + lift, wall)
	end
	model.ModelStreamingMode = Enum.ModelStreamingMode.Atomic
	model.Parent = folder
	built[key] = { x = x, z = z, model = model }
end

local function cellsOfPlayers(): { Vector2 }
	local cells: { Vector2 } = {}
	for _, player in Players:GetPlayers() do
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if root and root:IsA("BasePart") then
			local p = root.Position
			table.insert(cells, Vector2.new(math.floor(p.X / CELL + 0.5), math.floor(p.Z / CELL + 0.5)))
		end
	end
	return cells
end

local function update()
	local cells = cellsOfPlayers()
	for _, cell in cells do
		for dx = -LOAD, LOAD do
			for dz = -LOAD, LOAD do
				build(cell.X + dx, cell.Y + dz)
			end
		end
	end
	for key, room in built do
		local needed = false
		for _, cell in cells do
			if math.abs(room.x - cell.X) <= KEEP and math.abs(room.z - cell.Y) <= KEEP then
				needed = true
				break
			end
		end
		if not needed then
			room.model:Destroy()
			built[key] = nil
		end
	end
end

for x = -LOAD, LOAD do
	for z = -LOAD, LOAD do
		build(x, z) -- ground exists before the first spawn
	end
end

task.spawn(function()
	while true do
		update()
		task.wait(0.5)
	end
end)
```

Put spawns at the origin. Replace the plain blocks with a few authored room models, keep the doorway positions, and let fog or turns hide the loading edge. Store opened doors and taken items by cell key, or they will return when a cell rebuilds.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Level length | 6 to 12 minutes |
| First odd event | Within 90 s |
| First creature sighting | 3 to 5 minutes |
| Room variants per level | 12 or more |
| Players per group | 1 to 6 |
| Walk speed | Slightly slow, sprint limited |

## Map and interface

- Give a goal in one line: find three fuses, reach the lift.
- Add landmarks: one red chair is worth a hundred plain rooms.
- Let players leave marks, such as glow sticks.
- Keep the screen almost empty.
- Use a looping hum and drop it to silence before something happens.

## Money

Passes seen in `references/games.md` include better flashlights, speed, night vision, sensing tools, revives, emotes and weapons in combat versions. Sell comfort and looks, and keep levels free to explore. A sensing pass should not remove the threat. Random reward boxes follow `roblox-paid-random-items`.

## Common mistakes

- Identical rooms until boredom beats fear.
- Total darkness that only shows nothing.
- A creature that appears so often it becomes furniture.
- Generation that traps players or seals the exit.
- Copying a known video shot for shot.

## Test before launch

- Walk in one direction for ten minutes and watch part count and memory.
- Split two players far apart, then reunite them.
- Confirm the goal is reachable over many seeds.
- Play with sound off and on a weak phone.
- Set content maturity honestly (`roblox-content-policy`).

## Related skills

`roblox-procedural-generation`, `roblox-streaming`, `roblox-lighting`, `roblox-audio`, `roblox-horror`, `roblox-enemy-ai`

## Official docs

- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Lighting](https://create.roblox.com/docs/environment/lighting)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
