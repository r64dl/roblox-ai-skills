---
name: roblox-escape-obby
description: Build an escape-the-villain obby with a chasing character, fair catches, checkpoints, themed stages and co-op moments. Use for prison runs, spooky house escapes or any run-from-someone obstacle course.
license: MIT
metadata:
  category: games-obby
---

# Escape the villain obbies

An escape obby is an ordinary obstacle course with a reason to hurry. The villain gives every jump a story, a direction and a little fear. Players should laugh when caught, then want to try again at once.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The stage data, content plan and controls are in `references/design.md`.

## Core loop

1. Meet the villain in a ten-second setup: who they are, and why you must leave.
2. Run a short room with one new obstacle.
3. Hear the villain getting closer, or see their shadow.
4. Reach a safe checkpoint and breathe.
5. Get a twist: a new room theme, a lever, a hiding spot.
6. Finish with a showdown where the villain loses in a silly way.

A first full run should take 6 to 15 minutes. Short runs get replayed with friends.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Linear escape | A story told room by room | Set pieces and the ending |
| Constant chase | Someone always behind you | Chase pacing and fairness |
| Patrol and hide | Sneaking past a guard | Clear sight cones and hiding spots |
| Two-player escape | Needing a friend | Buttons, doors and a solo fallback |
| Maze with collectibles | Finding pieces while hunted | Landmarks and sound direction |

Design your own villain. Do not borrow a film, game or toy character, even in disguise. See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Build order

1. Ten gray-box stages with checkpoints (`roblox-obby`). Is it fun with no villain?
2. The chase on a path, drawn as a red block.
3. The villain model, voice lines, footsteps and catch moment.
4. Intro and ending scenes (`roblox-cutscenes`).
5. Saved stage and best time (`roblox-player-data`).
6. Secrets, a second villain ending and cosmetics.

## The key system

Each player has their own chaser, stored on the server as one number: how far along the escape path it has reached. No server model has to move. The client reads that number and draws the villain there, so twelve players can be chased at different rooms at once.

Put parts named `1`, `2`, `3` and so on in `workspace.EscapePath`, running through the middle of the course. Set the attribute `Checkpoint` on the ones that are safe.

