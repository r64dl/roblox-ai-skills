# Ability crafting: deeper design

## The trait model

Think in four layers, and let each ingredient change one or two.

| Layer | Examples | Set by |
| --- | --- | --- |
| Shape | Bolt, wave, pool, dash | First ingredient |
| Matter | Heat, frost, stone | Second ingredient |
| Behavior | Bounces, splits, lingers | Modifier slot |
| Look | Color, trail, sound | Both, mixed |

With order mattering, heat then wave differs from wave then heat, which doubles discoveries. Order only matters if the preview makes it obvious.

```luau
export type Shape = "Bolt" | "Wave" | "Pool" | "Dash"

export type Recipe = { shape: Shape, matter: string, modifier: string? }

local BUDGET = 100
local SHAPE_COST: { [Shape]: number } = { Bolt = 30, Wave = 45, Pool = 40, Dash = 35 }
local MODIFIER_COST: { [string]: number } = { Split = 25, Bounce = 15, Linger = 20 }

local function damageFor(recipe: Recipe): number
	local spent = SHAPE_COST[recipe.shape]
	if recipe.modifier then
		spent += MODIFIER_COST[recipe.modifier] or 0
	end
	return math.max(10, math.floor((BUDGET - spent) * 0.6))
end

return { damageFor = damageFor }
```

A power budget keeps balance automatic: every extra trick costs damage.

## Reactions between players

The second mechanic worth having is what happens when abilities meet. A frost pool hit by heat becomes steam that hides players. Wind over a fire pool spreads it. Keep a short table of reactions, resolve them on the server, and give each a sound and a name. Teams then invent combos you did not write.

## Discovery design

- Give the first four results for free so the loop is learned.
- Show how many results exist for each element, so the book invites completion.
- Offer a hint for essence after several repeats.
- Never remove a discovered result. If you rebalance, keep the name.
- A weekly featured recipe with a small challenge brings people back.

## Rolled variant

If abilities are rolled rather than built, publish the odds in the game, add a pity counter, make common results useful and let duplicates feed upgrades. Paid rolls must follow `roblox-paid-random-items`.

## Balance process

Log every cast, hit and defeat with the recipe key (`roblox-analytics`). Watch pick rate and win rate. Change the worst offender by one number each week and say what changed. A recipe nobody uses is also a bug.

## Content plan

| Release | Adds | New work |
| --- | --- | --- |
| Launch | 6 elements, 15 pairs | 6 visual kits |
| Update 1 | 1 element | 6 new pairs, mostly from traits |
| Update 2 | Modifier slot | 3 behaviors |
| Update 3 | Reactions | 5 rules |

Build visuals from reusable pieces: a core, a trail, an impact and a color pair. Hand make only the named results.

## Progression and social

Essence comes from fights, dummies and daily goals, with a small amount for losing. Titles for completing an element's page. A showcase wall where players display a favorite recipe. Trading elements tends to remove the discovery, so think hard before adding it.

## Performance traps

- Lingering pools stacking without a limit. Allow one or two per player.
- Split projectiles that split again.
- Particle effects from every ability at full rate on phones.
- Checking reactions between every pair of effects every frame.

## The arena around the recipes

The fight should not hide the craft. Show the name of a move over its caster for a second, so a defeated player learns what hit them and goes to make it. Keep a short history of the last abilities used against you, with their ingredients if you have unlocked them. Spawn areas block all abilities. A duel pad where both players see each other's three picks before the start rewards counter building.

## Controls

Three ability buttons in an arc on touch, face and bumper buttons on gamepad, number keys on keyboard. Aim shows a ground marker for pools and a line for bolts. The combine screen needs drag and tap both, and gamepad selection order.

## Accessibility

Elements need an icon as well as a color. Area effects show an outline. Provide reduced particle and flash settings, and readable recipe names.

## First three updates

1. Week 1: fix outlier recipes and improve hints.
2. Week 3: one element with all its pairs.
3. Week 6: reactions and a duel queue.

## Checklist

- [ ] Each pair plays differently in at least one way.
- [ ] The preview tells the truth.
- [ ] The server builds stats from recipe keys.
- [ ] Unlocked elements survive rejoining.
- [ ] Names and looks are your own.
