# Sniper games: deeper design

## Scope and breath

Scoping is a client effect: lower the field of view, slow look speed and overlay the reticle. A breath bar adds skill. While steady, sway stops for a few seconds, then returns stronger until the bar refills.

```luau
export type Breath = { air: number, holding: boolean }

local function update(state: Breath, delta: number): number
	if state.holding and state.air > 0 then
		state.air = math.max(state.air - delta / 4, 0)
		return 0
	end
	state.air = math.min(state.air + delta / 6, 1)
	return if state.air < 0.25 then 1.6 else 1
end

local function sway(clock: number, strength: number): Vector2
	return Vector2.new(math.sin(clock * 1.3), math.sin(clock * 2.1)) * 0.004 * strength
end

return { update = update, sway = sway }
```

Add the returned offset to the camera angles. Keep it small, since sway on a phone feels much larger than on a monitor.

## Find the target mode

Here the challenge is looking, not aiming. Build a crowd of computer characters from mixed hats, coats, bags and habits. The contract lists three clues, and exactly one figure must match all of them, so check that on the server when generating. A wrong shot costs the reward, not health. When a player plays the hidden target, give them tasks that make them act slightly unlike the crowd. Use cartoon poof effects for hits, and avoid civilian harm as a theme.

## Map design for long sightlines

Draw the map from above and mark every perch, then draw the lines each one can see. No perch should cover more than about half of the open ground. Give each a weakness: an exposed ladder, a low back wall or a single way down. Put cover in a rhythm that a runner can learn, with gaps of different lengths so the shooter must choose which crossing to watch. Color the sides differently so players can call positions, and keep the sky and walls calm behind likely targets, because a figure lost in a busy background feels unfair. Test from every spawn that the first two seconds are safe.

## Progression

Earn coins for hits, long distances and assists such as spotting. Rifle looks, reticles, finisher effects and titles are the rewards. A range with moving targets and a distance record gives players somewhere to practice between matches, and a lifetime longest shot is a number people like to beat.

## One against many

Space cover so a runner can reach the next piece in the time between shots. Give runners one decoy or smoke. Rotate the sniper role so everyone gets a turn, and end a round with a timer the runners can win.

## Rifles

| Rifle idea | Strength | Weakness |
| --- | --- | --- |
| Long barrel | Fast bullet, little drop | Slow scope in |
| Light carbine | Quick shots | Two body hits |
| Heavy | Pierces thin wood | Loud, long reload |
| Grapple rifle | Moves you | Small magazine |

## Counterplay

A glint on any scoped player, tracers that linger for half a second, a whistle for near misses and a marker showing where you were hit from. Without these, a defeated player has learned nothing.

## Performance

A server with few bullets in flight costs very little. Keep `LIFE` short and cap bullets per player. Long sightlines conflict with streaming, so test distant targets with your streaming radius and consider keeping arenas small (`roblox-streaming`).

## Devices and accessibility

Touch needs a scope toggle, a separate fire button and drag to aim with lower sensitivity while scoped. Gamepad uses the left trigger to scope and benefits from slight slowdown near targets. Offer reticle color and thickness, and reduced shake.

## Test numbers

Log the distance of every defeat and the time the victim had been alive. A cluster near spawns means a perch sees too much. Almost no long hits means the maps are too tight or the sway too strong. Compare touch, mouse and gamepad accuracy, and adjust aim help rather than rifle damage when one falls far behind.

## Sound and tracers

Give each rifle a report that carries across the map and arrives from the right direction, so a listener can turn toward it. Follow it with a reload click that only nearby players hear. A tracer in the shooter's team color helps both sides read what happened.

## First three updates

1. Sensitivity settings and fixes for perches players abuse.
2. A second mode using the same rifles.
3. Ranked duels with skin rewards.

## Checklist

- [ ] Damage comes only from server bullets.
- [ ] Every perch can be countered.
- [ ] The target gets sound and sight warnings.
- [ ] Effects are clean, with no gore.
- [ ] Rifle names are your own.
