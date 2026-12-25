---
name: roblox-category-quiz
description: Build name-it, category, feud and trivia games with forgiving answer matching, rarity scoring, reviewed question banks and filtered player text. Use for name all the animals, flag quizzes or survey show games.
license: MIT
metadata:
  category: games-party
---

# Name it, category and quiz games

The question takes three seconds to understand and the answer lives in the player's head. The fun is the rush to remember, then seeing what others said.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Question banks, show formats and controls are in `references/design.md`.

## Core loop

1. Reveal a category or question.
2. Type or pick answers against a clock.
3. Accept each with an instant sound and points.
4. Reveal everyone's lists, spotlighting rare ones.
5. Winner, then a new topic.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Name as many as you can | Racing memory | Accepted answer lists |
| Rare answer wins | Outsmarting others | Fair rarity |
| Survey show | Guessing what people think | Believable rankings |
| Four choice quiz | Easy to join | Question quality |
| Map and flag | Learning | Accurate data |

## Build order

1. One category of 100 answers and a text box.
2. Matching with spelling variants.
3. Reveal screen and duels or tables (`roblox-round-system`).
4. Twenty categories reviewed by someone else.
5. Saved streaks and daily topic (`roblox-player-data`).
6. Teams, survey rounds, more languages (`roblox-localization`).

## The key system

The server holds the answer list and the clock. It normalizes what was typed, matches it, scores it once, and shows other players only the answer as written in your list, never the raw text.

```luau
-- ServerScriptService/Category.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Entry = { shown: string, points: number, also: { string } }
type Round = { lookup: { [string]: Entry }, used: { [Player]: { [string]: boolean } }, endsAt: number }

local ANIMALS: { Entry } = {
	{ shown = "Dog", points = 1, also = { "dogs", "puppy" } },
	{ shown = "Axolotl", points = 2, also = { "axolotls" } },
	{ shown = "Red Panda", points = 3, also = { "redpanda", "red pandas" } },
}

local remote = Instance.new("RemoteEvent")
remote.Name = "Category"
remote.Parent = ReplicatedStorage

local current: Round? = nil
local lastSent: { [Player]: number } = {}

local function normalize(text: string): string
	local clean = string.lower(text)
	clean = string.gsub(clean, "[^%a]", "")
	return clean
end

local function newRound(entries: { Entry }, seconds: number): Round
	local lookup: { [string]: Entry } = {}
	for _, entry in entries do
		lookup[normalize(entry.shown)] = entry
		for _, other in entry.also do
			lookup[normalize(other)] = entry
		end
	end
	return { lookup = lookup, used = {}, endsAt = os.clock() + seconds }
end

remote.OnServerEvent:Connect(function(player: Player, text: unknown)
	local round = current
	local now = os.clock()
	if not round or now > round.endsAt or typeof(text) ~= "string" or #text > 40 then
		return
	end
	if now - (lastSent[player] or 0) < 0.3 then
		return
	end
	lastSent[player] = now
	local entry = round.lookup[normalize(text)]
	if not entry then
		remote:FireClient(player, "No")
		return
	end
	local mine = round.used[player] or {}
	round.used[player] = mine
	if mine[entry.shown] then
		remote:FireClient(player, "Repeat", entry.shown)
		return
	end
	mine[entry.shown] = true
	player:SetAttribute("Score", (tonumber(player:GetAttribute("Score")) or 0) + entry.points)
	remote:FireClient(player, "Yes", entry.shown, entry.points)
end)

Players.PlayerRemoving:Connect(function(player)
	lastSent[player] = nil
	if current then
		current.used[player] = nil
	end
end)

while true do
	task.wait(8)
	for _, player in Players:GetPlayers() do
		player:SetAttribute("Score", 0)
	end
	current = newRound(ANIMALS, 60)
	remote:FireAllClients("Start", "Animals", 60)
	task.wait(60)
	local finished = current
	current = nil
	if finished then
		for player, answers in finished.used do
			local list = {}
			for answer in answers do
				table.insert(list, answer)
			end
			remote:FireAllClients("Reveal", player.UserId, list)
		end
	end
end
```

The normalizer above keeps only English letters. For other languages, normalize with `utf8` functions and keep accepted spellings in each list. If you ever display what a player typed, filter it first with `TextService` (`roblox-text-filtering`).

## Starting numbers

Starting points to test.

| Thing | Start with |
| --- | --- |
| Clock | 45 to 60 s for lists, 15 s per quiz question |
| Answers per category | 80 to 300, plus variants |
| Common, uncommon, rare | 1, 2, 3 points |
| Categories at launch | 30 |
| Table size | 2 to 6 |

## Map and interface

- Big category title, big clock, the player's own list.
- Keep other answers hidden until the reveal.
- Seats or podiums make each contestant visible.
- After a miss, never say the answer is stupid or wrong in a harsh way.

## Money

These games sell extra time, hints, choosing the topic, chairs, streak keepers and double wins. See `references/games.md`. Hints in a ranked duel are power, so label them or keep them for casual tables.

## Common mistakes

- A missing obvious answer. Log rejected words and review them weekly.
- Outdated or disputed facts.
- Topics only one country or age group knows.
- The same ten questions every visit.
- Showing raw typed text to others.

## Test before launch

- Type plurals, spaces, capitals and accents.
- Submit the same answer twice and very fast.
- Leave during the reveal.
- Ask five people to name things and count misses.

## Related skills

`roblox-text-filtering`, `roblox-localization`, `roblox-round-system`, `roblox-player-data`, `roblox-math-education`, `roblox-word-battle`

## Official docs

- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
- [Text input](https://create.roblox.com/docs/ui/text-input)
- [Localization](https://create.roblox.com/docs/production/localization)