```luau
-- ServerScriptService/Chase.server.luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

type Node = { position: Vector3, along: number, checkpoint: boolean }
type Runner = { segment: number, along: number, chaser: number, safe: number, pauseUntil: number }

local BASE_SPEED, MAX_SPEED, HEAD_START, CATCH_GAP = 11, 19, 30, 3
local RUN_LIMIT = 30 -- fastest believable progress, studs per second

local folder = workspace:WaitForChild("EscapePath")
local path: { Node } = {}
local index = 1
while true do
	local part = folder:FindFirstChild(tostring(index))
	if not part or not part:IsA("BasePart") then
		break
	end
	local last = path[index - 1]
	local along = if last then last.along + (part.Position - last.position).Magnitude else 0
	path[index] = { position = part.Position, along = along, checkpoint = part:GetAttribute("Checkpoint") == true }
	index += 1
end
assert(#path >= 2, "EscapePath needs at least two numbered parts")

local runners: { [Player]: Runner } = {}

-- Search only nearby segments, so a course that loops over itself cannot skip ahead.
local function project(position: Vector3, around: number): (number, number)
	local bestGap, bestAlong, bestSegment = math.huge, 0, around
	for i = math.max(around - 1, 1), math.min(around + 2, #path - 1) do
		local a, b = path[i], path[i + 1]
		local ab = b.position - a.position
		local t = math.clamp((position - a.position):Dot(ab) / math.max(ab:Dot(ab), 0.001), 0, 1)
		local gap = (a.position + ab * t - position).Magnitude
		if gap < bestGap then
			bestGap, bestAlong, bestSegment = gap, a.along + ab.Magnitude * t, i
		end
	end
	return bestAlong, bestSegment
end

local function sendBack(player: Player, runner: Runner, root: BasePart)
	local node = path[runner.safe]
	root.AssemblyLinearVelocity = Vector3.zero
	root.CFrame = CFrame.new(node.position + Vector3.new(0, 4, 0))
	runner.segment = math.min(runner.safe, #path - 1)
	runner.along = node.along
	runner.chaser = node.along - HEAD_START
	runner.pauseUntil = os.clock() + 2.5
	player:SetAttribute("Caught", (tonumber(player:GetAttribute("Caught")) or 0) + 1)
end

local function step(player: Player, dt: number)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not root or not root:IsA("BasePart") or not humanoid or humanoid.Health <= 0 then
		return
	end
	local runner = runners[player]
	if not runner then
		runner = { segment = 1, along = 0, chaser = -HEAD_START, safe = 1, pauseUntil = os.clock() + 5 }
		runners[player] = runner
	end
	local along, segment = project(root.Position, runner.segment)
	if along <= runner.along + RUN_LIMIT * math.max(dt, 0.25) then
		runner.along, runner.segment = along, segment
	end
	for i = runner.safe + 1, #path do
		if path[i].along > runner.along + 2 then
			break
		end
		if path[i].checkpoint then
			runner.safe = i
		end
	end
	if os.clock() >= runner.pauseUntil then
		local gap = runner.along - runner.chaser
		-- Far behind, the villain hurries. Close up, it slows so skill can win.
		local speed = math.clamp(BASE_SPEED + (gap - 25) * 0.15, BASE_SPEED, MAX_SPEED)
		runner.chaser = math.min(runner.chaser + speed * dt, path[#path].along)
		if gap <= CATCH_GAP and runner.along < path[#path].along - 5 then
			sendBack(player, runner, root)
		end
	end
	player:SetAttribute("ChaserAlong", runner.chaser)
end

RunService.Heartbeat:Connect(function(dt)
	for _, player in Players:GetPlayers() do
		step(player, dt)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	runners[player] = nil
end)
```

The progress limit stops a teleporting cheater from moving their record far ahead. It is not a full speed check, so verify the finish separately (`roblox-anti-cheat`). Falls and resets should also use the saved checkpoint.

## Starting numbers

Treat these as first guesses and tune them by watching players.

| Thing | Start with |
| --- | --- |
| Chaser speed | 70% of default walk speed, rising to about 120% when far behind |
| Head start after a catch | 30 studs and 2.5 s frozen |
| Checkpoint spacing | Every 20 to 40 s of play |
| Stages in version one | 20 to 30 |
| Jumps in a chase room | Easier than in a calm room |
| Catches per first run | 2 to 5 is exciting, 15 is too many |

## Map and interface

- Make the way forward obvious with light, arrows and a single doorway.
- Never put a camera-hiding wall between the player and their next jump.
- Show a small distance meter for the villain, with a sound that speeds up as it closes.
- Give each section one color and one landmark, so players can say where they got stuck.
- Keep jump scares mild and announce them on the game page.

## Money

This genre mostly sells tools that change how you move or fight back: speed and jump items, a flying ride, a harmless stunner, double coins, villain morphs and a stage skip as a developer product (`roblox-developer-products`). `references/games.md` shows real prices. Keep every stage beatable without them, and never make the villain faster to push a sale. Items that stun the villain must not ruin the chase for others, which per-player chasers make easy.

## Common mistakes

- One shared villain that waits at spawn and catches new joiners forever.
- Touched events on a moving model, so catches happen through walls or not at all.
- A chase during a precise jumping puzzle.
- Sending players back several minutes.
- A story that ends at a gray wall. The ending is why people recommend it.

## Test before launch

- Stand still: the villain should arrive, catch once, and give you time to recover.
- Reset, fall and rejoin at every checkpoint.
- Run with two players far apart. Each should see only their own chaser.
- Play with sound off and on a small phone.
- Read `Caught` counts per stage and fix the worst two rooms.

## Related skills

`roblox-obby`, `roblox-enemy-ai`, `roblox-cutscenes`, `roblox-horror`, `roblox-content-policy`, `roblox-player-data`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
