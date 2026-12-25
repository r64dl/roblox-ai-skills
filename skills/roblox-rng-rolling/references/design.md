# Roll for rarity games: deeper design

## Data

```luau
export type Rarity = "Common" | "Rare" | "Epic" | "Legendary" | "Secret"

export type ItemDef = {
	id: string,
	oneIn: number,
	rarity: Rarity,
	power: number,
	needs: string?,
}

export type Save = {
	version: number,
	rolls: number,
	sinceRare: number,
	items: { [string]: number },
	index: { [string]: boolean },
	equipped: string?,
	boosts: { [string]: number },
}

local function boostLeft(save: Save, name: string, now: number): number
	return math.max((save.boosts[name] or 0) - now, 0)
end

return boostLeft
```

Store counts, not one record per roll. Store boost end times, so they survive a rejoin.

## Sinks for duplicates

Without a use for copies, roll 500 is waste. Crafting is the usual answer: several copies plus a material become a gear piece that raises luck or speed. Recipes give common results a reason to exist.

```luau
type Recipe = { needs: { [string]: number }, gives: string }

local function craft(items: { [string]: number }, recipe: Recipe): boolean
	for id, count in recipe.needs do
		if (items[id] or 0) < count then
			return false
		end
	end
	for id, count in recipe.needs do
		items[id] -= count
	end
	items[recipe.gives] = (items[recipe.gives] or 0) + 1
	return true
end

return craft
```

The check and the removal happen with no yield between them, so a double click cannot spend twice. If crafted gear raises luck and any ingredient came from paid rolls, treat its effect as part of the odds you disclose.

## Luck arithmetic

Decide how boosts combine and write it in the game. Adding them keeps numbers sane, multiplying them explodes. Cap total luck. Because the check runs from the rarest entry down, very high luck can push common results to zero, which should be intended and visible in the odds window.

## The reveal

Scale the drama with rarity: a flash for common, a slow build for legendary. Never fake a near miss by showing a rare result sliding past that was not rolled. The animation should begin after the server answers, so it can never disagree.

## Using what you roll

Give results jobs. Army units guard a base and take areas. Plants earn coins on a plot. Auras open doors to places that need a certain rarity. Players then care which item they have, not only how rare it is.

## Pacing the chase

Work out expected waiting time before launch: rolls per minute times the chance gives how often one player sees a result. A 1 in 5,000 item at 25 rolls a minute arrives about every three hours and twenty minutes for one player, but every ten minutes somewhere on a server of twenty. That second number is what creates chat and envy, so tune both. Fill the gaps between rarities so there is always a next target within reach, and give each new player a short luck bonus that is stated on screen and included in their odds window.

Progress should come from more than luck. Index page rewards, craft recipes and area unlocks move forward with every roll, so an unlucky session still counts.

## Content plan

- Launch: 40 items, ten crafts, an index with rewards per page, one second area with its own table.
- Each update: a handful of items with a theme, and one recipe using old ones.
- Weather or night windows with a few exclusive items. Keep them returning.

## Server size and social play

Fifteen to twenty-five players gives plenty of reveals to watch. Announce only the rarest results. A visible equipped item over each character is the reward for rolling. Trading changes the whole economy, needs logs and safeguards, and paid items may not be tradable for some players (`roblox-trading`).

## Performance

- Attach effects on each client from an item id, not replicated emitters.
- Offer a low effects setting and limit other players' auras by distance.
- Auto roll is one request per cooldown, never a tight client loop.

## Controls

A large roll button works on every device. Map roll and auto roll to gamepad face buttons, and make menus reachable with the stick selection.

## Accessibility

Add a setting that removes flashes and camera shake from reveals. Rarity needs a word and a shape, not color alone. Sound should not be the only sign of a rare result.

## First three updates

1. Week 1: fix dry spells found in data, add five items.
2. Week 3: crafting tier two and an area.
3. Week 6: a timed event table with posted odds.

## Checklist

- [ ] Displayed odds come from the rolling code.
- [ ] Pity and boosts are saved.
- [ ] Restricted players cannot use paid random features.
- [ ] Every item has a use.
- [ ] No animation shows results that were not possible.
