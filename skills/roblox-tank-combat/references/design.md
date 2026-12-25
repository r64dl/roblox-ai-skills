# Tank combat: deeper design

## Tank data

```luau
export type ArmorProfile = { front: number, side: number, rear: number }

export type TankDef = {
	id: string,
	role: "light" | "medium" | "heavy" | "destroyer",
	health: number,
	speed: number,
	turnRate: number,
	turretRate: number,
	reload: number,
	damage: number,
	penetration: number,
	armor: ArmorProfile,
	price: number,
}

local function damagePerSecond(def: TankDef): number
	return def.damage / def.reload
end

return damagePerSecond
```

Compare tanks with a sheet: health, damage per second, speed and frontal armor. A new tank should beat an old one in one or two of these and lose in another.

| Role | Job | Weakness |
| --- | --- | --- |
| Light | Scout, flank, hit rears | Any clean hit hurts |
| Medium | Follow the fight | Master of nothing |
| Heavy | Hold a lane | Slow to reposition |
| Destroyer | Strike from hiding | Limited gun arc |

## Modules

Damage can do more than lower health. A hit on a track stops the tank for a few seconds, a hit on the turret ring slows rotation, an engine hit cuts speed. Each needs an icon, a sound and a repair that takes time, so it creates a decision and not a slow death.

```luau
local broken: { [Model]: { [string]: number } } = {}

local function breakModule(tank: Model, name: string, seconds: number, now: number)
	local list = broken[tank] or {}
	list[name] = math.max(list[name] or 0, now + seconds)
	broken[tank] = list
	tank.Destroying:Once(function()
		broken[tank] = nil
	end)
end

return breakModule
```

## Crews

For shared tanks, give driver, gunner and loader different screens and real work. The loader chooses shell type and times the load. Let one player fill all seats, slower, so an empty server still plays. When a gunner leaves, free the seat at once.

## Spotting

Showing every enemy on the map removes scouting. Reveal an enemy to a team only while someone on it can see them, plus a short memory of a few seconds. Compute this a few times a second on the server and do not send hidden positions if it matters to you, since clients can read what they receive.

## Progression

A branching tree lets players aim at a tank they want. Keep early steps to 20 to 30 minutes. Matching by tank tier protects new players. Parts such as a better gun on the current tank give rewards between unlocks.

## First match

New players should spawn in a medium tank beside teammates, facing the fight, with one hint about reload and one about angling. Let their first hits count by giving early matches opponents of similar experience or simple computer tanks. After the match, show one thing they did well and where their tank was struck, on a picture of the tank. That picture teaches armor faster than any text, and it suggests what to try next time.

## Content plan

- Launch: four tanks, one for each role, two maps, one capture mode.
- Maps need a long lane, a close town and a rough flank.
- Later: an escort mode, a wave defense for cooperative players and seasonal paint.

## Server size and social play

Six against six to twelve against twelve works for team play. Arcade arenas run well with 12 to 20. Offer pings on the map for enemy here and attack this point. Friends should land on the same team.

## Performance

- One hidden box or a few parts for physics, detailed visuals welded and massless.
- Animate tracks with textures, and wheels on the client only for nearby tanks.
- Set network ownership of the hull to its driver for smooth driving, and check speed on the server (`roblox-anti-cheat`).
- Pool tracers and explosions.

## Controls

Touch needs a drive stick on the left, look to aim on the right and a large fire button, with a sniper view toggle. Gamepad uses left stick to drive, right stick to aim and right trigger to fire. Aiming with the camera while the turret catches up works on every device.

## Accessibility

Color team markers and also give them different shapes. Offer a camera shake setting. Keep hit text large.

Read match data after each update: which tank wins most, where on each map players die first, and how often shots bounce. A bounce rate that is very high for new players usually means the hit messages or the armor values need work.

## First three updates

1. Week 1: balance from shot results per tank, stuck spot fixes.
2. Week 3: a new map and one tank.
3. Week 6: platoons for friends and weekly contracts.

## Checklist

- [ ] Driving feels good with no enemies at all.
- [ ] Players understand why a shot bounced.
- [ ] Shells, reload and health are server owned.
- [ ] Each tank has a clear way to be beaten.
- [ ] Maturity questionnaire answered truthfully (`roblox-content-policy`).
