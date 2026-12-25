---
name: roblox-table-duels
description: Build seated table duels and pressure minigames with fair turns, hidden information the server protects, turn timers, clean forfeits and rematches. Use for bluffing, risk and take-a-turn games for 2 to 4.
license: MIT
metadata:
  category: games-party
---

# Table duels

Two to four people sit down, face each other and take turns at something that can go wrong. The fun is in the pause before a choice and in watching the other person's face react to it. The rules should fit in one sentence.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, more table games and controls are in `references/design.md`.

## Core loop

1. Sit at a free table. The match starts when the seats fill.
2. A clear marker shows whose turn it is.
3. Choose: pick, pour, pull, press or place.
4. A held beat, then the reveal for everyone at the table.
5. Repeat until one player is out or the goal is reached.
6. Rematch with one tap, or stand up.

A match of 45 to 120 seconds lets a player say "one more".

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Hidden trap | Picking and dreading | Reveal timing, honest randomness |
| Bluffing | Fooling a friend | Private information that stays private |
| Steady hand | A tower or glass that might tip | A rule the server can judge |
| Speed duel | Answering first | Latency fairness |
| Craft contest | Comparing two creations | A score players agree with |

Start with one table game that is good twenty times in a row. A hall of weak games keeps nobody.

## Build order

1. Two seats, one rule, a turn marker, server state. Play it with a friend.
2. Turn timer, forfeit on leave, rematch.
3. The reveal: camera, sound and a short character reaction.
4. Several tables running at once from the same code.
5. Wins and streaks (`roblox-player-data`), then table skins.
6. A computer opponent for quiet servers, then a second rule set.

## The key system

One server object per table. The bad berry's position exists only on the server, so no client can read it. Each table needs a Model with two `Seat` parts.

```luau
-- ServerScriptService/BerryTable.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Table = { seats: { Seat }, players: { Player }, turn: number, turnId: number, left: { [number]: boolean }, bad: number, live: boolean }

local BERRIES, TURN_TIME, REVEAL_TIME = 9, 12, 1.5
local rng = Random.new()
local remote = Instance.new("RemoteEvent")
remote.Name = "BerryTable"
remote.Parent = ReplicatedStorage

local tableOf: { [Player]: Table } = {}

local function tell(t: Table, ...: any)
	for _, player in t.players do
		remote:FireClient(player, ...)
	end
end

local function finish(t: Table, loser: Player)
	if not t.live then
		return
	end
	t.live = false
	for _, player in t.players do
		tableOf[player] = nil
		if player ~= loser and player.Parent then
			player:SetAttribute("Wins", (tonumber(player:GetAttribute("Wins")) or 0) + 1)
		end
	end
	tell(t, "Over", loser.UserId, t.bad)
	task.delay(4, function()
		for _, seat in t.seats do
			local occupant = seat.Occupant
			local weld = seat:FindFirstChild("SeatWeld")
			if occupant and weld then
				weld:Destroy() -- stands the player so the table frees up
				occupant.Jump = true
			end
		end
		table.clear(t.players)
	end)
end

local pick: (t: Table, index: number) -> ()

local function nextTurn(t: Table)
	if not t.live then
		return
	end
	t.turnId += 1
	local id = t.turnId
	tell(t, "Turn", t.players[t.turn].UserId, TURN_TIME)
	task.delay(TURN_TIME, function()
		if t.live and t.turnId == id then
			local open: { number } = {}
			for index = 1, BERRIES do
				if t.left[index] then
					table.insert(open, index)
				end
			end
			pick(t, open[rng:NextInteger(1, #open)])
		end
	end)
end

function pick(t: Table, index: number)
	t.left[index] = nil
	t.turnId += 1 -- closes the turn, so a second pick is refused
	local chooser = t.players[t.turn]
	local turnId = t.turnId
	tell(t, "Picked", chooser.UserId, index)
	task.delay(REVEAL_TIME, function()
		if not t.live or t.turnId ~= turnId then
			return
		end
		if index == t.bad then
			finish(t, chooser)
		else
			t.turn = t.turn % #t.players + 1
			nextTurn(t)
		end
	end)
end

local function tryStart(t: Table)
	if #t.players > 0 then
		return
	end
	local found: { Player } = {}
	for _, seat in t.seats do
		local occupant = seat.Occupant
		local character = occupant and occupant.Parent
		local player = if character and character:IsA("Model") then Players:GetPlayerFromCharacter(character) else nil
		if not player or tableOf[player] then
			return
		end
		table.insert(found, player)
	end
	t.players, t.turn, t.bad, t.live = found, rng:NextInteger(1, #found), rng:NextInteger(1, BERRIES), true
	for index = 1, BERRIES do
		t.left[index] = true
	end
	for _, player in found do
		tableOf[player] = t
	end
	tell(t, "Start", BERRIES)
	nextTurn(t)
end

for _, model in workspace:WaitForChild("Tables"):GetChildren() do
	local t: Table = { seats = {}, players = {}, turn = 1, turnId = 0, left = {}, bad = 0, live = false }
	for _, child in model:GetChildren() do
		if child:IsA("Seat") then
			table.insert(t.seats, child)
		end
	end
	for _, seat in t.seats do
		seat:GetPropertyChangedSignal("Occupant"):Connect(function()
			if t.live and not seat.Occupant then
				for index, other in t.seats do
					local player = t.players[index]
					if other == seat and player then
						finish(t, player)
					end
				end
			else
				tryStart(t)
			end
		end)
	end
end

remote.OnServerEvent:Connect(function(player: Player, index: unknown)
	local t = tableOf[player]
	if t and t.live and t.players[t.turn] == player and typeof(index) == "number" and t.left[index] then
		pick(t, index)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	local t = tableOf[player]
	if t then
		finish(t, player)
	end
end)
```

