---
name: roblox-idol-career
description: Build a fame career game where players audition, train, debut, perform and grow an audience as a singer, actor or video creator. Use for trainee stories, group labels or channel tycoons.
license: MIT
metadata:
  category: games-media-social
---

# Idol and fame careers

A fame game sells a climb: from nobody in a practice room to a name the whole server recognizes. The player needs to feel that a good performance caused the applause, not only a waiting timer.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Career data and content planning are in `references/design.md`.

Design your own groups, songs, companies and stars. Real performers, their names, faces and music belong to them, and using them risks removal. Read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Core loop

1. Audition: a short routine that anyone can pass on a second try.
2. Train: practice dance, voice or charm, each with its own small game.
3. Debut: pick a look, a stage name from safe choices or filtered text, and a first song.
4. Perform: skill and training together set the score.
5. Grow: the score earns fans, fans unlock bigger venues, and venues demand better routines.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Trainee story | Becoming someone | Audition, teachers, debut scene |
| Label manager | Building a group of characters | Recruit choices and schedules |
| Creator tycoon | Watching the counter climb | Upload loop and studio upgrades |
| Acting career | Landing bigger roles | Varied scenes and co-stars |
| Fan shop | Collecting and running a store | Cards, binder and customers |

## Build order

1. One practice room, one routine, server scoring.
2. A stage with an audience that reacts to the score.
3. Stats, fans and saving (`roblox-player-data`).
4. Outfits (`roblox-avatar-appearance`) and a debut cutscene (`roblox-cutscenes`).
5. Groups of players performing one routine together.
6. Weekly shows and a chart (`roblox-leaderboards`).

## The key system

The routine lives on the server. The client gets the start time, plays the music and arrows, and sends each press. The server decides how close it was, scores each beat once and pays at the end.

```luau
-- ServerScriptService/Performance.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Beat = { at: number, pose: number }
type Run = { startedAt: number, beats: { Beat }, used: { [number]: boolean }, points: number, presses: number }

local PERFECT, GOOD = 0.12, 0.25
local LAG_ALLOWANCE = 0.2 -- presses arrive late, so shift them back by at most this

local remote = Instance.new("RemoteEvent")
remote.Name = "Performance"
remote.Parent = ReplicatedStorage

local runs: { [Player]: Run } = {}
local rng = Random.new()

local function buildRoutine(length: number, spacing: number): { Beat }
	local beats: { Beat } = {}
	for i = 1, length do
		table.insert(beats, { at = 2 + (i - 1) * spacing, pose = rng:NextInteger(1, 4) })
	end
	return beats
end

local function finish(player: Player, run: Run)
	if runs[player] ~= run then
		return
	end
	runs[player] = nil
	-- extra presses cost points, so mashing does not work
	local spam = math.max(0, run.presses - #run.beats)
	local ratio = math.clamp((run.points - spam) / (#run.beats * 2), 0, 1)
	local training = math.clamp(tonumber(player:GetAttribute("Training")) or 0, 0, 100)
	local fans = math.floor(ratio * (50 + training))
	player:SetAttribute("Fans", (tonumber(player:GetAttribute("Fans")) or 0) + fans)
	remote:FireClient(player, "Result", math.floor(ratio * 100), fans)
end

local function startRoutine(player: Player)
	if runs[player] then
		return
	end
	local run: Run = {
		startedAt = workspace:GetServerTimeNow(),
		beats = buildRoutine(16, 0.8),
		used = {},
		points = 0,
		presses = 0,
	}
	runs[player] = run
	remote:FireClient(player, "Start", run.startedAt, run.beats)
	task.delay(run.beats[#run.beats].at + 1.5, finish, player, run)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, pose: unknown, sentAt: unknown)
	if action == "Start" then
		startRoutine(player)
		return
	end
	local run = runs[player]
	if action ~= "Press" or not run or typeof(pose) ~= "number" or typeof(sentAt) ~= "number" then
		return
	end
	if sentAt ~= sentAt then
		return
	end
	run.presses += 1
	local now = workspace:GetServerTimeNow()
	local pressedAt = math.clamp(sentAt, now - LAG_ALLOWANCE, now) - run.startedAt
	for index, beat in run.beats do
		local off = math.abs(pressedAt - beat.at)
		if not run.used[index] and beat.pose == pose and off <= GOOD then
			run.used[index] = true
			run.points += if off <= PERFECT then 2 else 1
			return
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	runs[player] = nil
end)
```

A script can still press perfectly, so keep routine rewards capped per hour and do not rank valuable prizes on score alone.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Audition length | 20 to 30 s |
| Beats in an early routine | 16, spaced 0.8 s |
| Perfect and good windows | 0.12 s and 0.25 s |
| Pass mark for debut | 50 percent |
| First debut | Within 10 minutes of joining |
| Training gain per session | 2 to 5 points of 100 |
| Server size | 20 to 35 |

## Map and interface

- Dorm, practice room, studio and stage, each visible from the previous one.
- A career board shows the next goal and the exact requirement.
- Put arrows low and central, clear of thumbs. Show judgment words near the avatar.
- Show fan count as the headline number, with a small gain after each show.
- Audience signs and lights grow with venue size.

## Money

Passes seen here include lightsticks and extra backup dancers, plus speed or luck boosts in the collecting versions. Good items are stage effects, outfits, camera angles, extra routine slots and a custom dressing room. Do not sell the debut itself or score multipliers that decide charts. Card packs bought with Robux, directly or through bought coins, are paid random items, so follow `roblox-paid-random-items` and show the odds.

## Common mistakes

- Training that is only standing in a circle while a bar fills.
- Debut locked behind hours, so most players never see the stage.
- Using real stars or songs.
- Free typed stage names or bios shown without filtering (`roblox-text-filtering`).
- Plots about weight, looks ratings or harsh judges. Keep the story kind.
- Mechanics that pair players romantically.

## Test before launch

- Send presses with old, future and nonsense times.
- Mash all four buttons and confirm a low score.
- Play a routine with 250 ms of delay and on a touch screen.
- Leave mid-show and rejoin.
- Time the path from join to first applause.

## Related skills

`roblox-player-data`, `roblox-leaderboards`, `roblox-animation`, `roblox-audio`, `roblox-cutscenes`, `roblox-text-filtering`, `roblox-content-policy`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
