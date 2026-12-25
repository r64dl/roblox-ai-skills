---
name: roblox-word-battle
description: Build word chain, word bomb and spelling games with a server turn clock, dictionary checks, no repeats, filtered display and fair elimination. Use for last-letter duels, letter bomb tables and spelling races.
license: MIT
metadata:
  category: games-party
---

# Word chains and spelling

A table, a shrinking clock and one letter you were not ready for. Word games are cheap to show and deep to master, and a good round has the whole table groaning at once.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Word lists, variants and languages are in `references/design.md`.

## Core loop

1. Sit down. The first prompt appears.
2. The active player types a word before the fuse ends.
3. Valid words pass the turn and raise the pressure.
4. Running out costs a life.
5. Last one standing wins, and the table restarts.

## Pick a version

| Version | The rule | Must be excellent |
| --- | --- | --- |
| Last letter chain | Start with the previous ending | Dictionary breadth |
| Letter bomb | Contain the shown letters | Fair fragments |
| Spelling bee | Spell what you hear | Clear audio |
| Change one letter | Step toward a target | Solvable puzzles |
| Guess the word | Clues each try | Daily puzzle quality |

## Build order

1. Two seats, a text box, a 2,000 word list.
2. Turn clock, lives and no repeats.
3. Filtered word bubbles above players.
4. Tables, matchmaking and spectating (`roblox-round-system`).
5. Streaks and cosmetics (`roblox-player-data`).
6. More modes and languages (`roblox-localization`).

## The key system

The server owns the turn, the clock, the used list and the dictionary. Text is checked against your list and then filtered before anyone else sees it. Filtering yields, so the code checks afterwards that the turn is still the same.

Add a ModuleScript `ServerStorage.Words` returning `{ apple = true, egg = true, ... }`, and give each table's players to `startMatch`.

```luau
-- ServerScriptService/Chain.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")
local Players = game:GetService("Players")
local TextService = game:GetService("TextService")

local words = require(ServerStorage:WaitForChild("Words") :: ModuleScript) :: { [string]: boolean }

type Match = { players: { Player }, turn: number, letter: string, used: { [string]: boolean }, serial: number, seconds: number, busy: boolean }

local remote = Instance.new("RemoteEvent")
remote.Name = "Chain"
remote.Parent = ReplicatedStorage

local match: Match? = nil

local function tell(current: Match, ...: any)
	for _, player in current.players do
		remote:FireClient(player, ...)
	end
end

local function remove(current: Match, index: number)
	table.remove(current.players, index)
	if index < current.turn then
		current.turn -= 1
	end
end

local function nextTurn(current: Match)
	current.serial += 1
	current.busy = false
	if #current.players < 2 then
		local winner = current.players[1]
		if winner then
			winner:SetAttribute("Wins", (tonumber(winner:GetAttribute("Wins")) or 0) + 1)
			tell(current, "Won", winner.UserId)
		end
		match = nil
		return
	end
	current.turn = (current.turn - 1) % #current.players + 1
	local serial, active = current.serial, current.players[current.turn]
	tell(current, "Turn", active.UserId, current.letter, current.seconds)
	task.delay(current.seconds, function()
		if match == current and current.serial == serial and not current.busy then
			tell(current, "Out", active.UserId)
			remove(current, current.turn)
			nextTurn(current)
		end
	end)
end

local function startMatch(players: { Player })
	if match or #players < 2 then
		return
	end
	local current: Match = { players = table.clone(players), turn = 1, letter = "a", used = {}, serial = 0, seconds = 12, busy = false }
	match = current
	nextTurn(current)
end

remote.OnServerEvent:Connect(function(player: Player, text: unknown)
	local current = match
	if not current or current.busy or current.players[current.turn] ~= player then
		return
	end
	if typeof(text) ~= "string" or #text < 2 or #text > 24 then
		return
	end
	local word = string.lower(text)
	if string.sub(word, 1, 1) ~= current.letter or not words[word] or current.used[word] then
		remote:FireClient(player, "Rejected")
		return
	end
	current.busy = true
	local serial = current.serial
	local ok, shown = pcall(function()
		return TextService:FilterStringAsync(word, player.UserId):GetNonChatStringForBroadcastAsync()
	end)
	if match ~= current or current.serial ~= serial then
		return
	end
	current.used[word] = true
	tell(current, "Word", player.UserId, if ok then shown else "...")
	current.letter = string.sub(word, -1)
	current.seconds = math.max(current.seconds - 0.5, 5)
	current.turn += 1
	nextTurn(current)
end)

Players.PlayerRemoving:Connect(function(player)
	local current = match
	local index = current and table.find(current.players, player)
	if current and index then
		local wasActive = index == current.turn
		remove(current, index)
		if wasActive or #current.players < 2 then
			nextTurn(current)
		end
	end
end)

task.spawn(function()
	while true do
		task.wait(10)
		startMatch(Players:GetPlayers())
	end
end)
```

A correct answer that arrives in time counts even if the filter takes a moment. Remove words from your list that end in a letter nobody can start from, or allow a reroll.

## Starting numbers

Starting points to test.

| Thing | Start with |
| --- | --- |
| First turn | 12 to 15 s |
| Pressure | Half a second shorter per word, floor 5 s |
| Lives | 2 in casual, 1 in quick tables |
| Table | 2 to 8 seats |
| Bomb fragments | At least 500 matching words early on |

The sample removes a player on the first timeout. Keep a lives count per seated player if you want more.

## Map and interface

- Show the needed letter huge, with a fuse that is both visual and audible.
- Open the keyboard for the active player automatically.
- Float each accepted word over its speaker.

## Money

Sales are chairs, table skins, typing effects, extra time, hints, streak keepers and double wins. `references/games.md` shows prices. Extra time and hints change results, so announce them or keep them out of ranked tables.

## Common mistakes

- A thin dictionary that rejects normal words.
- Offensive words left in the list, or letting raw text show.
- Dead-end letters.
- Slow players blocking a table.
- Copying and pasting from word finder sites going unnoticed in ranked play.

## Test before launch

- Leave on your turn and off your turn.
- Submit on the last tenth of a second.
- Try numbers, symbols, very long text and repeats.
- Play on a phone with the keyboard covering half the screen.

## Related skills

`roblox-text-filtering`, `roblox-round-system`, `roblox-localization`, `roblox-secure-remotes`, `roblox-category-quiz`, `roblox-player-data`

## Official docs

- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
- [Text input](https://create.roblox.com/docs/ui/text-input)
- [TextService](https://create.roblox.com/docs/reference/engine/classes/TextService)
