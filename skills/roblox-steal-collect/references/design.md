# Steal and defend collection games: deeper design

## Item data

```luau
export type ItemDef = {
	id: string,
	rarity: string,
	price: number,
	income: number,
}

export type Owned = { uid: string, id: string, mutation: string?, safe: boolean }

export type Save = {
	version: number,
	coins: number,
	stands: { [string]: Owned },
	rebirths: number,
}

local MUTATION: { [string]: number } = { Golden = 2, Frost = 3 }

local function income(def: ItemDef, owned: Owned): number
	return def.income * (if owned.mutation then MUTATION[owned.mutation] or 1 else 1)
end

return income
```

A unique id per copy lets you log every move and find duplicates.

## Loss that players accept

This is the design problem of the genre. Pick several of these and state them in the game:

- Nothing can be stolen while the owner is offline.
- One or two safe stands that can never be raided.
- A recovery window: hit the thief and the item snaps home.
- A short shield after being robbed.
- Protection against much weaker players being targeted.
- An option of private or peaceful servers.

The victim must always have had a chance to act. An alert that arrives as the thief leaves the base gives that chance.

## Defense

Locks are the basic tool. Add layers with choices: a slower door, a guard creature, a noise trap. A harmless bat or push that makes the thief drop the item is more fun than damage. Cap stacked defenses so raids remain possible.

```luau
local hits: { [Player]: number } = {}

local function canSwing(player: Player, now: number): boolean
	if now - (hits[player] or 0) < 1.2 then
		return false
	end
	hits[player] = now
	return true
end

return canSwing
```

Clear the entry on PlayerRemoving, and check range on the server before anything drops.

## Guardian version

Each zone has creatures that sleep and wake. Taking an item starts a chase with a path back that players can read. Faster training on a treadmill opens farther zones, which gives a second progress line next to income. Make guardians return home after a miss.

## Getting new items

A conveyor of items for sale in the middle of the map creates races and shared excitement. Announce rare spawns with a countdown. If spawns are random and can be bought or rerolled with Robux, odds must be shown.

## Economy and rebirth

Price each item at its income times a payback time, and stretch the payback as rarity rises. If a rare item pays for itself in seconds, theft stops mattering because replacement is trivial. If it takes a day, losing it ends the session. Somewhere between a few minutes and half an hour suits most tiers.

Rebirth takes coins and most items, then adds a stand, an income multiplier and access to new rarities. Let the player keep the safe stand through it, so there is always one treasure that stays. Show what is needed for the next rebirth on the plot sign, where neighbors can see it too.

Watch for the two signs of a broken economy: a few bases holding most of the rare items, and new players who leave within a minute of their first loss. Both are easy to log and worth checking each week.

## Onboarding

In the first two minutes a new player should get one item for free, place it, collect its first coins and see the shield timer. Explain stealing only after that, with a practice target that belongs to no real player. A sign on the plot can count down the shield, so its end is never a surprise. Point the arrow to the lock button before the shield runs out, and let the first lock be free.

## Content plan

- Launch: 25 items in six rarities, plots, locks, one rebirth.
- Weekly: a few items and one mutation event.
- Use your own creatures. Do not borrow meme characters or brands that belong to others.

## Server size and social play

Five to eight players is typical, few enough to know each rival. Friends should be able to mark each other as allies so raids are a choice between strangers.

## Performance

- Income is calculated once a second from data, not per item scripts.
- Animate display creatures on clients.
- Show the carried item as a welded, massless model that cannot collide.

## Controls

One prompt steals, with a short hold so a passing tap does not grab. Buttons for swing and lock sit apart on touch. Keep prompts from overlapping on crowded stands.

## Accessibility

Alerts need sound, text and a screen edge arrow. Mark rarity by name as well as color.

## First three updates

1. Week 1: fix any duplication and tune protection from quit data.
2. Week 3: new zone or items and a mutation.
3. Week 6: allies, then consider trading (`roblox-trading`).

## Checklist

- [ ] An item can never exist twice.
- [ ] Offline players lose nothing.
- [ ] New players have time before anyone can rob them.
- [ ] Every theft can be seen and answered.
