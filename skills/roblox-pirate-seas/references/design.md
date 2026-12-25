# Pirate seas: deeper design

## Sailing

Full buoyancy physics is hard to tame. A dependable choice is to keep the ship level at water height with constraints and drive it with a `LinearVelocity` and an `AlignOrientation`, then add a small visual bob on clients. Give network ownership to the helmsman for responsive steering and check speed and position on the server. If no one steers, return ownership to the server.

Test characters standing on a moving deck early. If they slide, lower acceleration and turn rate before trying clever fixes.

## Data model

```luau
export type ShipDef = {
	id: string,
	speed: number,
	turn: number,
	cannons: number,
	hold: number,
	crew: number,
}

export type Voyage = { shipId: string, captain: number, cargo: { [string]: number } }

export type Profile = {
	version: number,
	coins: number,
	level: number,
	ships: { [string]: boolean },
	found: { [string]: boolean },
}

local function cargoCount(voyage: Voyage): number
	local total = 0
	for _, amount in voyage.cargo do
		total += amount
	end
	return total
end

return { cargoCount = cargoCount }
```

Cargo lives in the voyage and is not saved. It becomes coins only at port.

## Crew roles

| Role | Job | Keeps them busy when |
| --- | --- | --- |
| Helm | Steer and aim the broadside | Always |
| Gunner | Load and fire | Enemy in range |
| Carpenter | Plug holes, bail | Damaged |
| Lookout | Mark ships and wrecks | Sailing |

A solo sailor needs a smaller ship that can be run by one.

## Islands and progression

Plan each island with one enemy type, one mini boss, one secret and one reason to return. Raise level needs gently, about 1.3 to 1.5 times per island, and give quests that pay well for playing that island (`roblox-quests`).

## Powers

If you add special powers, give every one a cost. A classic choice is that power users cannot swim. Let players find them in the world with a visible, timed spawn, and show odds for any roll.

## Sea events

Every few minutes: a drifting treasure barge, a sea beast, a fog bank with a ghost ship. Announce by direction. Events give crews a shared target and a fair reason to fight each other.

## Player against player

Make it readable and chosen: flags up mean fair game, flags down in safe waters. Limit rewards from sinking much lower level ships. Lost cargo goes partly to the attacker and partly to the sea, so theft pays but farming does not.

## Server size

Twenty to thirty players with a world wide enough that a ship takes a few minutes to cross. A match-based ship battle works with two to four crews of five.

## Performance traps

- Hundreds of welded parts per ship. Use meshes and keep colliders simple.
- A large water surface made of parts. Use terrain water or a single flat mesh.
- All islands loaded. Use streaming and make ship models stream as a whole.
- Simulating every cannonball as a physics part.

## Treasure that creates stories

Treasure should be physical and slow to move. A chest carried by hand stops the carrier from fighting, sits visibly on the deck and pays more the farther it travels. A few map fragments that different crews must combine lead to a rare site. Buried spots should move between a set of hand-placed points, so knowledge of the islands helps without giving one fixed farming route. Log how often chests are delivered, stolen and lost at sea (`roblox-analytics`). If almost none are stolen, routes are too safe. If most are, nobody will risk a long trip.

## The first voyage

Start the player at a dock beside a small boat that already floats and a quest giver who points at an island in clear view. The trip takes under a minute, has one floating crate on the way and ends with a small fight and a reward they carry back. That single loop teaches steering, landing, fighting and banking before any menu appears.

## Controls

| Action | Keyboard | Touch | Gamepad |
| --- | --- | --- | --- |
| Steer | A and D | Thumbstick | Left stick |
| Sail up or down | W and S | Two buttons | Triggers |
| Use cannon or repair | E | Prompt tap | X |
| Fight | Click | Buttons | Right trigger |

## Accessibility

Water level as a number and a bar. Island markers with shapes. A camera setting that stops roll with the ship.

## First three updates

1. Week 1: ship handling fixes and shorter dead travel.
2. Week 3: one island and a sea event.
3. Week 6: a new ship class and crew cosmetics.

## Checklist

- [ ] A new player sails within one minute.
- [ ] A crew of one can manage the starter ship.
- [ ] Sinking costs cargo, not saved progress.
- [ ] Every island looks different from the water.
- [ ] No name, crew or power is borrowed.
