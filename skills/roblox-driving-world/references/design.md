# Open world driving: deeper design

## Data model

```luau
export type CarDef = { name: string, price: number, topSpeed: number, grip: number, tank: number, cargo: number }
export type RouteDef = { from: string, to: string, kind: string, basePay: number, minCargo: number }

export type DriverProfile = {
	version: number,
	cash: number,
	cars: { [string]: { paint: string, upgrades: { [string]: number }, fuel: number } },
	current: string,
	distance: number,
	visited: { [string]: boolean },
}

local function payFor(route: RouteDef, studs: number, rating: number): number
	return math.floor((route.basePay + studs * 0.15) * math.clamp(rating, 0.5, 1.2))
end

return { payFor = payFor }
```

## Second mechanic: fuel and wear on the server

Measure how far the seat moved between samples, and clamp the jump so teleports and resets cost nothing strange.

```luau
local function burn(fuel: number, last: Vector3, now: Vector3, perStud: number): number
	local moved = (now - last).Magnitude
	if moved > 250 then
		return fuel
	end
	return math.max(0, fuel - moved * perStud)
end

return burn
```

An empty tank should slow the car to a crawl, not strand it. A tow button back to the nearest station, for a small fee, keeps the mood.

## Traffic

Traffic cars can follow waypoint lanes as anchored models moved on each client from a shared seed and server time, so no physics is simulated. Each client detects its own near misses, which means near-miss money can be faked: cap it per minute and keep it small. Let traffic yield or fade rather than launch the player.

## Content plan

| District | Road feel | Job |
| --- | --- | --- |
| Town | Short blocks, parking | Parcels |
| Coast | Long gentle curves | Passengers |
| Mountain | Hairpins and tunnels | Careful cargo |
| Industry | Wide yards | Trailers and reversing |
| Dirt | Jumps and mud | Off-road supply |

Add one district at a time and fill it with things to find before adding the next.

## Progression

- License tiers unlock vehicle classes through short tests.
- A driver rating from smooth driving and on-time delivery.
- Road collection: a map that fills as you drive every street.
- Garage, paints and horns as long sinks.

## Server size and social play

Twenty to thirty players make a town feel lived in; test performance before going higher. Passenger seats let friends ride along and share pay with a cap. Set meet spots with parking bays. In roleplay, give chases and arrests clear consent rules and a way to opt out (`roblox-content-policy`).

## Performance

- Turn on streaming and set the radius for the fastest car.
- Use mesh road pieces that repeat.
- Lower detail for distant cars and hide interiors.
- One spawned vehicle per player, removed after idle time.

## Controls and accessibility

- Touch: steer and pedals on opposite sides, or tilt as an option.
- Gamepad: triggers for throttle and brake, stick to steer, buttons for horn, camera and reset.
- Steering assist and auto recovery options.
- Comfort settings for camera shake and field of view.
- Spoken or large-icon turn prompts.

## First three updates

1. Week 1: handling feedback and stuck spots.
2. Week 3: a new job type with its vehicle.
3. Week 6: a new district and a meet event.

## Checklist

- [ ] Driving is fun with no money at all.
- [ ] A new player gets a job in under a minute.
- [ ] Every stuck state has a way out.
- [ ] Pay is checked on the server.
- [ ] Phone controls were tested on a real phone.

## Making roads worth driving

Sketch the map as a list of drives, not as scenery. Write down what a player sees on the way from each stop to each other stop: a bridge, a tunnel, a water view, a steep climb, a narrow street. Where two drives feel the same, change one. Mix surfaces and widths so handling matters, and give night and rain their own look with headlights and reflections. Put small optional finds beside the road, such as viewpoints that stamp a logbook. They reward players who take the long way and give a second reason to revisit early districts.
