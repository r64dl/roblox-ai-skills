---
name: roblox-daily-rewards
description: Add daily login rewards, streaks, playtime rewards and promo codes that cannot be claimed twice. Use to bring players back or to run social media codes.
license: MIT
metadata:
  category: systems
---

# Daily rewards

```luau
--!strict
type Data = { lastClaimDay: number, streak: number, codes: { [string]: boolean } }
local REWARDS = { 100, 150, 200, 300, 400, 600, 1000 }

local function today(): number
	return os.time() // 86400 -- UTC day, from the server's clock
end

local function claimDaily(data: Data): number?
	local day = today()
	if data.lastClaimDay == day then
		return nil
	end
	local missed = day - data.lastClaimDay - 1
	if missed <= 0 then
		data.streak += 1
	elseif missed > 1 then -- one missed day is forgiven, and the streak waits
		data.streak = 1
	end
	data.streak = math.max(1, data.streak)
	data.lastClaimDay = day
	return REWARDS[(data.streak - 1) % #REWARDS + 1]
end

type Code = { coins: number, expires: number? }
local CODES: { [string]: Code } = { RELEASE = { coins = 500, expires = 1893456000 } }

local function redeem(data: Data, input: unknown): (boolean, string)
	if typeof(input) ~= "string" or #input > 32 then
		return false, "Invalid"
	end
	local key = string.upper((string.gsub(input, "%s", "")))
	local code = CODES[key]
	if not code then
		return false, "Invalid"
	end
	if code.expires and os.time() > code.expires then
		return false, "Expired"
	end
	if data.codes[key] then
		return false, "AlreadyUsed"
	end
	data.codes[key] = true
	return true, `+{code.coins} coins`
end

print(claimDaily, redeem)
```

- Keep codes in a server module or in `ConfigService`. Codes in `ReplicatedStorage` can be read by anyone.
- Rate-limit redemption, so codes cannot be guessed.
- Check Roblox's current rules before rewarding actions off the platform, such as follows or likes.
- Playtime rewards count seconds on the server and reset at the daily change. Ignore idle players.
- Opt-in notifications (`ExperienceNotificationService`) can tell players when something they care about is ready. Send few, and make each useful.
- Show tomorrow's reward. Forgive a missed day. Punishing streaks makes people quit once broken.

## Related skills

`roblox-player-data`, `roblox-battle-pass`, `roblox-onboarding`

## Official docs

- [LiveOps essentials](https://create.roblox.com/docs/production/game-design/liveops-essentials)
- [Experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications)
