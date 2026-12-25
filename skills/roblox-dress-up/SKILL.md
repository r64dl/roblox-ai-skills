---
name: roblox-dress-up
description: Build a dress up or fashion show game with themes, a timed wardrobe, a runway, anonymous peer voting, fair scoring, ranks and outfit saving. Use for runway contests, outfit battles or styling games.
license: MIT
metadata:
  category: games-roleplay
---

# Dress up and fashion shows

A theme turns a wardrobe into a puzzle. Each player answers the same question with clothes, then everyone sees the answers side by side. The fun is surprise, taste and being seen.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Themes, wardrobe data and safety are in `references/design.md`.

## Core loop

1. A theme is announced or voted.
2. Dress within a time limit.
3. Walk the runway one at a time and pose.
4. Others rate each look without seeing totals.
5. A podium, coins and rank.
6. Buy or unlock pieces for the next theme.

A round of 8 players fits in about 6 minutes: 3 to dress, 2 on the runway, the rest for results.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Theme runway | Creativity and applause | Wardrobe speed, fair votes |
| Pair styling | Working with a friend | Shared timer, preview of both |
| Choice tower | Quick picks, funny results | Clear options, short climbs |
| Designer and shop | Making garments | Sewing steps, customers |
| Matching challenge | Copying a target | Precise scoring |

## Build order

1. Ten items per slot, a mirror and a runway. Do testers pose and laugh?
2. Themes and the vote.
3. Search, color and favorites.
4. Saved outfits and unlocks (`roblox-player-data`).
5. Ranks and a podium.
6. More items each week.

## The key system

The server alone decides who is on the runway, accepts one rating per voter for that model, ignores self votes and scores with a weighted average so one friend or one rival cannot decide the winner.

```luau
-- ServerScriptService/Runway.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local WALK_SECONDS = 15
local PRIOR_SCORE, PRIOR_WEIGHT = 3, 2

local remote = Instance.new("RemoteEvent")
remote.Name = "Runway"
remote.Parent = ReplicatedStorage

local current: Player? = nil
local votes: { [Player]: number } = {}
local running = false

remote.OnServerEvent:Connect(function(voter: Player, target: unknown, stars: unknown)
	local model = current
	if not model or typeof(target) ~= "Instance" or target ~= model or voter == model then
		return
	end
	if typeof(stars) ~= "number" or stars ~= stars or stars % 1 ~= 0 then
		return
	end
	if stars < 1 or stars > 5 or not voter:GetAttribute("InRound") then
		return
	end
	votes[voter] = stars -- a later tap replaces the earlier one
end)

Players.PlayerRemoving:Connect(function(player)
	votes[player] = nil
end)

local function score(): number
	local sum, count = PRIOR_SCORE * PRIOR_WEIGHT, PRIOR_WEIGHT
	for _, stars in votes do
		sum += stars
		count += 1
	end
	return sum / count
end

local function walk(player: Player): number?
	votes = {}
	current = player
	remote:FireAllClients("Walk", player, WALK_SECONDS)
	task.wait(WALK_SECONDS)
	current = nil
	if player.Parent ~= Players then
		return nil
	end
	return score()
end

local function runShow(contestants: { Player })
	local results: { { player: Player, score: number } } = {}
	for _, player in contestants do
		if player.Parent == Players then
			local final = walk(player)
			if final then
				table.insert(results, { player = player, score = final })
			end
		end
	end
	table.sort(results, function(a, b)
		return a.score > b.score
	end)
	for place, entry in results do
		if entry.player.Parent == Players then
			local coins = tonumber(entry.player:GetAttribute("Coins")) or 0
			local bonus = if place == 1 then 60 elseif place <= 3 then 40 else 20
			entry.player:SetAttribute("Coins", coins + bonus)
			remote:FireClient(entry.player, "Result", place, entry.score)
		end
	end
end

local show = Instance.new("BindableEvent")
show.Name = "StartShow"
show.Parent = script
show.Event:Connect(function(contestants: { Player })
	if running then
		return -- one show at a time
	end
	running = true
	runShow(contestants)
	running = false
end)
```

Your round script sets `InRound` and fires `StartShow` (`roblox-round-system`). Move the model onto the runway on the server, and let each client run the camera. Never send running totals, or people vote with the crowd.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Dressing time | 2.5 to 4 minutes |
| Players per show | 6 to 12 |
| Walk time | 12 to 15 seconds |
| Default if not voted | 3 stars through the prior |
| Items at launch | 30 per main slot |

## Map and interface

- A dressing room opens straight into the wardrobe, with the theme pinned on top.
- Use big thumbnails, category tabs, search and one undo button.
- Show all looks together at the end for screenshots.
- Keep five stars large enough to tap while watching.

## Money

Listed games sell VIP, extra vote on themes, outfit sets, more layers or item slots, faster walking and a custom walk song. Free players must be able to win. Do not sell vote weight. If you let players buy avatar items inside the game, use Roblox purchase prompts and check the current catalog rules in the docs.

## Common mistakes

- A short timer with a slow wardrobe.
- Themes only owners of paid items can match.
- Visible names and scores that invite friend voting or bullying.
- No reason to watch other walks.
- Copying real brand logos or a film character as an item.

## Test before launch

- Rate yourself, rate twice, rate 0, 6, 2.5 and a text value.
- Leave as the model and as a voter.
- Run a show with two players.
- Dress on a small phone against the clock.

## Related skills

`roblox-avatar-appearance`, `roblox-round-system`, `roblox-avatar-catalog`, `roblox-ui-layout`, `roblox-player-data`, `roblox-content-policy`

## Official docs

- [Character appearance](https://create.roblox.com/docs/characters/appearance)
- [Passes](https://create.roblox.com/docs/production/monetization/passes)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
