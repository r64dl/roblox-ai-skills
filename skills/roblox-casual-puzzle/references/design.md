# Casual puzzles: deeper design

## Level format

Store levels as short text, one string per row. You can read them, edit them and diff them.

```luau
export type Level = { id: string, rows: { string }, par: number }

local LEVELS: { Level } = {
	{ id = "p1", rows = { "S..", "...", "..." }, par = 8 },
	{ id = "p2", rows = { "S..#", "....", "#..." }, par = 9 },
}
return LEVELS
```

Keep a stable `id` for each level and save stars by id. Reordering then never breaks progress.

## A second mechanic: one stroke

The player walks from `S` through every open cell exactly once. The server checks the whole path at the end.

```luau
local function solves(rows: { string }, path: { Vector2 }): boolean
	local open = 0
	for _, row in rows do
		local _, walls = string.gsub(row, "#", "#")
		open += #row - walls
	end
	if #path ~= open then
		return false
	end
	local used: { [string]: boolean } = {}
	for index, cell in path do
		if cell.X % 1 ~= 0 or cell.Y % 1 ~= 0 or cell.X < 1 or cell.Y < 1 then
			return false
		end
		local row = rows[cell.Y]
		local mark = row and string.sub(row, cell.X, cell.X)
		local key = `{cell.X},{cell.Y}`
		if not mark or mark == "" or mark == "#" or used[key] then
			return false
		end
		if index == 1 then
			if mark ~= "S" then
				return false
			end
		else
			local step = cell - path[index - 1]
			if math.abs(step.X) + math.abs(step.Y) ~= 1 then
				return false
			end
		end
		used[key] = true
	end
	return true
end

return { solves = solves }
```

Check `type` and length before calling it with data from a client, and reject lists longer than the board. A search that tries every path is enough to verify small levels in a Studio script.

## Other mechanics

| Mechanic | Server checks | Design note |
| --- | --- | --- |
| Unscrew | Nothing lies on top of the screw, a tray has room | Draw layers with shadows |
| Sort tubes | The top item can move onto the target | Always keep one spare tube |
| Draw a shield | Line length limit, simulation result | Server owns the falling objects |
| Minesweeper | Mine map never leaves the server | Make the first tap safe |

## Difficulty

Rate each level by watching data: share of players who finish, restarts, hints and time. Sort by that, not by your own guess. Introduce a rule alone, then with one old rule, then in a tricky mix. Put a showpiece level every ten.

Generated puzzles need a checker that rejects unsolvable and trivial boards. For random block games, watch how often a deal leaves no move and soften the piece bag when the board is crowded, if you say so openly in a relaxed mode. Keep ranked deals untouched.

## Daily boards

Use the UTC day, `os.time() // 86400`, as the seed or level index. Store one result per player per day. A share card with stars and moves, not the solution, lets friends compare.

## Progression and social play

- Stars for finishing, finishing within par and finishing without hints.
- A map or album that fills with each pack.
- Themes and trails bought with earned coins.
- Race mode: the same board for everyone on a server, with progress bars instead of boards so nobody can copy.

Server size matters little. A lobby of 12 to 30 works for races. Solo play can run at any size.

## Content plan

Build a level editor early, even a rough one inside Studio. Aim to make ten good levels in an hour. If you let players publish levels, require a clear by the maker, filter level names (`roblox-text-filtering`) and give a report button.

## Performance

- Use interface frames and create them once per board size.
- Physics puzzles need a fixed set of parts and a reset that moves them back, without destroying and cloning every try.
- Save on level finish and on leave.

## Controls and accessibility

- Tap or drag, with a preview of where a piece will land. Lift the dragged piece above the finger.
- Gamepad: a cursor that snaps to cells, A to place, B to undo, bumpers to change piece.
- Keyboard: arrows and Z for undo.
- Give each color a pattern or shape.
- No timers in the main path. Offer them as an extra mode.

## First three updates

1. Week 1: move or fix the levels where players quit.
2. Week 3: a pack with one new rule.
3. Week 6: daily board and race mode.

## Checklist

- [ ] The first level is solved by someone who read nothing.
- [ ] Undo and restart are always one tap away.
- [ ] Every fixed level has a proven solution.
- [ ] Scores and stars are computed on the server.
- [ ] The board is comfortable on a small phone.
