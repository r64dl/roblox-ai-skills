# Strategy bases and armies: deeper design

## Data model

Separate what a thing is (shared definitions) from what exists right now (server state) and what is saved (profile).

```luau
export type UnitDef = {
	name: string,
	class: "infantry" | "cavalry" | "ranged" | "siege",
	cost: number,
	supply: number,
	hp: number,
	damage: number,
	range: number,
	speed: number,
	reload: number,
}

export type BuildingDef = {
	name: string,
	cost: number,
	hp: number,
	footprint: Vector2,
	income: number?,
	trains: { string }?,
	supplyGiven: number?,
}

export type Placed = { kind: string, cellX: number, cellZ: number, turn: number, level: number }

export type Profile = {
	version: number,
	coins: number,
	layout: { Placed },
	unlocked: { [string]: boolean },
	trophies: number,
	shieldUntil: number,
}

local STRONG: { [string]: string } = {
	infantry = "cavalry",
	cavalry = "ranged",
	ranged = "infantry",
}

local function damageAgainst(attacker: UnitDef, defender: UnitDef): number
	return if STRONG[attacker.class] == defender.class then attacker.damage * 1.5 else attacker.damage
end

return { damageAgainst = damageAgainst }
```

Save grid cells and a turn number, not CFrames. The layout then loads correctly on any plot, and you can move the plots later. Do not save soldiers in the field. Save unlocks and buildings, and let armies be rebuilt.

## Economy

Use one resource at first. Add a second only when it forces a different choice, such as metal that only mines on contested ground give.

- A collector should pay for itself in 60 to 120 seconds early and several minutes later.
- Each new tier of building costs about 3 to 5 times the one before.
- Upkeep for large armies, or a supply cap, keeps the leader from running away.
- Give the losing player something: cheaper rebuilds or a defense bonus inside their own walls.

For every upgrade, write down how long it takes to earn at the income a player will have then. Fix any step longer than about ten minutes in a first session.

## Orders that feel good

Four orders are enough: move, attack move, hold and return home. Show a marker where the order landed within one frame, on the client, before the server answers. Play a short reply sound that differs per unit type. A squad that answers feels alive even with stiff models.

A simple state for each squad helps debugging: idle, marching, fighting, retreating. Draw it above the squad in your test place.

## Raiding and fairness

If bases persist, decide these before you build raids:

| Question | A fair answer |
| --- | --- |
| Who can be attacked | Players within a similar base level |
| What is lost | A slice of stored money only |
| What happens after | A shield that lasts until the player has had time to rebuild |
| Offline bases | Defended by their layout, with a replay or summary on return |
| Alliances | Small, with no damage between members |

For offline raids, load a copy of the defender's saved layout into a separate arena. Never write damage back to their profile except the agreed loss, and apply that loss with `UpdateAsync` so two raids cannot double it (`roblox-datastores`).

## Content plan

Launch with 6 units, 10 buildings and one map. Each new unit should answer a problem: walls need siege, archers need fast cavalry, cavalry needs spears. A unit that answers nothing is a skin and should be sold or earned as one.

Maps matter more than units. A river with two bridges, a central hill and a side path give three plans on one small map.

## Conquest variant

For nation games, the unit is a region, not a soldier. Each region holds an owner and a troop number. An order moves a share of troops to a neighbor. The server checks the border list, subtracts, then compares. This handles dozens of players cheaply, and the whole map can be sent as a small table once per second. Let players hide or report custom flags and names, and filter any typed nation name (`roblox-text-filtering`).

## Server size and social play

Base games work with 4 to 10 players, since every base adds parts and units. Conquest maps with region data can hold far more. Teams let a newer player contribute: one builds, one commands. Add shared pings for "attack here" and "help me" so that teams work without chat.

## Performance

- Keep unit models to a few parts, with no Humanoid, anchored and moved by the client.
- Move them with `workspace:BulkMoveTo` in one call per frame.
- Show far squads as a single banner with a count.
- Turn off shadows and collisions on soldiers.
- Watch bandwidth: send only units that changed once your counts grow, plus a full list every few seconds (`roblox-network-optimization`).
- Cap particles and sounds per screen, not per unit.

## Touch and gamepad

| Action | Touch | Gamepad |
| --- | --- | --- |
| Select | Tap a squad button | Bumpers cycle squads |
| Order | Tap the ground | A button at the screen reticle |
| Camera | Drag to pan, pinch to zoom | Sticks |
| Build | Tap a ghost, then confirm | D-pad moves the ghost by cell |

Use a top-down camera that the player can switch to from their character (`roblox-camera`).

## Accessibility

Owner symbols as well as colors, adjustable text size, an alert sound and screen arrow when the base is attacked, and a slower solo mode against bots.

## First three updates

1. Week 1: balance from win rates per unit, a replay of what broke your walls, bug fixes.
2. Week 3: a second map and one unit that counters whatever dominates.
3. Week 6: clans or weekly territory seasons with cosmetic rewards.

## Checklist for a designer

- [ ] A new player commands a squad within one minute.
- [ ] Every unit has something it beats and something that beats it.
- [ ] A player who is behind still has a sensible move.
- [ ] No purchase is required to unlock a counter.
- [ ] The server holds full units on the weakest phone you support.
