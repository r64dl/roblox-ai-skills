# Flight games: deeper design

## Data model

```luau
export type AircraftDef = { name: string, price: number, topSpeed: number, turnRate: number, takeoffSpeed: number, seats: number }
export type Airport = { code: string, name: string, x: number, z: number, heading: number }

export type PilotProfile = {
	version: number,
	cash: number,
	hours: number,
	aircraft: { [string]: { livery: string } },
	visited: { [string]: boolean },
	bestLanding: number?,
}

local function distance(a: Airport, b: Airport): number
	return math.sqrt((a.x - b.x) ^ 2 + (a.z - b.z) ^ 2)
end

return { distance = distance }
```

Invent airport names and codes.

## A forgiving flight model

One anchor-free body, a `LinearVelocity` for speed and an `AlignOrientation` for attitude give stable flight on any device. Lift is faked: below takeoff speed the nose stays low.

```luau
local function flightStep(
	speed: number,
	throttle: number,
	pitch: number,
	topSpeed: number,
	dt: number
): (number, number)
	local target = math.clamp(throttle, 0, 1) * topSpeed
	local nextSpeed = speed + (target - speed) * math.min(dt * 0.4, 1)
	-- climbing costs speed, diving gives it back
	nextSpeed = math.clamp(nextSpeed - math.sin(pitch) * 30 * dt, 0, topSpeed * 1.2)
	local sink = if nextSpeed < topSpeed * 0.35 then (topSpeed * 0.35 - nextSpeed) * 0.5 else 0
	return nextSpeed, sink
end

return flightStep
```

Set the velocity to the nose direction times speed, minus the sink on the vertical axis. On the ground, ignore sink, steer with a yaw input and allow pitch only above takeoff speed.

## Second mechanic: roles on board

A shared flight gives friends jobs: pilot flies, co-pilot handles flaps and gear, cabin crew serve requests, ground crew load bags. The server checks that each player sits in or stands at the matching place before acting, and pay is split by task. If the pilot leaves, hand control to the co-pilot or bring the aircraft to a safe autopilot.

## Content plan

| Tier | Aircraft | Route idea |
| --- | --- | --- |
| Trainer | Small propeller | Island hop |
| Bush | Short takeoff | Mountain strip |
| Regional | Twin propeller | Coast towns |
| Jet | Small airliner | Long route with weather |
| Special | Seaplane or helicopter | Water landing, rooftop pad |

Each tier adds one new skill. Crosswind, fog and night make old runways new again.

## Progression

- Flight hours and landing scores unlock ratings.
- A logbook stamped per airport.
- Liveries from your own palette, with no typed text unless filtered.
- Daily routes with a small bonus (`roblox-daily-rewards`).

## Server size and social play

Ten to twenty players around two or three airports. Shared landing contests at one runway, a tower board showing who is on approach, and formation spots for photos. Combat belongs in marked airspace or its own mode, with opt-in.

## Performance

- Streaming is essential, with a radius sized for jet speed, and simple far scenery.
- Cockpits load only for the pilot.
- One aircraft per player, removed when parked and empty.
- Avoid hundreds of welded parts; use meshes.

## Controls and accessibility

- Touch: a virtual stick for pitch and roll, a throttle slider on the other side, gear and flaps as large buttons.
- Gamepad: left stick to fly, triggers for throttle, bumpers for rudder.
- Keyboard: arrows or WASD, shift and control for throttle.
- Options to invert pitch, assist landing and steady the camera.
- Warnings as sound and text, not color alone.

## First three updates

1. Week 1: landing tuning and phone controls.
2. Week 3: one aircraft and one difficult runway.
3. Week 6: cargo or crew roles.

## Checklist

- [ ] A first-timer can take off.
- [ ] Every landing gets a score and a retry.
- [ ] A free aircraft reaches every airport.
- [ ] Rewards are decided on the server.
- [ ] Names and liveries are original.

## Scoring a landing

One number is not enough to learn from. Show three lines after touchdown: how hard it was, how close to the center line, and how close to the marked touchdown zone. Name one thing to try next time, such as reducing throttle earlier. Keep the measures generous for new pilots and tighten them only in challenge modes. Save the best score per airport so players have a reason to fly the same approach again, and let friends compare on a small board at that runway. A bounce should be recoverable, with the score taken from the hardest contact.
