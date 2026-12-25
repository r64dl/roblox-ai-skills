---
name: roblox-difficulty-chart-obby
description: Build a difficulty chart obby with color coded tiers, a visible chart, a tuned difficulty curve, tier badges and death data for rebalancing. Use for chart obbies or chart towers.
license: MIT
metadata:
  category: games-obby
---

# Difficulty chart obbies

The chart is the game's story. A tall list of colored tier names says how far anyone has to go, and each new color is something to brag about. It only works if every tier really is harder than the one below, by a little.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Tier technique, tuning and layout are in `references/design.md`.

For checkpoints and basics use `roblox-obby`; for very large stage counts use `roblox-classic-obby`.

## Core loop

1. Look at the chart and pick a personal goal.
2. Clear stages inside the current tier.
3. Cross into a new color: fanfare, badge, chart marker moves.
4. Hit a wall, practice it, break through.
5. Compare tier with friends.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Long chart path | Steady climb | Curve and checkpoints |
| Chart tower | Risk of height | Section design |
| Rising hazard chart | Urgency | Fair hazard speed |
| One technique chart | Mastering a move | Consistent physics |
| Daily chart | A fresh climb | Generator quality |

## Build order

1. Write your tier list with your own names and colors, and a rule for what each tier may use.
2. Build three stages per tier for the first five tiers.
3. Record deaths and times with the code below.
4. Reorder stages using real data.
5. Add the chart board, badges and higher tiers.

## The key system

The server knows each player's stage from your checkpoint script. This module watches that number and the deaths, so you learn how hard each stage really is and can award tiers.

```luau
-- ServerScriptService/ChartStats.server.luau
local Players = game:GetService("Players")
local AnalyticsService = game:GetService("AnalyticsService")

type Tier = { name: string, lastStage: number }
type Attempt = { stage: number, deaths: number, since: number, connection: RBXScriptConnection? }

local TIERS: { Tier } = {
	{ name = "Breeze", lastStage = 10 },
	{ name = "Steady", lastStage = 20 },
	{ name = "Tricky", lastStage = 30 },
	{ name = "Fierce", lastStage = 40 },
	{ name = "Summit", lastStage = 50 },
}

local attempts: { [Player]: Attempt } = {}

local function tierIndex(cleared: number): number
	local reached = 0
	for index, tier in TIERS do
		if cleared >= tier.lastStage then
			reached = index
		end
	end
	return reached
end

local function onStage(player: Player)
	local attempt = attempts[player]
	local stage = player:GetAttribute("Stage")
	if not attempt or typeof(stage) ~= "number" or stage == attempt.stage then
		return
	end
	if stage == attempt.stage + 1 then
		local seconds = os.clock() - attempt.since
		local name = `Stage {stage}`
		AnalyticsService:LogCustomEvent(player, "StageDeaths", attempt.deaths, {
			[Enum.AnalyticsCustomFieldKeys.CustomField01.Name] = name,
		})
		AnalyticsService:LogCustomEvent(player, "StageSeconds", math.floor(seconds), {
			[Enum.AnalyticsCustomFieldKeys.CustomField01.Name] = name,
		})
		local tier = tierIndex(stage)
		if tier > tierIndex(attempt.stage) then
			player:SetAttribute("Tier", tier)
			player:SetAttribute("TierName", TIERS[tier].name)
		end
	end
	attempt.stage, attempt.deaths, attempt.since = stage, 0, os.clock()
end

local function watch(player: Player)
	-- wait until the data service has set the saved stage
	while player.Parent and player:GetAttribute("Stage") == nil do
		player:GetAttributeChangedSignal("Stage"):Wait()
	end
	local stage = player:GetAttribute("Stage")
	if not player.Parent or typeof(stage) ~= "number" or attempts[player] then
		return
	end
	local attempt: Attempt = { stage = stage, deaths = 0, since = os.clock(), connection = nil }
	attempts[player] = attempt
	player:SetAttribute("Tier", tierIndex(stage))

	local function onCharacter(character: Model)
		local humanoid = character:WaitForChild("Humanoid") :: Humanoid
		humanoid.Died:Once(function()
			attempt.deaths += 1
		end)
	end
	attempt.connection = player.CharacterAdded:Connect(onCharacter)
	player:GetAttributeChangedSignal("Stage"):Connect(function()
		onStage(player)
	end)
	if player.Character then
		task.spawn(onCharacter, player.Character)
	end
end

Players.PlayerAdded:Connect(watch)
for _, player in Players:GetPlayers() do
	task.spawn(watch, player)
end

Players.PlayerRemoving:Connect(function(player)
	local attempt = attempts[player]
	if attempt and attempt.connection then
		attempt.connection:Disconnect()
	end
	attempts[player] = nil
end)
```

Time includes breaks, so judge stages by the middle value, not the average. Check current analytics event limits in the docs before adding more fields.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Tiers at launch | 8 to 10 |
| Stages per tier | 10 to 20 |
| Deaths per stage, first tier | Under 1 |
| Deaths per stage, middle tiers | 3 to 8 |
| Highest launch tier | Hard, but cleared by your own testers |
| Server size | 15 to 30 |

## Map and interface

- Put a huge chart at spawn with a marker for you and for others.
- Color the floor and trim of each stage with its tier color, and write the tier name too.
- A spiral or ring layout lets players see the colors still ahead.
- HUD: stage, tier name and stages left to the next color.

## Money

Passes seen here sell speed, jump and gravity coils, portable checkpoints, invincibility for hazards, trails and titles. Skips sell well where walls exist. Mark tiers earned with skips or boosts, and keep a clean leaderboard without them. Invincibility that lasts forever removes the reason to climb, so limit it.

## Common mistakes

- A difficulty spike in an early tier.
- Tiers that differ in color only.
- Stages nobody on the team can clear.
- Randomness or lag deciding a hard jump.
- Copying another game's tier names and chart art.

## Test before launch

- A tester who did not build it clears each tier.
- Every jump is possible without gear and with default movement.
- Play the hardest stages at 200 ms delay.
- Skips and badges behave after rejoin.

## Related skills

`roblox-obby`, `roblox-classic-obby`, `roblox-analytics`, `roblox-badges`, `roblox-leaderboards`, `roblox-level-design`

## Official docs

- [Custom events](https://create.roblox.com/docs/production/analytics/custom-events)
- [Badges](https://create.roblox.com/docs/production/publishing/badges)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
