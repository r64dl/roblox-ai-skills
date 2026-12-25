---
name: roblox-casual-puzzle
description: Build one-screen puzzles such as block fitting, one stroke paths, unscrewing, line drawing and minesweeper, with server-checked moves, level data, daily boards, hints and stars. Use for phone friendly puzzle games.
license: MIT
metadata:
  category: games-puzzle-story
---

# Casual puzzles

One screen, one rule, one finger. A player understands the goal before reading anything, fails a little, and sees why. The levels are the game, so most of your time goes into making and ordering them.

Invent your own theme and pieces. Well known puzzle products have protected names and looks.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Level formats, a path puzzle, difficulty and controls are in `references/design.md`.

## Core loop

1. See the board.
2. Make a move.
3. Get instant feedback: a snap, a clear, a shake.
4. Finish or get stuck.
5. Retry in one tap, or take the next board.

Early levels take 10 to 30 seconds. Later ones take one to three minutes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Block fitting | Space planning and clears | Drag feel and fair pieces |
| One stroke or path | A clean solution | Level design and undo |
| Unscrew or sort | Tidying layers | Readable stacking order |
| Draw to solve | Silly inventions | Stable physics |
| Logic grid | Pure deduction | Unique solutions and marking tools |
| Daily puzzle | A shared ritual | Same board for all, shareable result |

## Build order

1. One mechanic and ten hand-made boards. Watch three people play.
2. Undo and restart.
3. Server checking and saved progress.
4. Level select with stars.
5. Fifty more levels and a solver or checker script.
6. Daily board, hints, then themes.

## The key system

This is the block fitting rule on the server: it holds the board and the three offered pieces, validates each placement and clears full lines. The client sends only which piece and where.

```luau
-- ServerScriptService/BlockFit.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Shape = { { number } } -- {column, row} offsets
type Game = { board: { boolean }, offer: { number }, score: number, rng: Random }

local W = 8
local SHAPES: { Shape } = {
	{ { 0, 0 } },
	{ { 0, 0 }, { 1, 0 } },
	{ { 0, 0 }, { 0, 1 } },
	{ { 0, 0 }, { 1, 0 }, { 2, 0 } },
	{ { 0, 0 }, { 0, 1 }, { 1, 1 } },
	{ { 0, 0 }, { 1, 0 }, { 0, 1 }, { 1, 1 } },
}

local remote = Instance.new("RemoteEvent")
remote.Name = "BlockFit"
remote.Parent = ReplicatedStorage
local games: { [Player]: Game } = {}

local function fits(board: { boolean }, shape: Shape, column: number, row: number): boolean
	for _, cell in shape do
		local c, r = column + cell[1], row + cell[2]
		if c < 0 or c >= W or r < 0 or r >= W or board[r * W + c + 1] then
			return false
		end
	end
	return true
end

local function anyMove(state: Game): boolean
	for _, id in state.offer do
		for row = 0, W - 1 do
			for column = 0, W - 1 do
				if id > 0 and fits(state.board, SHAPES[id], column, row) then
					return true
				end
			end
		end
	end
	return false
end

local function clearLines(board: { boolean }): number
	local full: { { number } } = {}
	for line = 0, W - 1 do
		local across, down = {}, {}
		for step = 0, W - 1 do
			local a, d = line * W + step + 1, step * W + line + 1
			if board[a] then
				table.insert(across, a)
			end
			if board[d] then
				table.insert(down, d)
			end
		end
		for _, cells in { across, down } do
			if #cells == W then
				table.insert(full, cells)
			end
		end
	end
	for _, cells in full do
		for _, index in cells do
			board[index] = false
		end
	end
	return #full
end

local function deal(state: Game)
	for slot = 1, 3 do
		state.offer[slot] = state.rng:NextInteger(1, #SHAPES)
	end
end

local function send(player: Player, state: Game)
	remote:FireClient(player, state.board, state.offer, state.score, not anyMove(state))
end

local function newGame(player: Player)
	local state: Game = { board = table.create(W * W, false), offer = { 0, 0, 0 }, score = 0, rng = Random.new() }
	deal(state)
	games[player] = state
	send(player, state)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, slot: unknown, column: unknown, row: unknown)
	local state = games[player]
	if action == "New" then
		if not state or not anyMove(state) then
			newGame(player)
		end
		return
	end
	if action ~= "Place" or not state or typeof(slot) ~= "number" or typeof(column) ~= "number" or typeof(row) ~= "number" then
		return
	end
	local id = state.offer[slot]
	if not id or id == 0 or column % 1 ~= 0 or row % 1 ~= 0 or not fits(state.board, SHAPES[id], column, row) then
		return
	end
	for _, cell in SHAPES[id] do
		state.board[(row + cell[2]) * W + column + cell[1] + 1] = true
	end
	state.offer[slot] = 0
	local lines = clearLines(state.board)
	state.score += #SHAPES[id] + lines * lines * 10
	if state.offer[1] == 0 and state.offer[2] == 0 and state.offer[3] == 0 then
		deal(state)
	end
	send(player, state)
end)

Players.PlayerRemoving:Connect(function(player)
	games[player] = nil
end)
```

For a daily board, build the generator with `Random.new(dayNumber)` on the server, so everyone gets the same pieces. Full rows and columns are found before any are cleared, so a crossing clear counts both.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Board for block fitting | 8 by 8, 3 pieces offered |
| Levels at launch | 60 to 100 for fixed puzzles |
| New rule | Every 10 to 15 levels |
| Breather level | After each hard one |
| Hint offer | After 2 restarts or 60 s idle |
| Retry delay | Under 1 s |

## Map and interface

- The puzzle is a flat, large interface or a single lit table. Skip the long walk.
- Show level, undo, restart and hint. Put the shop behind one button.
- Animate clears and wins in under a second.

## Money

Passes seen on these games are hints, skips, unlock all, no ads, extra scissors or tools, themes and double rewards. `references/games.md` lists real prices. Give several free hints, and keep daily and ranked boards free of paid advantage.

## Common mistakes

- Levels that were never solved by their maker.
- No undo.
- A difficulty wall at level eight.
- Pieces too small for a finger.
- A leaderboard that accepts scores from the client.

## Test before launch

- Send placements off the board, on filled cells and with decimals.
- Run a solver or replay over every fixed level.
- Play on the smallest phone you have, in both orientations you allow.
- Check that the daily board matches on two servers.

## Related skills

`roblox-ui-layout`, `roblox-ui-animation`, `roblox-player-data`, `roblox-leaderboards`, `roblox-daily-rewards`, `roblox-merge-puzzle`

## Official docs

- [Input](https://create.roblox.com/docs/input)
- [Size modifiers and constraints](https://create.roblox.com/docs/ui/size-modifiers)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
