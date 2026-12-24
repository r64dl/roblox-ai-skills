---
name: roblox-analytics
description: Track funnels, economy and custom events with AnalyticsService, and read retention, session and revenue charts. Use when asking why players leave or what to improve.
license: MIT
metadata:
  category: publishing
---

# Analytics

```luau
local AnalyticsService = game:GetService("AnalyticsService")
local HttpService = game:GetService("HttpService")
local Track = {}

local ONBOARDING = { "Joined", "Moved", "FirstCoin", "FirstUpgrade", "FirstQuest" }

function Track.onboarding(player: Player, step: string)
	local index = table.find(ONBOARDING, step)
	if index then
		AnalyticsService:LogOnboardingFunnelStepEvent(player, index, step)
	end
end

function Track.earn(player: Player, amount: number, balance: number, reason: string)
	AnalyticsService:LogEconomyEvent(player, Enum.AnalyticsEconomyFlowType.Source, "Coins", amount, balance, Enum.AnalyticsEconomyTransactionType.Gameplay.Name, reason)
end

function Track.spend(player: Player, amount: number, balance: number, item: string)
	AnalyticsService:LogEconomyEvent(player, Enum.AnalyticsEconomyFlowType.Sink, "Coins", amount, balance, Enum.AnalyticsEconomyTransactionType.Shop.Name, item)
end

function Track.shopOpened(player: Player): string
	local session = HttpService:GenerateGUID(false) -- one id per visit to the shop
	AnalyticsService:LogFunnelStepEvent(player, "Shop", session, 1, "Opened")
	return session
end

return Track
```

- Server only, and only in published games. Studio sends nothing. Use "View Events" on the dashboard to check within minutes. Charts take about a day.
- Log **after** the action succeeded.
- Limits: 10 funnels, 100 steps each, 100 custom event names, 10 currencies, 3 custom fields, and 120 + 20 × players requests per minute in total.
- Put variations in custom fields, not in new event names.

## Reading the numbers

| Symptom | Look at | Likely cause |
| --- | --- | --- |
| Leaves within 3 minutes | Onboarding funnel | Slow loading, confusion, no early win |
| Low day 1 | First session length and end | No goal for tomorrow |
| Fine day 1, poor day 7 | Progression | Content ends, or a wall |
| Long sessions, no revenue | Shop funnel | Offers unseen or unattractive |
| Sudden drop | Errors, memory, crashes by device | A bad update |

Compare with the benchmarks for similar games on Creator Hub, not with generic numbers. Look at new players separately. Choose one number to improve every two weeks.

## Related skills

`roblox-configs-experiments`, `roblox-onboarding`, `roblox-game-design`, `roblox-marketing-measurement`

## Official docs

- [Analytics](https://create.roblox.com/docs/production/analytics)
- [Event types](https://create.roblox.com/docs/production/analytics/event-types)
- [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events)
- [Economy events](https://create.roblox.com/docs/production/analytics/economy-events)
- [Retention](https://create.roblox.com/docs/production/analytics/retention)
