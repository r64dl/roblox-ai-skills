# Dungeon crawlers: deeper design

## Data model

```luau
export type Tier = { name: string, health: number, damage: number, extraAttack: boolean, loot: number }

export type DungeonDef = {
	id: string,
	rooms: number,
	boss: string,
	requiredPower: number,
	drops: { { item: string, weight: number } },
}

export type RunState = {
	seed: number,
	dungeon: string,
	tier: number,
	members: { number },
	cleared: number,
	paid: { [number]: boolean },
}

local TIERS: { Tier } = {
	{ name = "Normal", health = 1, damage = 1, extraAttack = false, loot = 1 },
	{ name = "Hard", health = 1.8, damage = 1.4, extraAttack = true, loot = 2 },
	{ name = "Nightmare", health = 3, damage = 1.9, extraAttack = true, loot = 3 },
}

return TIERS
```

Store `paid` by user id so a player who rejoins cannot receive the chest twice. Save the drop to the profile before showing the reveal.

## Passing the party along

The lobby reserves a server, teleports the party and hands over the dungeon id and tier. Teleport data travels through the client, so treat it as a request: the run server should check each member's saved power against the requirement, or read the party from a MemoryStore entry the lobby wrote (`roblox-memory-stores`). Retry failed teleports and put the party back together if one member fails.

## Boss design

| Attack | Warning | Answer |
| --- | --- | --- |
| Slam circle | Ring on the floor fills up | Step out |
| Line charge | Boss turns and glows | Move sideways |
| Summon | Boss raises its arm | Split targets |
| Room wide burst | Long chant and safe zones appear | Stand in a zone |

Drive the boss as a state machine on the server: idle, warn, strike, recover. The recover state is the party's reward window. Send the client the attack name and start time so effects line up (`roblox-enemy-ai`).

## Roles without forcing them

Tank, healer and damage roles make raids social, but a game that needs a healer strands players who cannot find one. Give every class a small way to survive, and let roles make runs faster and safer.

## Roguelite variant

Drop the persistent gear and offer a choice of three boons after each room. Pick the offers from the run seed so reconnecting does not reroll them. Give a small permanent currency for depth reached, spent on new starting options rather than raw damage.

## Content plan

Launch with 2 dungeons of 10 rooms each in the pool, 6 enemy types, 2 bosses and 3 tiers. One well made room with a gimmick (rising water, moving walls, a lever pair) is worth five plain ones. A new dungeon should change the floor and the light, not only the textures.

## Progression

Item level gates tiers, upgrades use duplicate drops, and a pity counter guarantees the boss weapon after a set number of clears. Show that counter. Weekly first-clear bonuses give a reason to return without demanding daily play.

## Server size and performance

Run servers hold the party only. Lobbies work at 20 to 40. Remove cleared rooms behind a closed door, keep live enemies under about 25, pool damage numbers and draw hit effects on clients.

## Touch, gamepad and accessibility

Auto aim at the nearest enemy in front, with a tap to switch. Keep dodge as a big separate button. Show floor warnings with a shape that fills, not only red. Offer reduced flashes and shake. Do not require voice: add pings for "here", "help" and "ready".

## First three updates

1. Fix the rooms where players get stuck, using death and quit positions.
2. A new dungeon with one new mechanic.
3. A four-player raid with a title for the first clear each week.

## Checklist

- [ ] A solo player can finish the first dungeon.
- [ ] A full run is possible on a phone.
- [ ] No seed produces an unwinnable floor.
- [ ] Rejoining never duplicates rewards.
- [ ] Every boss hit that lands was announced.

## Room kit rules

Agree on a small contract so anyone on the team can add rooms: one floor part as the primary part, doors at both ends on the same height, spawn attachments at least 15 studs from the entrance, and no drop a player cannot climb back from. Write a short check that runs in Studio and lists rooms that break the contract. Vary the silhouette inside that box with pillars, bridges and raised ledges, because a floor of identical rectangles reads as one room repeated. Mix fight rooms with a quiet one now and then, where the party can compare drops and breathe before the boss.
