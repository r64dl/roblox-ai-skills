# Action RPG: deeper design

## Data model

Definitions live in code. The profile holds only what the player owns.

```luau
export type Stat = "Strength" | "Vitality" | "Focus"

export type ItemDef = {
	slot: "Weapon" | "Armor" | "Charm",
	rarity: number,
	base: number,
	perk: string?,
}

export type ItemInstance = { uid: string, def: string, level: number, roll: number }

export type Profile = {
	version: number,
	level: number,
	xp: number,
	points: { [Stat]: number },
	items: { ItemInstance },
	equipped: { [string]: string },
	quests: { [string]: number },
	defeated: { [string]: number },
}

local function power(def: ItemDef, item: ItemInstance): number
	return def.base * (1 + item.level * 0.08) * (0.9 + item.roll * 0.2)
end

return { power = power }
```

Give each item a `uid` when it is created. It makes duplicates detectable and trading safe. Store the roll, not the final number, so a balance change applies to old items.

## Damage that stays readable

Use one formula and write it down: weapon power times skill power times a stat bonus, then reduced by armor with `damage * 100 / (100 + armor)`. This never reaches zero and never turns negative. Avoid stacking many separate multipliers, which is how one build ends up a hundred times stronger than the rest.

## Enemy kits

| Enemy | Teaches |
| --- | --- |
| Grunt | Basic timing |
| Shield bearer | Get behind or break the guard |
| Archer | Close the distance |
| Charger | Dodge sideways |
| Healer | Choose targets |

Two or three enemy types in one room create more decisions than a single stronger one. A boss needs three or four attacks, a change at half health, and one moment where the party must move together.

## Credit and loot

Give each player their own drop roll, so nobody races to grab. Require a small share of damage, and also count healing or blocking if you have support classes, or healers will earn nothing.

## Survivor variant

For a roguelite, attacks fire on a server timer and the choice moves to level-up cards. Draw enemies on the client from a server list of positions, because hundreds of humanoids will not run well. Offer three upgrades, pause only the chooser's danger briefly, and keep runs to 10 to 20 minutes.

## Content plan

Launch with 3 regions, 12 enemy types, 3 bosses, 3 weapon styles, 25 quests and about 40 items. Each region needs one secret that players will tell each other about. Write your own world, names and powers. If your idea borrows from a show or comic, read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines) and design original ones.

## Progression after the level cap

Add item upgrades with visible cost, challenge versions of bosses with new attacks, cosmetics earned only by feats, and weekly goals. Raising the cap every week makes all old content empty.

## Server size and social play

Open worlds work well at 12 to 30 players. Instanced missions fit 1 to 4. Let higher players help lower ones without stealing progress by scaling their damage down in early regions. Put trading in one safe place with a two-step confirm (`roblox-trading`).

## Performance

- Spawn enemies only near players and remove them when the area empties.
- Set network ownership of enemies deliberately, usually the server.
- Share one AI update loop instead of one script per enemy (`roblox-task-scheduling`).
- Turn on streaming for large maps (`roblox-streaming`).

## Touch, gamepad and accessibility

Use a large attack button with skills in an arc around it, plus a lock-on toggle. On gamepad map skills to face buttons with a shoulder modifier. Offer lower camera shake and flash, remappable keys and a choice of damage number size. Never require rapid tapping.

## First three updates

1. Fixes and a balance pass driven by boss completion data.
2. A new region with a boss and one weapon style.
3. A group activity for veterans, such as a three-phase raid.

## Checklist

- [ ] A new player wins a fight in the first minute.
- [ ] Every death has a visible cause.
- [ ] Two builds can both clear the hardest boss.
- [ ] Rewards cannot be claimed twice by rejoining.
- [ ] The server rejects skills the player has not unlocked.

## Quests that move the player

Write each quest to teach a place or a move. A first quest sends the player past the blacksmith, a later one asks them to defeat the shield bearer by striking from behind, and a third leads to the mouth of the next region. Keep the tracker to one line with a distance, and give a turn-in that does not require walking back when the next goal lies ahead. Daily quests should reuse whole regions, including early ones, so new players meet experienced ones.
