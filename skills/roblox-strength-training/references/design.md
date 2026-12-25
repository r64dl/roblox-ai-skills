# Training games: deeper design

## Data model

```luau
export type Muscles = { Arms: number, Legs: number, Chest: number, Back: number }

export type Profile = {
	version: number,
	muscles: Muscles,
	coins: number,
	wins: number,
	rebirths: number,
	gyms: { [string]: boolean },
	bestLift: number,
}

local function total(muscles: Muscles): number
	return muscles.Arms + muscles.Legs + muscles.Chest + muscles.Back
end

local function sizeFor(value: number): number
	-- 1.0 for a new player, about 1.5 at one million
	return 1 + math.log10(1 + value / 100) * 0.125
end

return { total = total, sizeFor = sizeFor }
```

Save the raw stats. Derive size, title and gym access from them, so balance changes apply to everyone.

## Making the body grow

R15 characters have scale values under the `Humanoid`, such as `BodyWidthScale` and `BodyDepthScale`, which change the whole body. For single muscles you need your own parts or a custom rig: weld a rounded mesh to the upper arm and scale it with the stat. Make those parts massless and non-collidable so they never change movement.

Apply the size when the character spawns and again after each threshold, not on every rep. Respect players who prefer their own look: offer a toggle that shows growth only while in the gym.

## Second mechanic: the lift test

A timed test turns stored strength into a moment of tension. The bar rises while the player taps, and sinks when they stop.

```luau
local function liftHeight(height: number, taps: number, dt: number, strength: number, weight: number): number
	local power = math.min(taps, 8) * (strength / weight) * 0.04
	local gravity = 0.25 * dt
	return math.clamp(height + power - gravity, 0, 1)
end

return liftHeight
```

The server runs this, counting taps it received since the last step and capping them. Arm wrestling uses the same idea with one marker pushed from both sides. Cap the effect of the strength gap, for example at three to one, so that effort still matters against a slightly stronger player, and match opponents by range.

## Content plan

| Gym | Look | Test | New rule |
| --- | --- | --- | --- |
| Garage | Old mats, one bulb | Cardboard wall | Tap rhythm |
| Beach club | Sand and surf | Tire flip | Stamina bar |
| Mountain camp | Snow and logs | Log carry race | Legs matter |
| Deep sea dome | Glass and fish | Pressure door | Two muscles at once |
| Sky arena | Clouds and lights | Weekly contest | Poses judged by score |

Invent your own coaches, rivals and pets. Many training games borrow anime heroes or meme characters. Do not. See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Progression

- Three layers: heavier weights in minutes, new gyms in an hour, rebirths across days.
- A rebirth keeps gyms seen, cosmetics and records, and multiplies gains. Show the exact change before confirming.
- Give each muscle its own test so no single station is always best.
- Daily goals such as "200 squats" send players to neglected stations (`roblox-quests`).

## Server size and social play

Ten to twenty players fill a gym well. Add a spotter bonus: a friend standing beside your station gives both of you a small boost, capped at one. Let players challenge each other through a prompt that the other side must accept. Fighting belongs inside a marked arena.

A realistic physics gym where weights can be thrown at people needs a rule for where that is allowed, or training stations become unusable.

## Performance

- Reps are frequent. Send one small event back and update the interface from attributes.
- Do not replicate popup numbers; make them on the client.
- Play lifting animations on the owner's client through the `Animator`, which replicates them.
- Change body scale rarely, since it rebuilds joints.
- Use one loop for all auto trainers instead of a thread each.

## Controls and accessibility

- Touch: a single big rep button. Holding it repeats at the plain rate.
- Gamepad: right trigger for reps, a face button to leave the station.
- Mouse and keyboard: click or space.
- Show rhythm with a shrinking ring and a sound, not color only.
- No result should need fast mashing. Offer hold to lift in every contest.

## First three updates

1. Week 1: fix wall pacing from real drop-off data and add two weights.
2. Week 3: a second muscle test and friend spotting.
3. Week 6: a weekly contest with its own board and a cosmetic prize.

## Checklist

- [ ] First visible growth within one minute.
- [ ] First wall broken within three minutes.
- [ ] Auto training is slower than good active play.
- [ ] Big characters fit every door and seat.
- [ ] Fights are opt-in or zoned.
