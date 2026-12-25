# Survival on a moving base: deeper design

## Route as data

```luau
export type StopKind = "farm" | "town" | "depot" | "bridge" | "camp"

export type Stop = {
	kind: StopKind,
	danger: number,
	fuelCrates: number,
	shop: boolean,
}

local function route(count: number, seed: number): { Stop }
	local rng = Random.new(seed)
	local kinds: { StopKind } = { "farm", "town", "depot", "bridge" }
	local result: { Stop } = {}
	for index = 1, count do
		local rest = index % 5 == 0
		table.insert(result, {
			kind = if rest then "camp" else kinds[rng:NextInteger(1, #kinds)],
			danger = if rest then 0 else 1 + index // 4,
			fuelCrates = 2 + rng:NextInteger(0, 2),
			shop = rest,
		})
	end
	return result
end

return { route = route }
```

Guarantee enough fuel on the route that a careful crew always has a path forward. A safe camp every fifth stop gives a place to breathe, trade and end the session.

## Stops

Each kind of stop should ask for a different plan: a farm is open and easy to see across, a town has tight rooms, a depot is rich and guarded, a bridge forces a fight from the cars. Place loot far enough from the train that carrying it is a risk. Carried items should slow the player a little.

## Vehicle upgrades

| Upgrade | Choice it creates |
| --- | --- |
| Bigger tank | Skip a stop |
| Extra car | More room, more to defend |
| Plow | Break barricades, costs speed |
| Turret | One person stays aboard |
| Storage crate | Keep goods for the next shop |

Let players place small items on a grid per car (`roblox-placement-system`). Save the layout only as cosmetics between runs, so each run still starts modest.

## Enemies

Use three jobs: walkers that board the train, runners that chase it, and breakers that damage cars or the engine. Spawn chasers behind and boarding points at the sides, so lookouts matter. Show damage on cars and let players repair with scrap. Move enemies on the server with simple steering on the flat deck; full pathfinding is rarely needed there (`roblox-enemy-ai`).

## Physics vehicle variant

A driveable van or boat is more playful and harder. Build it as one welded assembly, give the driver network ownership, validate speed and position on the server and test players standing on it under lag. Parts that fall off should be planned attachments with a simple repair action (`roblox-vehicles`, `roblox-network-ownership`).

## Progression

Coins from distance, delivered to the profile at camps and at the end. Classes that start with one tool. Route milestones give badges and cosmetics for the vehicle. A visible record of the farthest distance gives a reason to try again.

## Difficulty across the route

Raise pressure in waves and not in a straight line. Two harder stops followed by an easier one lets a crew recover and plan. Scale enemy numbers with the players aboard, not with the players who started, so a crew that lost two friends is not buried. Show the next stop's danger on a sign so the choice to skip it is real.

## Departure

Leaving is the most dramatic moment, so design it. Ring the bell, start a visible countdown and let the engine roll slowly for a few seconds so stragglers can sprint and jump aboard. Keep a ladder at the back. Anyone still left behind should return at the next camp with what they had equipped, not sit watching for the rest of the run.

## Server size and social play

A lobby with boarding pads that teleport one crew to a reserved server. Allow joining at camps. Make hand-offs easy: drop, pass and revive. Stop one player from throwing out the fuel by giving the crew leader a lock on the store.

## Performance

- Recycle a few dozen scenery pieces on the client.
- Destroy each stop fully when departing.
- Cap loose items and merge stacks.
- Turn on streaming for long stops.
- Profile after an hour-long run (`roblox-memory-leaks`).

## Touch and gamepad

One context button for take, feed, drive and repair. A hotbar of four slots. Shooting needs mild aim help on touch. On gamepad, hotbar on bumpers and fire on the right trigger.

## Accessibility

A horn and a screen icon for departure, captions for attacks from behind, readable fuel gauge with a number, and an option to reduce camera shake from the engine.

## First three updates

1. Week 1: balance fuel from where runs stall.
2. Week 3: two stop layouts and one enemy that changes a habit.
3. Week 6: a second route with weather.

## Checklist for a designer

- [ ] The first departure happens within two minutes.
- [ ] There is something to do on every ride.
- [ ] A solo player can reach the first camp.
- [ ] Nobody can be stranded for good.
- [ ] Distance and rewards are decided by the server.
