# Trains, buses and trucks: deeper design

## Route and contract data

Write routes as data so a builder can add one without touching code. Distances along a path work for rails and roads alike.

```luau
export type StopDef = { name: string, along: number, dwell: number, dueAt: number }

export type RouteDef = {
	id: string,
	vehicleClass: "bus" | "train" | "truck",
	unlockLevel: number,
	stops: { StopDef },
	payPerKilo: number,
}

export type Contract = {
	routeId: string,
	cargo: string,
	mass: number,
	fragility: number,
	deadline: number,
}

local function payFor(route: RouteDef, contract: Contract, damage: number, secondsLeft: number): number
	local base = route.payPerKilo * contract.mass
	local care = math.clamp(1 - damage * contract.fragility, 0.25, 1)
	local speed = if secondsLeft >= 0 then 1 else 0.7
	return math.floor(base * care * speed)
end

return { payFor = payFor }
```

Never pay zero for a finished delivery. A quarter of the fee with an honest reason keeps a new player trying.

## Moving a train

Rails can be driven by math instead of physics, which removes derailing and shaking.

1. Lay a path of points and store the distance at each one.
2. Keep two numbers per train, distance and speed. Throttle and brake change speed, slope adds or removes some, and distance grows by speed.
3. Place each car by sampling the path at distance minus its offset, using the points under the front and rear bogies to aim it.
4. The server simulates the numbers. Clients receive distance and speed a few times a second and smooth the models locally.

Because the train is two numbers, signals are simple. Split the line into blocks, allow one train in a block and show red behind it. A train that passes a red gets braked by the system and loses grade.

## Trucks and buses

- Trailers need a hinge or ball socket at the coupling, sensible mass on both sides and a low center of mass.
- Reversing with a trailer is hard. Make it an optional bonus, not a gate on the first delivery.
- Let cargo be one welded model that detaches as a whole, with a few loose pieces only as client effects.
- Difficulty comes from the road: narrow bridges, hairpins, fog, ice, low clearances.

## Passengers

A passenger can be a counter plus a small visual. At a stop, move simple figures from the platform to the door, then remove them and raise the count. Real players who ride should be seated or welded in place while the vehicle moves fast, otherwise they slide out.

## Content plan

| Tier | Vehicle | Route | New idea |
| --- | --- | --- | --- |
| 1 | Minibus or small van | Village loop | Stopping on the mark |
| 2 | Standard bus or rigid truck | Town to town | Timetable and traffic |
| 3 | Double deck or trailer rig | Mountain road | Height, weight, bends |
| 4 | Local train | Branch line | Signals and braking early |
| 5 | Express or heavy haul | Long line with weather | Planning minutes ahead |

Each route wants one memorable place, such as a bridge or a harbor, and one thing that goes slightly differently each time.

## Roles and social play

- Driver, guard who works doors and announcements, dispatcher who sets routes and signals.
- Convoys where players arrive together for a bonus.
- A player company with a shared color and monthly distance total.
- Passengers can ring the stop bell or rate the ride with fixed choices. Avoid free text unless it is filtered (`roblox-text-filtering`).

Role games attract strict rules and arguments. Write short server rules, give moderators tools to move a blocking vehicle and allow votes or staff to reset a jam (`roblox-moderation-bans`).

## Server size

Roleplay-style lines work with 30 to 60 players because many are passengers. A contract trucking game is comfortable at 12 to 20. Crash playgrounds should stay small, since debris is the cost.

## Performance

- Turn on streaming for long maps, and make the driver's vehicle persistent.
- Merge window frames and seats into meshes. A detailed interior can cost more than the whole town.
- Simulate distant traffic as paths on the client, or remove it.
- Limit how many player vehicles can spawn and remove empty ones after a few minutes.

## Controls

| Action | Keyboard | Gamepad | Touch |
| --- | --- | --- | --- |
| Throttle and brake | W and S | Right and left triggers | Two tall pedals on the right |
| Steer | A and D | Left stick | Wheel or two arrows on the left |
| Doors | E | A | One large button, shown only when stopped |
| Horn, lights | H, L | Bumpers, D-pad | Small buttons at the top |
| Camera | V | Right stick | Drag empty space |

For trains, a single power and brake lever with notches is easier than holding buttons.

## Accessibility

Offer assisted braking that warns early, large next-stop text, a steering sensitivity slider and captions for spoken announcements. Camera shake and bounce should have an off switch (`roblox-accessibility`).

## First three updates

1. Week 1: fix stuck vehicles, add a respawn-to-road button and tune braking from player reports.
2. Week 3: one new route with a new hazard and one free vehicle.
3. Week 6: convoy or crew roles with a shared weekly goal.

## Checklist

- [ ] First stop is reached within 90 seconds of joining.
- [ ] The next stop and early or late time are always visible.
- [ ] A flipped or stuck vehicle can be recovered without rejoining.
- [ ] Pay is decided on the server and capped per minute.
- [ ] Every vehicle model and livery is your own or properly licensed.
- [ ] A passenger can ride a whole route without falling out.
