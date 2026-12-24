---
name: roblox-marketing-measurement
description: Track where players come from with share links and launch data, and find which channel brings players who stay. Use for attribution, campaign tests or deciding where to spend time and money.
license: MIT
metadata:
  category: marketing
---

# Marketing measurement

Views and visits feel good. Decide by **players who come back**.

## Set up once

1. In Creator Hub, open **Creations > Share Links**, and make one link per channel and per campaign. There is no limit.
2. Name them the same way always: `channel_campaign_detail`, such as `tiktok_launch_boss`, `yt_sam_oct`.
3. Turn on custom launch data with the same text when the game should react to it.
4. Use each link in one place only.

The **Acquisition** page then shows for each link: new players, conversion, 7-day playtime and day 7 retention. Visitors who search for the name instead of pressing the link are not counted there, so also look at the total for the day of the post.

## React to the source in the game

```luau
--!strict
-- Script in ServerScriptService
local AnalyticsService = game:GetService("AnalyticsService")
local Players = game:GetService("Players")

-- Launch data is visible and can be edited by anyone, so accept known names only.
local SOURCES: { [string]: { welcome: string } } = {
	tiktok_launch_boss = { welcome = "The boss from the video is behind the red gate!" },
	yt_sam_oct = { welcome = "Welcome, friend of Sam!" },
}

local function sourceOf(player: Player): string
	local data = player:GetJoinData() :: any
	local launch = data.LaunchData
	if typeof(launch) == "string" and SOURCES[launch] then
		return launch
	elseif data.ReferredByPlayerId and data.ReferredByPlayerId > 0 then
		return "friend_invite"
	end
	return "other"
end

local function onPlayer(player: Player)
	local source = sourceOf(player)
	player:SetAttribute("JoinSource", source)
	local known = SOURCES[source]
	if known then
		player:SetAttribute("WelcomeText", known.welcome) -- the client shows it
	end
	AnalyticsService:LogCustomEvent(player, "Joined", 1, {
		[Enum.AnalyticsCustomFieldKeys.CustomField01.Name] = source,
	})
end

Players.PlayerAdded:Connect(onPlayer)
for _, player in Players:GetPlayers() do
	task.spawn(onPlayer, player)
end
```

Never store or send personal data for marketing, and do not follow single players across apps. Totals are enough.

## Table to keep each week

| Channel | Hours or cost | New players | Day 7 retention | Kept players | Cost per kept player |
| --- | --- | --- | --- | --- | --- |

Kept players = new players × day 7 retention. Count your hours too. A channel that costs six hours for ten players is expensive.

## Find the weak step

| Step | Number | If weak |
| --- | --- | --- |
| Seen | Impressions, views | More posts, better topic, ads |
| Clicked | Play-through rate | Icon, thumbnail, name |
| Stayed | First play bounce rate | First two minutes |
| Came back | Day 1 and day 7 | Goals, updates, friends |
| Told others | Invites, shares | Moments worth showing |

Work on the first weak step from the **bottom** up: visitors are wasted when nobody stays.

## Honest tests

- One change at a time, and write the expected result before.
- At least one full week, and compare the same weekdays.
- Small numbers lie. With 100 plays each, 8% and 12% may be the same. Wait for at least 100 **successes** per version before you believe a small difference.
- Holidays, large updates and videos by others change everything. Note them in the table.
- Use thumbnail personalization and experiments on Creator Hub where possible, since they split players fairly.

## Decide each month

Double the time for the best channel, stop the worst, try one new. Write why, because in three months nobody remembers.

## Related skills

`roblox-analytics`, `roblox-ads-manager`, `roblox-configs-experiments`, `roblox-marketing-plan`

## Official docs

- [Share links](https://create.roblox.com/docs/production/promotion/share-links)
- [Acquisition](https://create.roblox.com/docs/production/analytics/acquisition)
- [Custom fields](https://create.roblox.com/docs/production/analytics/custom-fields)
- [Experiments](https://create.roblox.com/docs/production/experiments)
