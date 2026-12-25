---
name: roblox-board-card-games
description: Build chess, checkers, card, tile and bingo games with a server rules engine, private hands, turn order, reconnect handling and bots. Use for any tabletop game, classic or newly invented.
license: MIT
metadata:
  category: games-party
---

# Board and card games

Players already know how to sit down and play. What they want from a Roblox version is quick opponents, rules that are never wrong, a board that is easy to read on a phone and something to show for a long habit.

Traditional games such as chess and checkers are free to build. Many boxed games have owners: their names, boards, card art and pieces are protected. Invent your own and check the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Data models, rule testing and controls are in `references/design.md`.

## Core loop

1. Find a match: sit, queue or challenge a friend.
2. Read the board.
3. Pick from the moves the game shows as legal.
4. Watch the result and the opponent's reply.
5. Win, lose or draw, with a short review.
6. Rematch, change table or spend rewards on a new set.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Rated strategy board | Improving | Exact rules, clocks, rating, history |
| Family card game | Friends and reversals | Speed, readable hand, bots |
| Bingo and calling games | Relaxed chance with chat | Calls, auto check, many cards |
| Game cafe | Choosing together | Seating, several solid games |
| Twisted classic | A surprise on a known game | One new rule that is easy to explain |

## Build order

1. Rules as a pure module with no parts or interface.
2. Tests for every rule (`roblox-testing`).
3. A server match that accepts moves and sends each player a view.
4. A flat board interface that works on a phone.
5. The 3D table, sounds and move animations.
6. Bots, timers, rejoin, then ratings or cosmetics.

## The key system

The server holds the deck and every hand. Each player receives their own cards and only counts for others. This sample is an original shedding game: match the color or number, and the first empty hand wins.

```luau
-- ServerScriptService/CardMatch.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Card = { color: number, value: number }
type Match = { seats: { Player }, hands: { { Card } }, deck: { Card }, top: Card, turn: number, version: number, over: boolean }

local rng = Random.new()
local remote = Instance.new("RemoteEvent")
remote.Name = "CardMatch"
remote.Parent = ReplicatedStorage
local matchOf: { [Player]: Match } = {}

local function newDeck(): { Card }
	local deck: { Card } = {}
	for color = 1, 4 do
		for value = 1, 9 do
			table.insert(deck, { color = color, value = value })
			table.insert(deck, { color = color, value = value })
		end
	end
	rng:Shuffle(deck)
	return deck
end

local function canPlay(card: Card, top: Card): boolean
	return card.color == top.color or card.value == top.value
end

local function sync(match: Match)
	match.version += 1
	local counts: { number } = {}
	for seat, hand in match.hands do
		counts[seat] = #hand
	end
	for seat, player in match.seats do
		if matchOf[player] == match then
			remote:FireClient(player, "State", match.version, match.hands[seat], counts, match.top, match.turn == seat)
		end
	end
end

local function finish(match: Match, winner: Player?)
	if match.over then
		return
	end
	match.over = true
	for _, player in match.seats do
		if matchOf[player] == match then
			matchOf[player] = nil
			remote:FireClient(player, "Over", winner and winner.UserId)
		end
	end
end

local function advance(match: Match)
	match.turn = match.turn % #match.seats + 1
	sync(match)
	local version = match.version
	task.delay(20, function()
		if not match.over and match.version == version then
			local card = table.remove(match.deck)
			if card then
				table.insert(match.hands[match.turn], card)
				advance(match)
			else
				finish(match, nil) -- deck used up, draw game
			end
		end
	end)
end

-- Call from your lobby with 2 to 4 players who are ready
local function start(seats: { Player })
	local deck = newDeck()
	local hands: { { Card } } = {}
	for seat = 1, #seats do
		hands[seat] = {}
		for _ = 1, 7 do
			table.insert(hands[seat], table.remove(deck) :: Card)
		end
	end
	local match: Match = { seats = seats, hands = hands, deck = deck, top = table.remove(deck) :: Card, turn = 0, version = 0, over = false }
	for _, player in seats do
		matchOf[player] = match
	end
	advance(match)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, version: unknown, index: unknown)
	local match = matchOf[player]
	if not match or match.over or match.seats[match.turn] ~= player or version ~= match.version then
		return
	end
	local hand = match.hands[match.turn]
	if action == "Play" and typeof(index) == "number" then
		local card = hand[index]
		if not card or not canPlay(card, match.top) then
			return
		end
		table.remove(hand, index)
		match.top = card
		if #hand == 0 then
			sync(match)
			finish(match, player)
			return
		end
		advance(match)
	elseif action == "Draw" then
		local card = table.remove(match.deck)
		if card then
			table.insert(hand, card)
			advance(match)
		else
			finish(match, nil)
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	local match = matchOf[player]
	if match then
		matchOf[player] = nil
		finish(match, nil)
	end
end)

local ready = Instance.new("BindableEvent")
ready.Name = "StartCardMatch"
ready.Parent = script
ready.Event:Connect(start)
```

The `version` number ties each action to the state the player was looking at, so a late or repeated click cannot play twice. A leaver ends the match here. A longer game should hand the seat to a bot instead.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Turn time, casual card game | 15 to 25 s |
| Quick rated clocks | 1, 3, 5 and 10 minutes total |
| Seats before a bot fills in | Wait 15 s |
| Card hand on screen | Up to 10 without scrolling |
| Calling game, time between calls | 3 to 5 s |

## Map and interface

- The board fills the screen. The 3D room is for arriving and watching.
- Highlight legal moves, the last move and whose turn it is.
- Let players enlarge a card or piece by holding it.
- Confirm only irreversible or costly actions.

## Money

Board games here sell piece, board, card and dice designs, win effects, reactions, club features, deeper game review, lessons and VIP lounges. `references/games.md` lists real prices. Keep rules, matchmaking and hints in rated play equal for everyone. Never add betting, and if cards come from packs, follow `roblox-paid-random-items`.

## Common mistakes

- Rules split between client and server so they disagree.
- Sending all hands and hiding them in the interface.
- Forgetting rare rules: draws, repeats, empty decks, simultaneous wins.
- A beautiful 3D board that cannot be tapped accurately.
- No way to start when the server is quiet.

## Test before launch

- Play thousands of bot games in a loop and check that every one ends.
- Send illegal, stale and out of turn moves.
- Disconnect on your turn and on the opponent's turn.
- Ask someone who has never played to finish a game.

## Related skills

`roblox-teleport-matchmaking`, `roblox-leaderboards`, `roblox-player-data`, `roblox-secure-remotes`, `roblox-testing`, `roblox-table-duels`

## Official docs

- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Bindable events](https://create.roblox.com/docs/scripting/events/bindable)
