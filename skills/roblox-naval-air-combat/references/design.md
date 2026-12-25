# Ships, planes and combined arms: deeper design

## Who beats whom

Write the triangle before building craft.

| Craft | Strong against | Fears |
| --- | --- | --- |
| Fighter | Bombers | Ship anti-air, other fighters |
| Bomber | Large ships | Fighters |
| Destroyer | Submarines, planes | Battleship guns |
| Battleship | Ships, shore bases | Bombers, torpedoes |
| Carrier | Supplies the air | Anything that gets close |
| Submarine | Large slow ships | Destroyers |

```luau
export type CraftDef = {
	id: string,
	domain: "air" | "sea" | "under",
	health: number,
	speed: number,
	turnRate: number,
	seats: number,
	respawn: number,
	teamLimit: number,
}

local function canSpawn(def: CraftDef, alive: number): boolean
	return alive < def.teamLimit
end

return canSpawn
```

Team limits matter more than price for balance. One carrier and two battleships per side keeps the sea readable.

## Ship damage

Give big ships sections rather than one bar: bow, engines, bridge, stern, guns. A flooded section slows and tilts the ship, and a crew member can repair it. This gives non-gunners a job and lets a losing ship recover.

```luau
export type Section = { health: number, max: number, flooding: boolean }

local function speedFactor(sections: { [string]: Section }): number
	local engine = sections.engine
	local factor = if engine then 0.3 + 0.7 * engine.health / engine.max else 1
	for _, section in sections do
		if section.flooding then
			factor *= 0.85
		end
	end
	return factor
end

return speedFactor
```

## Flight and sailing

Planes: the nose follows the camera, with a throttle and an automatic roll. Stall only gently. Ships: throttle steps and a rudder that takes a moment, so turning is planned. Move ships with mover constraints on a simple hull and keep the decks still enough to walk on. Test how players stand on a moving deck early, since it is the hardest part of this genre.

## Objectives

Capture islands that give a closer spawn, escort a convoy, or destroy a harbor in stages. An objective should need two kinds of craft, such as planes to remove guns before ships move in.

## Weapons by timing

Give each weapon its own rhythm so roles feel different. Guns reward leading a moving target and overheat if held. Bombs ask for a steady, exposed approach and reward it with heavy damage. Torpedoes travel slowly in a straight line, leave a visible wake and punish ships that never turn. Depth charges are the destroyer's guess against a hidden submarine. Every strong weapon should have a moment in which the attacker can be seen and stopped.

## Respawn and rearm

Returning to base is a choice with a cost. A plane that lands on the carrier gets ammunition and health, keeps its progress toward a streak and is back faster than after being shot down. This makes carriers worth defending and gives damaged pilots a reason to run. Protect spawn areas with strong automatic guns so that nobody is farmed while taking off.

## Progression and content

Start everyone with a plane and a patrol boat. Unlock sideways first, then bigger. Launch with four craft and one island map. Add one craft at a time, each with its counter already in the game.

## Server size and social play

Twelve to thirty players fills a sea. Below eight, shrink the map and limit large craft. Turret seats let friends join a captain without finding their own vehicle. Offer quick pings for attack, defend and need repair.

## Performance

- Large maps need instance streaming, with important craft set to stay loaded.
- Build ships with few collidable parts. Detail should not collide or cast shadows.
- Simulate shells and missiles as data, and draw them on clients.
- Give the pilot or captain network ownership and check speed and position on the server.

## Controls

Touch: a throttle slider, drag to steer, large fire and flare buttons on opposite sides. Gamepad: left stick for throttle and roll, right stick for look, triggers for weapons, a bumper for flares. Offer inverted pitch.

## Accessibility

Give the missile warning a sound, a screen edge arrow and text. Use team shapes as well as colors. Offer a steadier camera for players who get motion sick.

## First three updates

1. Week 1: flight feel and spawn protection fixes.
2. Week 3: one new craft and its counter.
3. Week 6: a second map with a new objective.

## Checklist

- [ ] A new pilot can circle and attack within a minute.
- [ ] Every craft has a counter a free player can use.
- [ ] Hits, ammo and health live on the server.
- [ ] Sinking is a moment, not an instant vanish.
- [ ] Invented fleets and flags, and maturity questionnaire answered (`roblox-content-policy`).