Players are listed in seat order, which is how a vacated seat finds its owner. A jump out of the chair counts as a forfeit, so disable jumping while seated if that happens by accident.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Turn timer | 10 to 15 s |
| Reveal pause | 1 to 2 s, longer on the last choice |
| Choices at the start | 7 to 12 |
| Tables per server | Half the server size divided by seats |
| Countdown before start | 3 s |
| Win streak reward | Cosmetic at 3, 5 and 10 |

## Map and interface

- Put empty tables near spawn and label each with its game and open seats.
- Lock the camera to a gentle table view with the opponent's face in frame.
- Show turn, timer and the choices. Hide shop buttons during a match.
- Let bystanders watch the board, but never send them hidden information.

## Money

Passes seen on these games are doubled coins and streaks, win effects, extra answer time, free hints, peeking tools and larger item bags. `references/games.md` lists real prices. Sell chair and table skins, win effects and emotes. A paid peek, hint or extra item inside a duel decides matches with money, so leave it out. Never let players bet Robux or anything bought with Robux on a match.

## Common mistakes

- Telling clients where the trap is so the animation is ready early.
- No turn timer, so one idle player freezes the table.
- A forfeit that awards a win to two friends who trade it all day. Cap rewards per opponent.
- A long sit, wait and start sequence for a ten second match.
- Odds that are secretly adjusted. Pick once and keep it.

## Test before launch

- Stand up, reset and leave on every turn and during the reveal.
- Fire a pick out of turn, twice, or with a taken or decimal index.
- Fill every table at once.
- Play with 200 ms of delay: does the timer feel fair?

## Related skills

`roblox-round-system`, `roblox-player-data`, `roblox-secure-remotes`, `roblox-camera`, `roblox-teleport-matchmaking`, `roblox-content-policy`, `roblox-board-card-games`

## Official docs

- [Seat](https://create.roblox.com/docs/reference/engine/classes/Seat)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
