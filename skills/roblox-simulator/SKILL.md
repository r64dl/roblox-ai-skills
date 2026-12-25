---
name: roblox-simulator
description: Build clicker, pet and incremental simulators with exponential growth, zones, rebirths and big-number formatting. Use for simulators, incremental or idle games.
license: MIT
metadata:
  category: genres
---

# Simulator

## Loop

Click or collect, sell, buy an upgrade, reach the next zone, rebirth, and repeat with a multiplier. The first upgrade should come within 20 seconds.

## Formulas

```luau
--!strict
local Growth = {}
local SUFFIXES = { "", "K", "M", "B", "T", "Qa", "Qi", "Sx", "Sp", "Oc", "No", "Dc" }

function Growth.cost(base: number, rate: number, owned: number): number
	return math.floor(base * rate ^ owned)
end

-- total for buying several at once
function Growth.bulkCost(base: number, rate: number, owned: number, amount: number): number
	return math.floor(base * rate ^ owned * (rate ^ amount - 1) / (rate - 1))
end

function Growth.format(value: number): string
	if value < 1000 then
		return tostring(math.floor(value))
	end
	local tier = math.min(#SUFFIXES - 1, math.floor(math.log10(value) / 3))
	local scaled = value / 1000 ^ tier
	if scaled >= 1000 then
		return string.format("%.2e", value)
	end
	local decimals = if scaled < 10 then 2 elseif scaled < 100 then 1 else 0
	local factor = 10 ^ decimals -- round down, so 999,999 never shows as 1000K
	return string.format(`%.{decimals}f`, math.floor(scaled * factor + 1e-9) / factor) .. SUFFIXES[tier + 1]
end

function Growth.offline(perSecond: number, secondsAway: number, capHours: number): number
	return perSecond * math.clamp(secondsAway, 0, capHours * 3600) * 0.5
end

print(Growth.format(1234), Growth.format(56_780_000), Growth.cost(10, 1.15, 20))
return Growth
```

- Cost growth of 1.07 to 1.15 per level for frequent upgrades, and 5 to 10 times per zone.
- Numbers above 2^53 lose exact units, which is harmless for display. Beyond about 1e308 you need a big-number library.
- Combine bonuses in groups: add inside a group (pets), multiply between groups (rebirth × pass × event).

## Clicks

The client animates each click. The server counts, with a limit of around 15 to 20 clicks per second per player. Include auto-click, free or earned, for the sake of players' hands.

## Collectibles

Spawn as data on the server, and draw them on the client. On collect, the server checks distance and that the item still exists. Hundreds of physical coins with `Touched` will lag.

## Keep it fresh

A new zone or pet set every 1 to 2 weeks, limited events, trading, leaderboards, index completion rewards, and a goal always just out of reach.

## Go deeper

Forty real games with numbers and links are in `references/games.md`. For one exact style, open: `roblox-speed-incremental`, `roblox-pet-collecting`, `roblox-garden-growing`, `roblox-mining-digging`, `roblox-strength-training`, `roblox-rng-rolling`, `roblox-idle-clicker`, `roblox-fishing`.

## Related skills

`roblox-pets`, `roblox-economy-balance`, `roblox-loot-tables`, `roblox-paid-random-items`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Rewarded Video Playbook: Incremental Sim](https://create.roblox.com/docs/production/promotion/rewarded-video-playbooks/incremental-sim)
