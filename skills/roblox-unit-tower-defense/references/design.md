# Unit collecting tower defense: deeper design

## Data model

Separate the unit type from the copy a player owns. A copy has its own id so it can be locked, fed or traded.

```luau
export type Role = "single" | "splash" | "slow" | "income" | "support" | "air"

export type UnitType = {
	id: string,
	name: string,
	rarity: string,
	role: Role,
	limit: number,
	canHitAir: boolean,
}

export type OwnedUnit = { uid: string, typeId: string, xp: number, trait: string?, locked: boolean }

export type Profile = {
	version: number,
	coins: number,
	gems: number,
	units: { [string]: OwnedUnit },
	loadout: { string },
	sinceTop: number,
	clears: { [string]: number },
}

local XP_PER_LEVEL, MAX_LEVEL = 100, 50

local function levelBonus(unit: OwnedUnit): number
	local level = math.min(1 + unit.xp // XP_PER_LEVEL, MAX_LEVEL)
	return 1 + (level - 1) * 0.01
end

return { levelBonus = levelBonus }
```

Keep level bonuses small. A 50 percent ceiling lets a well-placed low unit still matter. Cap storage and offer a way to turn spare copies into experience, with a lock so a favorite is never fed by accident.

## Unit roles and counters

Design each enemy to ask a question and each role to answer it.

| Enemy | Question it asks | Answer |
| --- | --- | --- |
| Swarm | Can you hit many at once | Splash |
| Runner | Can you stop something fast | Slow |
| Tank | Do you have focused damage | Upgraded single target |
| Flyer | Did you bring a unit that looks up | Air |
| Shielded | Can you hit often | Rapid fire |
| Healer | Can you choose targets | Target mode set to strongest |
| Boss | Did you save cash | Everything together |

Show the next wave's traits on screen. Losing to a surprise flyer with no warning feels unfair.

## Summoning

Build one server function that takes a banner table and returns a unit type, then adds the copy and updates the pity count in the same step, with no yield between charge and grant. Show the exact odds of every unit before the purchase button. A rotating banner can feature units, but each should return later. Also sell or award some units directly, so planning players have a path without luck.

## Match economy

Two common choices:

- Cash per damage: rewards active players and punishes support units, so give supports a share.
- Cash per wave plus income units: easier to balance, creates a planning choice early.

Give each player their own cash in co-op. Offer a button to send some to a teammate, with a cap per wave so strong accounts cannot carry someone for trade.

Wave health should rise a little faster than a sensible player's damage. Write a spreadsheet of expected damage at each wave from free units, and keep the boss within reach of it.

## Content plan

Launch with 3 maps, 3 difficulties and about 15 units. Each map needs its own shape: a long bend, two entrances, a short path with many spots. Change the math per map with limited build space, height for air coverage, or a crossing that one tower can cover twice.

## Progression

1. First session: three free units, clear map one.
2. First day: fill a loadout with four roles.
3. First week: evolve one unit using materials from a named map.
4. Long term: endless mode score, raids with friends, cosmetic titles.

Evolution materials should tell the player where to get them. A grey button with no hint ends sessions.

## Server size and social play

Lobbies of 12 to 30 and matches of 1 to 4 work well. Show teammates' placement ghosts so they do not fight over spots. Divide limits per player and add a server cap of placed towers. Matchmake by map and difficulty, and let a party stay together after the match.

## Performance

- Enemies are data on the server and models on the client, as in `roblox-tower-defense`.
- Play tower attacks as client effects, pooled, with a cap per second.
- Give players a low effects toggle. Late waves can hide the map.
- Do not send damage numbers for every hit. Batch them or skip them.

## Touch and gamepad

On touch, tap a slot, drag the ghost, then tap a confirm button so a finger never hides the spot. On gamepad, move the ghost with the left stick from a top-down view, confirm with A, cancel with B and cycle towers with the bumpers.

## Accessibility

Do not mark rarity by color alone. Add shape or text. Offer reduced flashing for summon reveals, and a skip button for the animation.

## First three updates

1. Week 1: balance from pick rates and the wave where players lose.
2. Week 3: a new map with a mechanic and two units that answer it.
3. Week 6: endless mode with a weekly board (`roblox-leaderboards`).

## Checklist for a designer

- [ ] Free units can clear every story map.
- [ ] Each unit has one clear job.
- [ ] Odds are visible before spending.
- [ ] A lost match still gives something.
- [ ] A phone player can place exactly where they mean to.
