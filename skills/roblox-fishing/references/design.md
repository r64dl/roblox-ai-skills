# Fishing: deeper design

## Data model

Keep one table of fish and one of rods, shared by server and client. The profile stores only names and numbers.

```luau
export type FishDef = {
	name: string,
	zone: string,
	rarity: string,
	weight: number,
	baseValue: number,
	minSize: number,
	maxSize: number,
	needs: { weather: string?, night: boolean? }?,
}

export type CaughtFish = { id: string, size: number, mutation: string? }

export type Profile = {
	version: number,
	coins: number,
	bag: { CaughtFish },
	index: { [string]: { count: number, best: number } },
	rods: { [string]: boolean },
	equippedRod: string,
	sinceRare: number,
}

local MUTATIONS: { [string]: number } = { Shiny = 1.5, Frozen = 2, Golden = 4 }

local function valueOf(def: FishDef, fish: CaughtFish): number
	local range = math.max(def.maxSize - def.minSize, 0.01)
	local sizeBonus = 1 + (fish.size - def.minSize) / range
	local mutation = if fish.mutation then MUTATIONS[fish.mutation] or 1 else 1
	return math.floor(def.baseValue * sizeBonus * mutation)
end

return { valueOf = valueOf }
```

Store the size, not the value, so you can rebalance prices later. Cap the bag, and save `sinceRare` so that leaving never resets pity.

## The fight

Three designs that work on every device:

| Fight | Input | Feels like |
| --- | --- | --- |
| Keep the bar on the fish | Hold to rise, release to fall | Steady focus, easy to learn |
| Line tension | Hold to reel, release when red | A real struggle, good for big fish |
| Timed taps | Tap when rings meet | Fast and rhythmic |

Give each species a movement style instead of only more health: a darter, a diver, a slow heavy puller. Players then recognise a fish before they see it. Rods should change the fight, with a wider bar, slower tension or faster progress, and never remove it.

For players who find timing hard, offer a slower assist mode with the same fish and the same odds. Do not rely on color alone for the danger zone; add a shape, shake or sound.

## Zones and the fish list

Plan each zone on one line before you build it:

| Zone | New idea | Signature fish | Gate |
| --- | --- | --- | --- |
| Village pond | Learn to cast and hook | Golden carp | None |
| River | Moving water carries the bobber | A leaping salmon type | Second rod |
| Coast | Boats, longer casts | A long, thin deep-water fish | Boat |
| Storm sea | Weather events, shared boss | A creature the server hunts together | Level and boat |
| Under the ice | Depth instead of distance | A glowing fish | Drill |

Each zone needs one common fish worth cooking or using, two that need special conditions, and one that people talk about. Write a one-line fact for each fish in the index. It is cheap, and collectors read them.

## Money flow

- Income per minute in a new zone should be about 1.6 to 2 times the zone before.
- A new rod costs 8 to 12 minutes of income at its zone.
- Sinks: bait, boat fuel, rod repairs or cosmetics. Without a sink, veterans have nothing to want.
- Contracts such as "bring three perch over 2 kg" move players back to old water.
- If fish earn money on a plot, offline income should stop after 8 to 12 hours.

Log the source and sink of every coin (`roblox-analytics`), then look at minutes per upgrade rather than totals.

## Making a server feel alive

- Announce only the top one or two rarities to the server, with the player's name and the fish size.
- A shared event every 20 to 30 minutes, such as a glowing school that needs several boats, brings strangers together.
- Records for biggest fish per server and per week give small players a chance. Use `roblox-leaderboards`.
- Leave places to sit together. Benches and docks matter here more than in most games.

Servers of 12 to 20 keep the water busy without crowding. A tycoon with plots usually works better at 5 to 8.

## Performance

- Bobbers, lines and splashes are client effects. The server keeps data, not moving parts.
- Draw the line with one `Beam`, and pool the splash emitters.
- Do not create a real fish for every swimmer. Use a few client-side shadows near the player.
- Turn on instance streaming for island maps (`roblox-streaming`).

## First three updates

1. Week 1: a balance pass from real data, five fish that need night or rain, and the bugs people reported.
2. Week 3: one new zone, one rod with a new fight rule, and a server boss.
3. Week 6: trading or an aquarium. Launch it after the economy has been stable for two weeks.

Seasonal fish should return every year. "Never again" fish create anger and trading scams.

## Checklist for a designer

- [ ] A new player lands a fish within 60 seconds of joining.
- [ ] The third catch looks or plays differently from the first.
- [ ] The next goal is visible at all times.
- [ ] Every fish can be found by a free player.
- [ ] Odds shown in the game match the table on the server.
- [ ] The game is still pleasant with sound off, and better with it on.
