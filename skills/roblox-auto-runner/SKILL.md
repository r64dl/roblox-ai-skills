---
name: roblox-auto-runner
description: Build an auto runner or rhythm dash game with constant forward speed, one-button jumps, beat-synced levels, instant retry and verified finishes. Use for music platformers, lane runners and endless runners.
license: MIT
metadata:
  category: games-obby
---

# Auto runners and rhythm dash

The game runs forward for you. The player only decides when to jump, switch lane or slide. Because there is so little to control, every mistake is clearly the player's, and that is why "one more try" works.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Level data, the music grid and controls are in `references/design.md`.

## Core loop

1. Start instantly, with music.
2. Read the next obstacle, then act on the beat.
3. Crash, and restart in under one second.
4. See how far you got as a percentage.
5. Finish, earn a star and a cosmetic, then pick a harder level.

A level lasts 45 to 90 seconds. Attempts early in a hard level last five seconds, which is fine only if retry is instant.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Beat levels | Mastering one song | Timing precision and music sync |
| Lane runner | Dodging in three lanes | Readability and swipe input |
| Endless runner | Beating a distance | Fair random chunks |
| Versus race | Same course, side by side | Fairness across network delay |
| Level builder | Making and sharing runs | Editor, moderation and verification |

Use your own shapes, names and music. A well known runner is someone else's property, and songs need a license. Read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines) and use audio you have rights to.

## Build order

1. A cube that moves at constant speed and jumps. Tune the arc until it feels perfect.
2. Spikes, blocks and instant retry.
3. One 45-second level placed on a beat grid.
4. Server run validation and saved best percentage (`roblox-player-data`).
5. Three more levels with one new mechanic each.
6. Cosmetics, practice mode, then leaderboards (`roblox-leaderboards`).

## The key system

Constant speed gives the server a strong check: at any moment it knows where an honest runner can be. The client moves its own character for zero-delay jumps. The server owns the clock, rejects anyone ahead of schedule and accepts a finish only near the exact time the level takes.

Each level is a folder in `workspace.Levels` with a `Start` part facing down the course and attributes `Speed` and `Length`.

```luau
-- ServerScriptService/Runs.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

type Run = { level: string, startedAt: number, start: CFrame, speed: number, length: number }

local COUNTDOWN, AHEAD_SLACK, TIME_SLACK = 1, 8, 0.6

local remote = Instance.new("RemoteEvent")
remote.Name = "Run"
remote.Parent = ReplicatedStorage

local runs: { [Player]: Run } = {}
local lastStart: { [Player]: number } = {}
local levels = workspace:WaitForChild("Levels")

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function stop(player: Player, reason: string, percent: number)
	runs[player] = nil
	remote:FireClient(player, "Ended", reason, math.floor(percent))
end

local function progress(run: Run, root: BasePart): number
	return run.start:PointToObjectSpace(root.Position).Z * -1 -- studs along the start's look direction
end

local function begin(player: Player, name: string)
	local now = os.clock()
	if now - (lastStart[player] or 0) < 0.5 then
		return
	end
	local level = levels:FindFirstChild(name)
	local start = level and level:FindFirstChild("Start")
	local root = rootOf(player)
	if not level or not start or not start:IsA("BasePart") or not root then
		return
	end
	local speed = tonumber(level:GetAttribute("Speed")) or 0
	local length = tonumber(level:GetAttribute("Length")) or 0
	if speed <= 0 or length <= 0 then
		return
	end
	lastStart[player] = now
	root.AssemblyLinearVelocity = Vector3.zero
	root.CFrame = start.CFrame + Vector3.new(0, 3, 0)
	runs[player] = { level = name, startedAt = now + COUNTDOWN, start = start.CFrame, speed = speed, length = length }
	remote:FireClient(player, "Go", name, COUNTDOWN, speed)
end

local function finish(player: Player, run: Run, root: BasePart)
	local took = os.clock() - run.startedAt
	local expected = run.length / run.speed
	local ping = math.min(player:GetNetworkPing(), 0.5)
	if progress(run, root) < run.length - AHEAD_SLACK or math.abs(took - expected) > TIME_SLACK + ping then
		stop(player, "Rejected", 0)
		return
	end
	local key = "Cleared_" .. run.level
	player:SetAttribute(key, (tonumber(player:GetAttribute(key)) or 0) + 1)
	stop(player, "Finished", 100)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, name: unknown)
	local run = runs[player]
	local root = rootOf(player)
	if action == "Start" and typeof(name) == "string" and #name <= 40 then
		begin(player, name)
	elseif action == "Finish" and run and root then
		finish(player, run, root)
	elseif action == "Crash" and run and root then
		stop(player, "Crashed", math.clamp(progress(run, root) / run.length * 100, 0, 99))
	end
end)

RunService.Heartbeat:Connect(function()
	for player, run in runs do
		local root = rootOf(player)
		local elapsed = os.clock() - run.startedAt
		if not root then
			runs[player] = nil
		elseif progress(run, root) > math.max(elapsed, 0) * run.speed + AHEAD_SLACK then
			stop(player, "Rejected", 0)
		elseif elapsed > run.length / run.speed + 5 then
			stop(player, "TimedOut", 0)
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	runs[player] = nil
	lastStart[player] = nil
end)
```

This stops speed hacks and instant finishes. It does not stop a client that ignores spikes while keeping pace. For ranked boards, also send jump times and compare them with where obstacles sit, or replay suspicious runs (`roblox-anti-cheat`).

## Starting numbers

Test each of these with your own jump arc.

| Thing | Start with |
| --- | --- |
| Forward speed | 30 studs/s, then 38 for hard parts |
| Jump air time | About one beat (0.47 s at 128 BPM) |
| Gap between actions | At least one beat early, half a beat late |
| Retry delay | Under 1 s |
| Input buffer | 0.1 s before landing |
| First level length | 30 to 45 s |

## Map and interface

- Keep a side camera or a low chase camera that never turns on its own (`roblox-camera`).
- Hazards share one sharp shape and color. Safe blocks are flat and calm.
- Show only percentage, attempt count and a pause button.
- Show the next two seconds of track. Less is unfair, far more is boring.
- Put a marker at your best distance so there is something to pass.

## Money

Runners sell looks and practice: trails, cube skins, death effects, a practice mode extra, custom colors and editor slots. Some games in `references/games.md` sell assists such as noclip. If you do, keep assisted runs off every leaderboard and label them. A revive in an endless runner can be a developer product, limited to once per run (`roblox-developer-products`).

## Common mistakes

- Using default walk movement, so turning or stopping breaks the rhythm.
- Jump arcs that change with frame rate.
- Starting music late. Load it before the countdown.
- Random obstacle chunks that can form an impossible pair.
- Spectacle that hides spikes.

## Test before launch

- Clear every level on a low-end phone and with 200 ms of added delay.
- Fire Finish at the start line. It must be rejected.
- Change level speed and confirm the music still lines up.
- Restart fifty times fast and check that nothing stacks.
- Lock the frame rate at 30 and confirm jumps reach the same height.

## Related skills

`roblox-obby`, `roblox-audio`, `roblox-input`, `roblox-camera`, `roblox-leaderboards`, `roblox-anti-cheat`

## Official docs

- [Input Action System](https://create.roblox.com/docs/input/input-action-system)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
