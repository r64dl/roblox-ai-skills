---
name: roblox-rhythm
description: Build a rhythm game with note charts timed to the song, timing windows, combo scoring, latency calibration, a synced multiplayer start and server-checked results. Use for falling note lanes, tap tiles, note battles and slicing games.
license: MIT
metadata:
  category: games-media-social
---

# Rhythm games

A rhythm game is a promise that the screen and the ears agree. If a note feels early or late, nothing else matters. Build timing first, content second and decoration last.

`references/games.md` shows real games of this kind. `references/design.md` covers charts, calibration, music rights, battles, controls and updates.

Use music you made or have permission to use, and draw your own characters and note skins. Several popular games imitate other rhythm titles. Do not copy their songs, art or charts.

## Core loop

1. Choose a song and difficulty.
2. A short countdown.
3. Hit notes as they reach the line.
4. See each judgment and the combo.
5. Get a grade, accuracy and a new best.
6. Retry at once, or try a harder chart.

Songs of 60 to 120 seconds suit short sessions, and retry should take one press.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Lane keys | Precision and mastery | Timing and charts |
| Tap tiles | Instant phone play | Touch response |
| Note battle | Performing against someone | Sync and spectacle |
| Cursor or slice | Body movement and aim | Readability |
| Rhythm mini-game inside another game | A fresh action | Short, forgiving charts |

## Build order

1. One song, one lane, a metronome chart. Tap it until it feels exact.
2. Timing windows, combo and results.
3. Calibration offset.
4. Four lanes and a real chart.
5. Saved bests (`roblox-player-data`) and server checks.
6. A second and tenth song, using a chart tool you build.
7. Battles.

## The key system

Judge on the player's device, against the song's own clock, so delay does not punish them. The client reports when each note was hit. The server keeps the chart, checks that reports are in order and arrive when they could be true, and computes the score itself.

```luau
-- ServerScriptService/Rhythm.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Run = { song: string, startAt: number, nextNote: number, score: number, combo: number, best: number }

local CHARTS: { [string]: { number } } = {
	Practice = { 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.25, 5.5, 6 },
}
local PERFECT, GOOD = 0.05, 0.12
local EARLY_SLACK, LATE_SLACK, COUNTDOWN = 0.15, 1.5, 3

local remote = Instance.new("RemoteEvent")
remote.Name = "Rhythm"
remote.Parent = ReplicatedStorage
local runs: { [Player]: Run } = {}

local function finish(player: Player, run: Run)
	if runs[player] ~= run then
		return
	end
	runs[player] = nil
	local notes = #CHARTS[run.song]
	local accuracy = run.score / (notes * 300)
	remote:FireClient(player, "Result", run.score, run.best, accuracy)
end

local function start(player: Player, song: string)
	local chart = CHARTS[song]
	if not chart or runs[player] then
		return
	end
	local run: Run = {
		song = song,
		startAt = workspace:GetServerTimeNow() + COUNTDOWN,
		nextNote = 1,
		score = 0,
		combo = 0,
		best = 0,
	}
	runs[player] = run
	remote:FireClient(player, "Start", song, run.startAt, chart)
	task.delay(COUNTDOWN + chart[#chart] + LATE_SLACK, finish, player, run)
end

local function hit(player: Player, index: number, offset: number)
	local run = runs[player]
	if not run then
		return
	end
	local chart = CHARTS[run.song]
	if index % 1 ~= 0 or index < run.nextNote or index > #chart then
		return
	end
	if math.abs(offset) > GOOD then
		return
	end
	local songTime = workspace:GetServerTimeNow() - run.startAt
	local claimed = chart[index] + offset
	if songTime < claimed - EARLY_SLACK or songTime > claimed + LATE_SLACK then
		return
	end
	if index > run.nextNote then
		run.combo = 0 -- skipped notes are misses
	end
	run.nextNote = index + 1
	run.combo += 1
	run.best = math.max(run.best, run.combo)
	run.score += if math.abs(offset) <= PERFECT then 300 else 100
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, a: unknown, b: unknown)
	if action == "Play" and typeof(a) == "string" then
		start(player, a)
	elseif action == "Hit" and typeof(a) == "number" and typeof(b) == "number" and a == a and b == b then
		hit(player, a, b)
	elseif action == "Quit" then
		runs[player] = nil
	end
end)

Players.PlayerRemoving:Connect(function(player)
	runs[player] = nil
end)
```

On the client, start the `Sound` when `workspace:GetServerTimeNow()` reaches `startAt`, then use `TimePosition` minus the calibration offset as song time. Position notes from that value every frame, never by adding up frame times or tweening. If the notes stutter, check how evenly `TimePosition` advances on that device, run a local clock between readings and correct it gently.

A modified client can still report perfect offsets. The checks stop instant and impossible scores, not a good bot, so treat leaderboards with care and keep rewards per song limited.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Perfect window | 50 ms each way |
| Good window | 120 ms, wider on easy |
| Note travel time | 1.2 s, player adjustable |
| Easy chart | 1 to 2 notes per second |
| Hard chart | 5 or more |
| Launch songs | 8 to 12, three difficulties each |

## Map and interface

- Keep the note field calm, dark and high contrast.
- Put judgment text near the line, not over incoming notes.
- A lobby with stages or booths gives a social frame.
- Show best score and grade on the song list.

## Money

Games checked here sell song packs, note skins, emotes and animations, double points, VIP, practice tools and chart or level editors. Keep a generous free song list. Never widen timing windows for money. Song packs must contain music you may sell access to.

## Common mistakes

- Using songs you have no right to.
- Judging on the server, which adds each player's delay to their timing.
- No offset setting, so wireless headphones ruin the game.
- Charts that do not follow the music.
- A slow menu between retries.

## Test before launch

- Play with calibration at both extremes and with a slow frame rate.
- Pause the app mid song and return.
- Send hits for future notes, repeated notes and invented songs.
- Have a phone player finish an easy chart with two thumbs.

## Related skills

`roblox-audio`, `roblox-ui-design`, `roblox-input`, `roblox-player-data`, `roblox-secure-remotes`, `roblox-leaderboards`

## Official docs

- [Audio assets](https://create.roblox.com/docs/audio/assets)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Sound](https://create.roblox.com/docs/reference/engine/classes/Sound)
