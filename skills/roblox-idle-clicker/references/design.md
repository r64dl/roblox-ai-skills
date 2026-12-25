# Idle and clicker games: deeper design

## Curves

Costs grow by a factor per purchase while each generator adds a fixed amount, so each tier slows down and the next tier becomes attractive. Keep a spreadsheet of time to next purchase and look for gaps longer than a few minutes in the first hour.

```luau
export type Tier = { id: string, base: number, growth: number, rate: number }

local function bulkCost(tier: Tier, owned: number, amount: number): number
	local first = tier.base * tier.growth ^ owned
	return math.floor(first * (tier.growth ^ amount - 1) / (tier.growth - 1))
end

local SUFFIXES = { "", "K", "M", "B", "T", "Qa", "Qi" }

local function short(value: number): string
	local index = 1
	while value >= 1000 and index < #SUFFIXES do
		value /= 1000
		index += 1
	end
	local text = if index == 1 then tostring(math.floor(value)) else string.format("%.2f", value)
	return text .. SUFFIXES[index]
end

return { bulkCost = bulkCost, short = short }
```

Normal numbers hold whole values exactly only to about nine quadrillion. Past that, small additions vanish. That is often acceptable for display, but if your design goes far beyond, store a mantissa and exponent and test saving it.

## Milestones

Every 25 copies of a generator can double it. This creates a short term goal for old purchases and makes players compare. Show the next milestone as a bar on the button.

## Offline earnings

```luau
local MAX_AWAY, RATE = 8 * 3600, 0.5

local function offline(perSecond: number, savedAt: number, now: number): number
	local away = math.clamp(now - savedAt, 0, MAX_AWAY)
	return math.floor(perSecond * away * RATE)
end

return offline
```

Show the result in one clear popup with the time away. It is a reason to come back, so keep it honest.

## Rebirth and further layers

A rebirth resets coins and generators and gives a multiplier based on how far the player got, often a root of total earnings so that waiting longer helps less and less. Preview the gain before confirming. After a few rebirths, add one new rule, such as a second currency bought with rebirth points or a generator that feeds another. New rules keep players longer than larger numbers.

## Using the number

Many games of this type let the number do something: jump higher, break a wall, win a race. A gate that shows the needed value gives a goal that is easier to feel than a price tag.

## Pacing the first session

Plan the first twenty minutes on paper. In minute one the player clicks and buys the first upgrade. By minute three a generator earns alone, so the hand can rest. By minute eight a second generator overtakes clicking, and by minute fifteen a milestone changes the scene. The first rebirth preview should appear before the player is ready for it, as something to aim at. After each step, ask what the player is waiting for. If the answer is only a bigger number, add a visible unlock at that point.

Clicking should stay useful later. A short combo meter, a golden object that appears now and then, or a click bonus equal to a few seconds of income keeps active players ahead of idle ones without punishing either.

## Content plan

- Launch: eight generators, twenty upgrades, one rebirth, three areas.
- Weekly: one area or a small layer.
- Events: a temporary currency with its own short tree, returning each year.

## Server size and social play

Ten to twenty players gives company and comparison. A leaderboard of total earned, a shared click goal that boosts the whole server and visible pets make others matter. See `roblox-leaderboards`.

## Performance

- Batch clicks a few times a second.
- Update labels at most ten times a second and tween the digits on the client.
- Pool the floating plus numbers and cap how many are on screen.
- Do not replicate every player's effects to everyone.

## Controls

Tapping anywhere outside buttons should count on touch, with buy buttons at least a thumb wide. On gamepad, one face button clicks, and shoulder buttons switch shop tabs. Holding to click at a capped rate spares hands and should be offered to everyone.

## Accessibility and safety

Reduce screen shake and flashes by setting. Avoid designs that punish a player for closing the game. Random pets or boosts bought with Robux, directly or through a bought currency, must follow `roblox-paid-random-items`.

## First three updates

1. Week 1: remove the longest waits seen in analytics (`roblox-analytics`).
2. Week 3: a new layer.
3. Week 6: a limited event.

## Checklist

- [ ] First purchase in under 15 seconds.
- [ ] Income correct after lag and rejoin.
- [ ] Click rate limited on the server.
- [ ] Rebirth shows what it gives.
