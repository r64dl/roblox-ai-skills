# Forge and mining: deeper design

## Data model

```luau
export type OreDef = {
	id: string,
	layer: number,
	hardness: number,
	power: number,
	value: number,
	trait: string?,
	color: Color3,
}

export type Forged = {
	id: string,
	shape: string,
	damage: number,
	quality: number,
	trait: string?,
	ores: { [string]: number },
}

export type Profile = {
	version: number,
	coins: number,
	pickTier: number,
	sack: { [string]: number },
	sackSize: number,
	items: { Forged },
	discovered: { [string]: boolean },
	pendingForge: { [string]: number }?,
}

local function canMine(pickTier: number, ore: OreDef): boolean
	return pickTier >= ore.hardness
end

return { canMine = canMine }
```

Save `pendingForge` when ore is taken, and clear it when the item is granted. On join, return any ore still pending, so a crash never eats a rare batch.

## Ore design

Give each layer one workhorse ore, one rare ore and one with a trait. The color should carry into the finished blade, so a player can read another's weapon across a room. Traits should change behavior: burning deals damage over time, chilling slows, heavy knocks back, light swings faster. Cap traits at one or two per item.

## Shape from the batch

Let the amount of ore decide the shape family: few units make a dagger, more make a sword, the most make a hammer. Show the probability of each shape for the chosen amount. This creates a real decision, spend everything on one big item or make two small ones.

## Mining

Rocks are server objects with health. Check distance, pick tier and swing cooldown on each hit, pay ore to the player who did the damage, and respawn after 20 to 60 seconds. For a fully diggable world, store only removed blocks and generate the rest from a seed (`roblox-procedural-generation`).

## Alternative minigames

| Step | Input | Note |
| --- | --- | --- |
| Heat | Hold bellows inside a band | Forgiving, easy on touch |
| Pour | Tilt and stop at a line | Short and tense |
| Hammer | Tap on the beat | Add sparks and a ring on every hit |

Offer an auto forge at average quality once a player has made a shape several times.

## Economy

Coins come from selling ore and items. Sinks are picks, sack size, anvil upgrades, mine passes to deeper layers and cosmetics. A forged item should usually sell for more than its ore, by a margin small enough that forging junk all day is not the best income. Track both (`roblox-analytics`).

## Orders variant

Customers ask for a shape, a trait and a minimum quality for a premium price. Three open orders give direction without any combat system, and a shared town order lets friends contribute.

## Server size and social play

6 to 15 players around one forge area. Show a finished rare item above the anvil for a moment so others see it. Friends in a shared mine can grant each other a small bonus.

## Performance

Block mines are the main cost. Spawn only blocks next to open space, reuse parts and collapse far layers. Keep spark and chip effects on the client.

## Controls and accessibility

Mining should be hold to swing. The beat needs a shrinking ring and a sound, so either one is enough. Provide a relaxed timing mode, and do not use color alone to tell ores apart.

## First three updates

1. Economy fixes from where players stall.
2. A new layer with two ores and one trait.
3. A second shape family, such as armor or tools.

## Checklist

- [ ] The same ore mix gives a predictable power range.
- [ ] A new pick opens something visible.
- [ ] No ore is lost to disconnects.
- [ ] The sack fills before mining gets boring.
- [ ] Odds shown before forging match the server.

## Teaching the mix

New players should learn the rule of majorities by seeing it. On the crucible screen, show the average power, the trait that will appear and how many more units of one ore would be needed to change it. A small recipe book records every mix the player has tried, with the best quality reached, which turns experiments into progress. Start with two ores so the first choice is simple, then add a third when the second layer opens. Name the finished item from its shape and main ore, and let the player lock favorites so they are never sold by a sell-all button. If you let players type a custom name, filter it before anyone sees it (`roblox-text-filtering`).

## Keeping the deep layers worth it

Deeper rocks should pay more per swing and also look and sound different. Add one hazard per layer, such as falling stone or heat, that better gear handles. A lift back to the anvil, unlocked at each depth, keeps travel from eating the session.
