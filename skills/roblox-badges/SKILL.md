---
name: roblox-badges
description: Create and award badges for achievements, milestones and events, safely and with good design. Use when adding badges or checking badge ownership.
license: MIT
metadata:
  category: publishing
---

# Badges

```luau
local BadgeService = game:GetService("BadgeService")
local Players = game:GetService("Players")
local BADGES: { [string]: number } = { Welcome = 111111, FirstWin = 222222 } -- replace
local awarded: { [Player]: { [string]: boolean } } = {}

local function award(player: Player, name: string)
	local id = BADGES[name]
	local mine = awarded[player] or {}
	awarded[player] = mine
	if not id or mine[name] then
		return
	end
	mine[name] = true
	local ok, result = pcall(function()
		if BadgeService:UserHasBadgeAsync(player.UserId, id) then
			return true
		end
		return BadgeService:AwardBadgeAsync(player.UserId, id)
	end)
	if not ok then
		mine[name] = nil -- allow another try later
		warn(`badge {name} failed: {result}`)
	end
end

Players.PlayerAdded:Connect(function(player)
	award(player, "Welcome")
end)
Players.PlayerRemoving:Connect(function(player)
	awarded[player] = nil
end)
```

- Server only, and the player must be in the server. Awards do not work in Studio.
- Creating up to 5 per game per day is free. More cost 100 Robux each.
- Players can delete badges, so do not use them as proof of progress. Save progress in your data.

## Design

- One easy badge in the first five minutes, several along the main path, some for mastery, and a few secrets.
- Clear text: "Reach stage 25". Mysterious hints only for secret ones.
- Limited event badges bring people back. Never award them afterwards, or they lose meaning.
- The rarity shown on the page is useful data: a sharp fall between two progress badges shows where players quit.
- Same frame and style for all icons, with a different color for each tier.

## Related skills

`roblox-quests`, `roblox-analytics`

## Official docs

- [Badges](https://create.roblox.com/docs/production/publishing/badges)
- [BadgeService](https://create.roblox.com/docs/reference/engine/classes/BadgeService)
