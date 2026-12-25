---
name: roblox-parkour
description: Build a parkour movement game with momentum, wall runs, vaults, slides, ledge grabs, timed routes and server checks. Use for city free running, first-person parkour, speedrun courses or parkour tag.
license: MIT
metadata:
  category: games-obby
---

# Parkour and movement games

In a parkour game, movement is the content. A route that takes a new player two minutes can take an expert thirty seconds, on the same buildings, with no upgrades at all. That gap is why people stay.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The client moves, route data and controls are in `references/design.md`.

## Core loop

1. Spot a line across the rooftops.
2. Run it, chaining moves to keep speed.
3. Break the chain and see exactly where.
4. Try again, or find a better line.
5. Post a time, unlock a move or a look, reach a new district.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Open city | Freedom and self-made lines | Consistent surfaces |
| Speedrun courses | Shaving seconds | Instant restart, ghosts |
| Spiral or stage climb | Steady progress | Checkpoints |
| Parkour tag | Escape and pursuit | Fair hit detection |
| First-person realism | Height and body feel | Camera comfort |

Avoid copying a known parkour game's city, moves list and look. Choose one signature move of your own.

## Build order

1. Sprint, jump buffer and coyote time in a gray yard.
2. Slide and vault. Then wall run. Then ledge grab.
3. A tutorial route that teaches each move by need.
4. Server-timed routes with gates.
5. A district with three lines of different difficulty.
6. Ghosts, unlocks and cosmetics.

## The key system

Movement must run on the client to feel instant, so the server cannot simulate it. What the server can own is the route: gates in order, a clock it started, and a speed budget that no honest run exceeds.

Put anchored parts `1`, `2`, `3` inside a folder per route in `workspace.Routes`. Part `1` is the start and the highest number is the finish.

```luau
-- ServerScriptService/Routes.server.luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

type Run = { route: string, gates: { BasePart }, next: number, started: number, last: Vector3, budget: number }

local MAX_SPEED = 55 -- studs/s, above the fastest honest chain
local BUDGET = 40 -- extra studs forgiven for lag bursts

local routes: { [string]: { BasePart } } = {}
for _, folder in workspace:WaitForChild("Routes"):GetChildren() do
	local gates: { BasePart } = {}
	while true do
		local gate = folder:FindFirstChild(tostring(#gates + 1))
		if not gate or not gate:IsA("BasePart") then
			break
		end
		table.insert(gates, gate)
	end
	if #gates >= 2 then
		routes[folder.Name] = gates
	end
end

local runs: { [Player]: Run } = {}

local function inside(gate: BasePart, point: Vector3): boolean
	local offset = gate.CFrame:PointToObjectSpace(point)
	local half = gate.Size / 2 + Vector3.new(2, 2, 2)
	return math.abs(offset.X) <= half.X and math.abs(offset.Y) <= half.Y and math.abs(offset.Z) <= half.Z
end

-- True if the straight line between two samples passes through the gate.
local function crossed(gate: BasePart, from: Vector3, to: Vector3): boolean
	local steps = math.max(math.ceil((to - from).Magnitude / 2), 1)
	for i = 0, steps do
		if inside(gate, from:Lerp(to, i / steps)) then
			return true
		end
	end
	return false
end

local function step(player: Player, dt: number)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		runs[player] = nil
		return
	end
	local here = root.Position
	local run = runs[player]
	if not run then
		for name, gates in routes do
			if inside(gates[1], here) then
				runs[player] = { route = name, gates = gates, next = 2, started = os.clock(), last = here, budget = BUDGET }
				player:SetAttribute("Route", name)
				return
			end
		end
		return
	end
	local moved = Vector3.new(here.X - run.last.X, 0, here.Z - run.last.Z).Magnitude -- falling is free
	run.budget = math.min(run.budget + MAX_SPEED * dt - moved, BUDGET)
	if run.budget < 0 then
		runs[player] = nil
		player:SetAttribute("Route", nil)
		return
	end
	if inside(run.gates[1], here) then
		run.next, run.started = 2, os.clock() -- still in the start box
	elseif crossed(run.gates[run.next], run.last, here) then
		run.next += 1
		if run.next > #run.gates then
			local took = os.clock() - run.started
			local key = "Best_" .. run.route
			local best = tonumber(player:GetAttribute(key))
			if not best or took < best then
				player:SetAttribute(key, math.floor(took * 1000) / 1000)
			end
			runs[player] = nil
			player:SetAttribute("Route", nil)
			return
		end
	end
	run.last = here
end

RunService.Heartbeat:Connect(function(dt)
	for _, player in Players:GetPlayers() do
		step(player, dt)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	runs[player] = nil
end)
```

The budget refills with time and empties with distance, so a lag spike passes while a long teleport does not. Times include network jitter, so do not treat tiny gaps between two players as meaningful.

## Starting numbers

Starting points to test, not standards.

| Thing | Start with |
| --- | --- |
| Run and sprint speed | 16 rising to 26 studs/s over 1 s |
| Coyote time and jump buffer | 0.1 to 0.15 s each |
| Wall run | 1.2 s, needs speed above 18 |
| Vault height | 2 to 5 studs |
| Slide | 0.8 s, gains speed downhill |
| First route | 30 to 60 s for a new player |

## Map and interface

- One color means one rule, such as pale edges you can grab.
- Every roof should offer at least two exits.
- A fall should cost little: stairs, pipes and bounce points lead back up.
- Keep the screen empty: speed, timer and a small move hint.

## Money

Sell style and comfort: trails, gloves, outfits, ghost colors, private servers, extra emotes. Some games in `references/games.md` sell coils, boards and gadgets. Keep anything that changes movement out of timed boards, or give it its own board.

## Common mistakes

- Moves that trigger only sometimes. Forgiving detection beats exact detection.
- Losing all momentum on a small bump.
- A city with no suggested line, so new players wander.
- Server-driven movement that feels late.
- Cosmetic effects that hide the landing.

## Test before launch

- Chain every move on touch and gamepad.
- Play at 30 frames per second and compare jump distance.
- Walk through a gate at high speed and confirm it counts.
- Skip a gate and teleport. Neither may record a time.
- Watch a beginner for ten minutes without helping.

## Related skills

`roblox-input`, `roblox-characters`, `roblox-camera`, `roblox-animation`, `roblox-level-design`, `roblox-anti-cheat`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Input Action System](https://create.roblox.com/docs/input/input-action-system)
