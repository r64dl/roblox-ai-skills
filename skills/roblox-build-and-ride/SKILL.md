---
name: roblox-build-and-ride
description: Build a game where players assemble a boat, car or cart from blocks and parts, launch it through hazards, earn by distance and upgrade. Use for boat-for-treasure, build-a-car or draw-a-cart games.
license: MIT
metadata:
  category: games-building-vehicles
---

# Build a vehicle and survive the trip

The player makes a guess about engineering, launches it and watches the guess come true or fall apart. Both outcomes should be fun, and both should pay.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. Build on your dock or garage with the parts you own.
2. Launch.
3. Ride: steer a little, watch parts take hits.
4. End when the core is destroyed, stuck or at the finish.
5. Get coins for distance, plus treasure at landmarks.
6. Buy parts, change the design and launch again.

The build from last time should still be there. Rebuilding by hand every run drives players away.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Boat voyage | Surviving a river of hazards | Floating and breakable parts |
| Distance car | Engines, fuel and ramps | Handling of odd shapes |
| Draw to build | Instant, silly designs | Turning a sketch into a safe body |
| Crew boat | Friends with different jobs | Teamwork and roles |
| Free engineering | Planes and machines | Build tools and physics limits |

## Build order

1. A fixed raft with a thruster, and a straight course that pays by distance.
2. A grid builder with wood, a seat and one engine.
3. Part health and breaking.
4. Saving the blueprint (`roblox-player-data`).
5. Four hazards, checkpoints and treasure.
6. More materials, propulsion types and a second course.

## The key system

Save and validate a blueprint, not a model. At launch the server builds the vehicle, welds it to the seat, and measures the distance itself.

```luau
-- ServerScriptService/Voyage.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Block = { kind: string, cell: Vector3 }
type Run = { model: Model, core: BasePart, startZ: number, best: number, since: number }

local KINDS: { [string]: number } = { Wood = 40, Metal = 120, Seat = 60 } -- health
local MAX_BLOCKS, BOUND, TOP_SPEED, SIZE = 80, 6, 90, 4

local remote = Instance.new("RemoteFunction")
remote.Name = "Launch"
remote.Parent = ReplicatedStorage

local runs: { [Player]: Run } = {}

local function validate(data: unknown): { Block }?
	if typeof(data) ~= "table" then
		return nil
	end
	local blocks: { Block } = {}
	local used: { [Vector3]: boolean } = {}
	for _, raw in data :: { any } do
		if typeof(raw) ~= "table" then
			return nil
		end
		local kind, cell = raw.kind, raw.cell
		if typeof(kind) ~= "string" or not KINDS[kind] or typeof(cell) ~= "Vector3" then
			return nil
		end
		if cell ~= cell:Floor() or used[cell] or math.max(math.abs(cell.X), math.abs(cell.Y), math.abs(cell.Z)) > BOUND then
			return nil
		end
		used[cell] = true
		table.insert(blocks, { kind = kind, cell = cell })
		if #blocks > MAX_BLOCKS then
			return nil
		end
	end
	return if used[Vector3.zero] then blocks else nil
end

local function finish(player: Player)
	local run = runs[player]
	if not run then
		return
	end
	runs[player] = nil
	run.model:Destroy()
	local coins = tonumber(player:GetAttribute("Coins")) or 0
	player:SetAttribute("Coins", coins + math.floor(run.best / 20))
end

remote.OnServerInvoke = function(player: Player, data: unknown): boolean
	local blocks = validate(data)
	if not blocks or runs[player] then
		return false
	end
	local model = Instance.new("Model")
	local origin = Vector3.new(0, 10, 0)
	local core: Part? = nil
	for _, block in blocks do
		local part = Instance.new("Part")
		part.Size = Vector3.one * SIZE
		part.Position = origin + block.cell * SIZE
		part:SetAttribute("Health", KINDS[block.kind])
		part.Parent = model
		if block.cell == Vector3.zero then
			core = part
		end
	end
	assert(core, "validated blueprint has a core")
	for _, part in model:GetChildren() do
		if part ~= core and part:IsA("BasePart") then
			local weld = Instance.new("WeldConstraint")
			weld.Part0 = core
			weld.Part1 = part
			weld.Parent = part
		end
	end
	model.PrimaryPart = core
	model.Parent = workspace
	runs[player] = { model = model, core = core, startZ = origin.Z, best = 0, since = os.clock() }
	return true
end

task.spawn(function()
	while true do
		task.wait(0.5)
		for player, run in runs do
			local elapsed = os.clock() - run.since
			local distance = run.core.Position.Z - run.startZ
			-- never credit more than an honest vehicle could have covered
			run.best = math.max(run.best, math.min(distance, elapsed * TOP_SPEED))
			if not run.core.Parent or run.core.Position.Y < -20 or elapsed > 300 then
				finish(player)
			end
		end
	end
end)

Players.PlayerRemoving:Connect(finish)
```

This sample launches at one spot with a free parts supply. A full game gives each player a lane, checks the parts they own and seats them after welding. Welding everything to one core is simple. To let pieces snap off, weld neighbors to each other instead and find what is still connected to the core after a break.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First launch | Within 60 seconds, with a ready-made raft |
| Run length | 40 to 90 s early, 3 to 5 minutes for a full course |
| Blocks | 30 at start, 80 to 200 later |
| Wood and metal health | 40 and 120 |
| Pay | Always something, even for 50 studs |
| Checkpoints | Every 30 to 45 seconds |

## Map and interface

- A course where the next hazard is visible before it arrives.
- Distance on screen with a marker at your record.
- Build mode shows weight, buoyancy or power in plain bars.
- One button to rebuild the last design.

## Money

Passes in these games sell extra parts, stronger materials, fuel or engines, auto build, save slots and tools. `references/games.md` has prices. Keep every hazard passable with earned parts, and label random part crates with odds (`roblox-paid-random-items`).

## Common mistakes

- Physics owned by a client with rewards trusting its position.
- One broken block collapsing the whole craft with no reason shown.
- Unbounded thrusters that fling the model across the map.
- A course with a single correct design.
- Losing the blueprint on rejoin.

## Test before launch

- Send overlapping cells, huge tables, fractions and parts not owned.
- Launch twice quickly, reset mid-run and leave mid-run.
- Run eight large vehicles at once and watch the server heartbeat.
- Try the stupidest designs you can think of.

## Related skills

`roblox-building`, `roblox-physics-constraints`, `roblox-vehicles`, `roblox-network-ownership`, `roblox-placement-system`, `roblox-player-data`, `roblox-anti-cheat`

## Official docs

- [Mechanical constraints](https://create.roblox.com/docs/physics/mechanical-constraints)
- [Assemblies](https://create.roblox.com/docs/physics/assemblies)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
