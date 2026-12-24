---
name: roblox-economy-balance
description: Balance in-game currency with sources, sinks, pricing curves and inflation checks. Use when progression is too fast, too slow, or everyone has too much money.
license: MIT
metadata:
  category: monetization
---

# Economy balance

Price everything in **time**. First set how many coins an average player earns per minute, then set prices by how many minutes something should take.

## Process

1. List every source (quests, kills, daily, offline) and sink (upgrades, repairs, fees, cosmetics).
2. Estimate income per minute for a casual, an average and a dedicated player.
3. Fill a table of milestones with target times.
4. Simulate before release.

```luau
--!strict
-- Greedy simulation: always buy the upgrade that pays back fastest
type Upgrade = { name: string, cost: number, growth: number, income: number, owned: number }

local function simulate(upgrades: { Upgrade }, startIncome: number, minutes: number): { string }
	local cash, income, log = 0, startIncome, {}
	for second = 1, minutes * 60 do
		cash += income
		local best: Upgrade?, bestPayback = nil, math.huge
		for _, upgrade in upgrades do
			local payback = upgrade.cost * upgrade.growth ^ upgrade.owned / upgrade.income
			if payback < bestPayback then
				best, bestPayback = upgrade, payback
			end
		end
		if best then
			local price = best.cost * best.growth ^ best.owned
			if cash >= price then
				cash -= price
				best.owned += 1
				income += best.income
				table.insert(log, string.format("%5.1f min  %s #%d  income %d/s", second / 60, best.name, best.owned, income))
			end
		end
	end
	return log
end

for _, line in simulate({
	{ name = "Pickaxe", cost = 20, growth = 1.15, income = 1, owned = 0 },
	{ name = "Cart", cost = 250, growth = 1.18, income = 8, owned = 0 },
}, 1, 10) do
	print(line)
end
```

Look for long gaps with nothing to buy, and moments where everything becomes affordable at once.

## Signs of trouble

| Symptom | Cause | Fix |
| --- | --- | --- |
| Everyone is rich | Too few late sinks | Cosmetics, rerolls, prestige, trade fee |
| New players quit at a wall | A cost jump | Smooth the curve, add a quest reward |
| One activity dominates | It pays far better per minute | Bring rates within about 20% |
| Traded prices explode | Currency enters faster than it leaves | Tax trades 5 to 10%, limit bot income |

## Rules

- Two currencies are enough: an earned one, and a premium one that can also be earned slowly.
- Never cut what players already own. Lower future income or add sinks.
- Log every gain and spend with `AnalyticsService:LogEconomyEvent`, or you will be guessing.
- Keep the values in configs, so you can tune them live.

## Related skills

`roblox-price-strategy`, `roblox-analytics`, `roblox-simulator`

## Official docs

- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
- [Economy events](https://create.roblox.com/docs/production/analytics/economy-events)
