# Board and card games: deeper design

## Rules as data

Write the game as state plus moves. No Instances belong in it, so the server, the bot and the tests all use the same module.

```luau
export type Piece = { owner: number, king: boolean }
export type Board = { [number]: Piece } -- squares 1 to 64, row by row
export type Step = { from: number, to: number, captured: number? }

local function movesFor(board: Board, square: number): { Step }
	local piece = board[square]
	local moves: { Step } = {}
	if not piece then
		return moves
	end
	local row, column = (square - 1) // 8, (square - 1) % 8
	local forward = if piece.owner == 1 then 1 else -1
	local rows: { number } = if piece.king then { 1, -1 } else { forward }
	for _, dr in rows do
		for _, dc in { 1, -1 } do
			local r, c = row + dr, column + dc
			if r >= 0 and r < 8 and c >= 0 and c < 8 then
				local to = r * 8 + c + 1
				local other = board[to]
				if not other then
					table.insert(moves, { from = square, to = to })
				elseif other.owner ~= piece.owner then
					local jr, jc = r + dr, c + dc
					local land = jr * 8 + jc + 1
					if jr >= 0 and jr < 8 and jc >= 0 and jc < 8 and not board[land] then
						table.insert(moves, { from = square, to = land, captured = to })
					end
				end
			end
		end
	end
	return moves
end

return { movesFor = movesFor }
```

This is checkers movement. A full ruleset adds forced captures, multiple jumps and promotion. Write down which variant you follow and show it in a rules panel, because players learned different house rules.

## A bot that is good enough

Start with a bot that picks a legal move by simple scores, then add one step of look ahead.

```luau
type Option = { score: number, index: number }

local function choose(scores: { number }, carelessness: number, rng: Random): number
	local options: { Option } = {}
	for index, score in scores do
		table.insert(options, { score = score + rng:NextNumber() * carelessness, index = index })
	end
	table.sort(options, function(a, b)
		return a.score > b.score
	end)
	return options[1].index
end

return { choose = choose }
```

Raise `carelessness` for easy opponents. Add a delay of one or two seconds so the move can be followed. Deep search must call `task.wait` now and then so it does not stall the server, and strong chess play is a serious project of its own.

## Calling games

Bingo and its cousins have no turns. The server shuffles the call order once, reveals one call at a time and checks claims against the calls made so far. Never accept a list of marked squares from the client; rebuild the marks from the card the server dealt. Decide in advance that claims arriving in the same call window share the win.

## Clocks, leaving and rejoining

- The server keeps each clock and subtracts time when the move arrives. Clients animate a copy.
- Hold a disconnected seat for 30 to 60 seconds in long games. Key it by `UserId`, not by the Player object.
- If the player may join another server, save the match to a memory store and offer to return them (`roblox-memory-stores`).
- Count repeated quitting and delay their next rated match.

## Ratings and fairness

Use one rating per time control. Start everyone in the middle, move more for surprising results, and move new players faster. Do not rate games between the same two accounts more than a few times a day. Outside help cannot be fully detected, so keep prizes modest.

## Content plan

Content here is mostly looks and ways to play: piece sets, table scenes, puzzles of the day, a tutorial per game, variants with one changed rule, and tournaments. A puzzle is cheap to add: a starting position and its correct line. Check each one with your own rules module.

## Progression and social play

- Track games, wins and streaks, and unlock a few sets through play alone.
- Offer a replay of the last game as a list of moves.
- Spectating is popular. Send watchers the public view only, and do not let them see any hand during the match.
- Use preset reactions beside normal chat, with a mute button per opponent.

Servers of 24 to 50 give a busy lobby at many tables. Cards and bingo can share one large room.

## Performance

- Pieces and cards should be moved by client tweens from short move messages.
- A board needs 64 squares and a few dozen pieces, so detail is affordable for your own table. Simplify distant tables.
- Stop updating interfaces for tables the player is not watching.

## Controls and accessibility

- Tap a piece, then tap a target. Dragging is optional, never required.
- Gamepad: a cursor that jumps between legal choices with the stick and confirms with A. Bumpers cycle cards.
- Give every suit or color a symbol as well.
- Offer large text, high contrast boards and a setting to slow animations.

## First three updates

1. Week 1: rule bugs, phone layout and bot difficulty.
2. Week 3: a daily puzzle or challenge and two sets.
3. Week 6: a scheduled tournament with brackets, or a second game at the tables.

## Checklist

- [ ] The rules module runs with no Studio objects.
- [ ] Hands and deck order never leave the server.
- [ ] A match can start within 30 seconds with nobody else online.
- [ ] The newest rule question is answered in the rules panel.
- [ ] Every board is playable with one thumb.
