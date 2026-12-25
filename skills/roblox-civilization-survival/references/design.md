# Civilization games: deeper design

## Data model

```luau
export type BuildingDef = {
	id: string,
	minAge: number,
	cost: { [string]: number },
	health: number,
	produces: string?,
	perMinute: number?,
}

export type PlacedBuilding = { def: string, x: number, z: number, turn: number, health: number }

export type TownSave = {
	version: number,
	ownerUserId: number,
	name: string,
	age: number,
	stock: { [string]: number },
	buildings: { PlacedBuilding },
	savedAt: number,
}

local Farm: BuildingDef = {
	id = "Farm",
	minAge = 1,
	cost = { Wood = 40 },
	health = 120,
	produces = "Food",
	perMinute = 6,
}

return Farm
```

Store positions relative to the town hall. Then a saved town can be rebuilt on any free site. Filter the saved name again each time you show it to others.

## Persistence

Choose one of three. Towns that last for the server are simplest and suit raids. Towns saved to the founder and reloaded on a free plot suit peaceful builders. A permanent shared world needs cross-server ownership, conflict rules and careful locking (`roblox-datastores`, `roblox-memory-stores`), so do not start there.

## Production on one loop

Run a single tick every few seconds that sums each town's farms and mines and adds to stock, with a cap set by storage buildings. Never give each building its own loop. When a saved town loads, grant offline production from `savedAt`, capped at a few hours.

## Jobs

| Job | Action | Needs from others |
| --- | --- | --- |
| Farmer | Plant and harvest | Tools from the smith |
| Woodcutter | Fell trees | Food |
| Builder | Raise and repair | Materials in stock |
| Guard | Watch and fight | Armor, food |
| Trader | Carry goods between towns | A safe road |

Jobs work when they depend on each other. Let players switch with a short delay.

## Ages

Each age should add one building, one tool and one new problem: stone brings walls and also raiders with rams. Change the silhouette of the town hall every age so rivals can read progress from the hill.

## Leadership and fairness

Log stockpile withdrawals where members can see them. Limit how much one rank can take per minute. Let members vote to replace an absent or abusive leader. Give a lost player a way to join another town at once.

## Raids and safety

Raid only towns whose members are online, give new towns a shield, limit what can be stolen to a fraction and make walls repairable quickly. Losing a week of building to one night is the fastest way to lose a player.

## Content plan

Launch with 3 ages, 12 buildings, 5 jobs, 4 resources, 2 biomes and one world event such as a hard winter or a wandering merchant. Invent your own cultures. Do not copy the clans, villages or symbols of a show.

## Server size and social play

This type uses large servers, often 40 to 100. Test that size early. Six to ten towns can share such a map. Offer group chat features only through Roblox's own chat so filtering applies (`roblox-chat`).

## Performance

Player-built maps grow without limit unless you cap them. Set a building limit per town and per age, turn on instance streaming, merge decoration into few parts, and stagger raids' physics. Watch server memory during a long session.

## Touch, gamepad and accessibility

Building on a phone needs grid snap, rotate and confirm buttons. Make gather a hold, not repeated taps. Show town colors with a symbol too.

## First three updates

1. Anti-grief fixes and clearer goals.
2. A fourth age with one new threat.
3. Trade caravans between towns.

## Checklist

- [ ] A solo newcomer can eat, build and join within five minutes.
- [ ] No single action destroys a town.
- [ ] Player-named things are filtered.
- [ ] Part count stays under your budget after two hours.
- [ ] Roleplay moderation and reporting are planned (`roblox-moderation-bans`).

## Founding and joining

The first screen decides whether a newcomer stays. Offer two large choices, join a town or start one, and list open towns with age, member count and what they need, such as two farmers. A joiner should arrive at the hall with a starting tool and one marked task. A founder gets a short checklist: hall, fire, storage, field. If nobody is online to welcome a new member, a signboard in the hall can show the town's current goal, chosen by the leader from a fixed list, which needs no text filtering at all. Let anyone leave at any time, with a short wait before joining another town so that raids cannot be staged by switching sides.

## Events that bring towns together

A server-wide moment breaks up routine. A meteor lands between towns and holds rare stone, a trader arrives for ten minutes and buys one resource at double value, or winter doubles food use and makes trade suddenly worth it. Announce each early enough to plan, and make sure a small town can gain something without fighting a large one.
