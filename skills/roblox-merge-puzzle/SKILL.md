---
name: roblox-merge-puzzle
description: Build merge and combine games with a server grid or recipe book, item tiers, spawners, orders, discovery and offline rules. Use for number merging, drop-and-merge, element crafting and merge shops.
license: MIT
metadata:
  category: games-puzzle-story
---

# Merge and combine puzzles

Two things become one better thing. The player always knows the next move, sees it pay off within a second, and has a ladder that shows how far it goes. Depth comes from limited space, or from not knowing what a pair will make.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Item data, discovery, drop variants and controls are in `references/design.md`.

## Core loop

1. Get new items from a spawner, a shop or a drop.
2. Choose two that match or might combine.
3. Merge: a pop, a new shape, a number.
4. Use the result: fill an order, earn income or add to the collection.
5. Manage space, then unlock a better spawner or a bigger board.

A merge should be possible every one to three seconds early on.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Grid merge with orders | Planning space | Order variety and board tension |
| Recipe discovery | Surprise | A large, logical recipe set |
| Drop and merge | Lucky chain reactions | Physics that stays stable |
| Merge tycoon | A growing income | Readable tiers and fair offline pay |
| Number swipe | Pure puzzle | Instant input and undo feel |

## Build order

1. A small grid, three tiers, server-side merging. Do two minutes feel good?
2. The merge animation and sound.
3. A goal that consumes items, such as orders.
4. Saving the board (`roblox-player-data`).
5. A collection screen and more chains.
6. Spawner upgrades, then events.

## The key system

The server owns the board. The client asks to move one cell onto another, and draws whatever comes back. That one rule prevents duplicated and invented items.

```luau
-- ServerScriptService/MergeBoard.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Board = { cells: { [number]: number }, energy: number, last: number, seen: number }

local SIZE, TOP_TIER = 30, 10
local MAX_ENERGY, REGEN, MIN_GAP = 40, 15, 0.08

local rng = Random.new()
local remote = Instance.new("RemoteEvent")
remote.Name = "Merge"
remote.Parent = ReplicatedStorage
local boards: { [Player]: Board } = {}

local function refill(board: Board)
	local now = os.clock()
	local gained = math.floor((now - board.last) / REGEN)
	if board.energy >= MAX_ENERGY then
		board.last = now
	elseif gained > 0 then
		board.energy = math.min(MAX_ENERGY, board.energy + gained)
		board.last += gained * REGEN
	end
end

local function send(player: Player, board: Board)
	local cells: { number } = {}
	for index = 1, SIZE do
		cells[index] = board.cells[index] or 0 -- no holes, so the array replicates whole
	end
	remote:FireClient(player, "Board", cells, board.energy, board.seen)
end

local function cellIndex(value: unknown): number?
	if typeof(value) == "number" and value % 1 == 0 and value >= 1 and value <= SIZE then
		return value
	end
	return nil
end

local function spawnItem(board: Board): boolean
	refill(board)
	if board.energy < 1 then
		return false
	end
	local empty: { number } = {}
	for index = 1, SIZE do
		if not board.cells[index] then
			table.insert(empty, index)
		end
	end
	if #empty == 0 then
		return false
	end
	board.energy -= 1
	local tier = if rng:NextNumber() < 0.1 then 2 else 1
	board.cells[empty[rng:NextInteger(1, #empty)]] = tier
	board.seen = math.max(board.seen, tier)
	return true
end

local function move(board: Board, from: number, to: number): boolean
	local item = board.cells[from]
	if not item or from == to then
		return false
	end
	local other = board.cells[to]
	if not other then
		board.cells[to], board.cells[from] = item, nil
	elseif other == item and item < TOP_TIER then
		board.cells[to], board.cells[from] = item + 1, nil
		board.seen = math.max(board.seen, item + 1)
	else
		board.cells[to], board.cells[from] = item, other
	end
	return true
end

local lastAction: { [Player]: number } = {}

remote.OnServerEvent:Connect(function(player: Player, action: unknown, a: unknown, b: unknown)
	local board = boards[player]
	local now = os.clock()
	if not board or now - (lastAction[player] or 0) < MIN_GAP then
		return
	end
	lastAction[player] = now
	if action == "Spawn" then
		spawnItem(board)
	elseif action == "Move" then
		local from, to = cellIndex(a), cellIndex(b)
		if from and to then
			move(board, from, to)
		end
	end
	send(player, board) -- also corrects a client that guessed wrong
end)

local function join(player: Player)
	local board: Board = { cells = {}, energy = MAX_ENERGY, last = os.clock(), seen = 1 }
	boards[player] = board -- load saved cells here before the first send
	send(player, board)
end

Players.PlayerAdded:Connect(join)
for _, player in Players:GetPlayers() do
	task.spawn(join, player)
end

Players.PlayerRemoving:Connect(function(player)
	boards[player], lastAction[player] = nil, nil -- save first
end)
```

Send a small board whole. It is a few dozen bytes and never drifts. Let the client animate the move at once and accept the server's version when it arrives. A client that connects late should ask for the board again.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Board | 5 by 6 |
| Tiers per chain | 8 to 12 |
| Starting energy | 40, one back every 15 s |
| Free higher tier from spawner | 10 percent |
| First order | Completable in 30 s |
| Offline income cap | 8 hours, if the game has income |

## Map and interface

- The board is the game. Give it most of the screen.
- Each tier needs a new silhouette and size, plus a small number.
- Glow matching pairs after a few idle seconds.
- Show the chain ladder with the next item as a gray shape.

## Money

Merge games here sell auto merge, faster spawning, unlimited hints, recipe books, board themes, boosted coins and higher starting tiers. `references/games.md` lists real prices. Themes and conveniences are safe. Starting several tiers up shortens the game you built, so price progress carefully. Paid random spawns need the rules in `roblox-paid-random-items`.

## Common mistakes

- A full board with no way out. Always allow selling or clearing.
- Tiers that differ only in color.
- Recipes with no logic, so players try every pair.
- Losing the board on rejoin.
- Energy so tight that the first visit ends in two minutes.

## Test before launch

- Spam moves and send cell 0, 31, 2.5 and a string.
- Fill the board completely.
- Leave mid merge and rejoin. Count the items.
- Play on a small phone: can you pick the right cell every time?

## Related skills

`roblox-crafting`, `roblox-inventory`, `roblox-player-data`, `roblox-economy-balance`, `roblox-ui-animation`, `roblox-secure-remotes`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
