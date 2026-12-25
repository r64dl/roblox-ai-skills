# Map conquest and nation games: deeper design

## Economy

```luau
export type Nation = { money: number, factories: number, forts: { [string]: boolean }, provinces: number }

local COSTS: { [string]: number } = { Factory = 500, Fort = 300 }

local function income(nation: Nation): number
	local land = 10 * nation.provinces ^ 0.85
	return math.floor(land + 25 * nation.factories)
end

local function buildCost(kind: string, owned: number): number?
	local base = COSTS[kind]
	return if base then math.floor(base * 1.35 ^ owned) else nil
end

return { income = income, buildCost = buildCost }
```

The power below 1 means each new province adds a little less, which slows the leader without a visible penalty. Rising building costs do the same job.

## Choices that matter

- Factory: more money later, nothing now.
- Fort: one border becomes hard to take.
- Port: attack across water, open to raids.
- Research: pick one of two branches per tier, so nations differ.

If one choice is always right, change its numbers or remove it.

## Brakes on the snowball

- Unrest: freshly taken land produces less for a minute.
- Supply: attacks far from the capital lose strength.
- Alliance limits, so half the server cannot join one side.
- A defender bonus that rises when a nation is very small.

## Diplomacy

Use fixed actions: offer truce, ask for alliance, send troops, send money, declare war. Each has a timer and a clear on-screen state. Breaking a truce should be possible but announced, with a short delay before the attack. It keeps drama without typing. Limit gifts so alternate accounts cannot feed a main one.

## Bots

A simple bot checks each border every few seconds, attacks the weakest neighbor when it has clearly more troops and builds with spare money. Add personalities, such as cautious or greedy, so players can read them. Bots keep a server alive at any hour.

## Maps

Draw provinces as flat meshes or UI shapes with an id on each and a neighbor list in a module. Check at server start that every link is listed on both sides. Invent continents with memorable names. Include chokepoints, a rich center and safe corners of different value.

## Eliminated players

Offer joining as an ally's general, taking over a rebel region after a delay or watching with a next round vote. Never leave them staring at a result screen for twenty minutes.

## Moderation

Map games gather painted flags, custom names and political arguments. Offer preset flags and emblems rather than free painting where you can. If painting exists, provide report and clear tools and keep a log. Filter every name each time it is shown to others, and give private server owners controls (`roblox-moderation-bans`).

## Server size

Real time rounds suit 8 to 24 humans with bots filling the rest. Roleplay maps can hold more, with staff rules.

## Performance

Do not create a part per troop. Show numbers, and a few moving dots on attack as client effects. Batch updates, and redraw only changed provinces.

## Controls

| Action | Mouse | Gamepad | Touch |
| --- | --- | --- | --- |
| Pan and zoom | Drag, wheel | Left stick, triggers | Drag, pinch |
| Select | Click | A on a cursor that snaps | Tap |
| Change share | Scroll or 1 to 3 | Bumpers | Three large buttons |
| Cancel | Right click | B | Tap empty sea |

## Accessibility

Color palettes safe for color vision differences, patterns per nation, large numbers and an option to slow bot rounds.

## Ending a round

A conquest round that drags is worse than a short one. Announce a land leader when someone passes 40 percent so others can unite, speed up growth in the last five minutes and end on a timer with the largest nation as winner. Show a summary with land over time, largest battle and best ally. Start the next map within 30 seconds and let players vote between two.

## Teaching a first round

New players freeze in front of a map. Highlight one weak neighbor, ask for one attack, then explain growth after they have seen their number rise. Introduce buildings only when they can first afford one, and diplomacy only when a human borders them.

## First three updates

1. Week 1: balance, leader brake and clearer attack alerts.
2. Week 3: a second map and truce tools.
3. Week 6: era or theme variant with its own units, keeping rules familiar.

## Checklist

- [ ] First conquest within 30 seconds.
- [ ] The win condition is always visible.
- [ ] Eliminated players have something to do.
- [ ] Orders are checked for ownership and adjacency.
- [ ] Typed names are filtered.
