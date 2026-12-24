---
name: roblox-battle-pass
description: Build a season pass with free and premium tracks, XP, missions, resets and fair claiming. Use when adding a battle pass or seasonal progression.
license: MIT
metadata:
  category: systems
---

# Battle pass

## Data

```luau
--!strict
type Pass = { season: number, xp: number, premium: boolean, claimed: { [string]: boolean } }
local SEASON, XP_PER_TIER, TIERS = 3, 1000, 40

local function current(pass: Pass): Pass
	if pass.season ~= SEASON then -- a new season started since the last visit
		return { season = SEASON, xp = 0, premium = false, claimed = {} }
	end
	return pass
end

local function tier(pass: Pass): number
	return math.min(TIERS, pass.xp // XP_PER_TIER)
end

local function claim(pass: Pass, wanted: number, track: string): boolean
	if track ~= "Free" and track ~= "Premium" then
		return false
	end
	if wanted % 1 ~= 0 or wanted < 1 or wanted > tier(pass) then
		return false
	end
	if track == "Premium" and not pass.premium then
		return false
	end
	local key = `{track}_{wanted}`
	if pass.claimed[key] then
		return false
	end
	pass.claimed[key] = true
	return true
end

print(current, claim)
```

Before resetting, deliver any earned but unclaimed rewards. Players remember losing them.

## Selling premium

Each season must be bought again, so use a **developer product**, not a game pass (a game pass is owned forever). Record the season number in the purchase handler. Tier skips are products too.

## Pacing

- Length of 4 to 8 weeks, 30 to 50 tiers.
- An average player (30 minutes, 4 days a week) should finish near the end. Simulate this before launch.
- About 60% of XP comes from normal play and 40% from missions.
- Give a reward every tier at the start, and put the best item last with a good one in the middle.
- Weekly missions stay open until the season ends, so late starters can catch up.
- The free track must be worth playing by itself.
- Show the end date everywhere, and never extend a "last chance" after selling it.

## Related skills

`roblox-quests`, `roblox-game-passes`, `roblox-live-ops`, `roblox-player-data`

## Official docs

- [Season pass design](https://create.roblox.com/docs/production/game-design/season-pass-design)
- [Passes](https://create.roblox.com/docs/production/monetization/passes)
