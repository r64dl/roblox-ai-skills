# Cart rides and downhill rides: deeper design

## Track data

Place track points every 4 to 12 studs, closer on curves. For smoother bends, generate extra points from a few control points with a Catmull-Rom curve.

```luau
local function catmull(a: Vector3, b: Vector3, c: Vector3, d: Vector3, t: number): Vector3
	local t2, t3 = t * t, t * t * t
	return (b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t2 + (b * 3 - a - c * 3 + d) * t3) * 0.5
end

return catmull
```

For loops and corkscrews, take the up direction from the track part (`part.CFrame.UpVector`) and pass it as the third argument of `CFrame.lookAt`, or the cart will snap over at the top.

## Smoothing on the client

The server publishes the distance value and speed as attributes on the cart. Each client keeps a local visual cart, advances it by speed every frame, and blends toward the server distance with about 0.1 second of smoothing. Hide the server model locally by setting `LocalTransparencyModifier` to 1. Riders stay attached to the server seat, so test how the camera feels and keep the blend short.

## Downhill variant

Bikes, sleds and beds are steered, not railed. Give the client ownership of the vehicle, drive it with constraints such as `LinearVelocity` and `AlignOrientation`, and let slope do the work. The server then checks what matters: checkpoint order, a minimum believable sector time and a maximum speed with slack. Never accept a finish time sent by the client.

Feel rules for descents:

- Tucking adds speed and reduces steering.
- Landing straight keeps speed; landing sideways loses it.
- A crash costs two seconds and keeps you on the course.
- Widen the camera field of view a little as speed rises.

## Riding together

Decide what the second seat does. A passenger with nothing to do leaves. Give them a horn, a lantern that reveals a dark tunnel, a lever that switches track, or a brake that works only when both pull together. Send these as separate remote events and check that the sender is really seated in that cart. When the driver leaves mid-ride, move control to the other rider instead of sending the cart home.

## Station design

A station is both checkpoint and meeting place. Put the cart spawner, a sign with the next section's name, a bench and a view of the coming danger together. A friend who fell behind should reach you from any station, so offer a travel button to a teammate's latest station.

## Set pieces

| Set piece | Skill asked | How it reads |
| --- | --- | --- |
| Speed gate | Brake | Sign, then a tight turn |
| Gap jump | Push | Ramp and a visible landing |
| Crossing train | Wait or rush | Bell and flashing light |
| Rolling boulder | Keep pushing | Shadow and rumble |
| Switch track | Choose | Two arrows with different rewards |
| False finish | Nothing | A joke, then the real ending |

A shared train or boulder must run from a server clock so everyone sees the same moment.

## Progression

Coins along the track, cart skins at milestones, badges for no-derail sections and a speed board per station-to-station sector (`roblox-leaderboards`). A second harder track for finishers gives veterans a place to go.

## Server size and social play

Eight to sixteen players with one cart per two players, spawned on demand at the station. Space departures by a few seconds, and let carts pass through each other unless bumping is the point. A winners' area overlooking the track lets finishers watch others.

## Performance

- Weld or anchor the cart once, then move it with a single `PivotTo`.
- Keep rail meshes simple and reuse one tie mesh. Disable collision and shadows on small track details.
- Turn on instance streaming for long tracks and keep the cart region loaded (`roblox-streaming`).
- For many carts, walk forward from the last segment instead of searching from the start.

## Touch, gamepad and access

`VehicleSeat` already maps keyboard, thumbstick and gamepad to throttle. Test that the on-screen stick does not cover your speed bar. Offer a steady camera option without roll for players who feel sick on loops, and reduce shake. Give every audio warning a visual partner.

## First three updates

1. Smooth the turns where most derails happen and add a sign where needed.
2. A second track with one new set piece.
3. Cart customization and a timed weekly run.

## Checklist

- [ ] A new player can finish the first section without reading anything.
- [ ] A cart can never be left stuck on the track.
- [ ] Two riders both see smooth motion.
- [ ] Every derail has a visible cause.
- [ ] Editor content, if any, has part limits and reporting.
