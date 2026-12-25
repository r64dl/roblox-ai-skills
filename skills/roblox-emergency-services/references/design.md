# Emergency roleplay: deeper design

## Calls as content

A call type is a row of data plus a scene kit. Ten well made types that combine with twenty places give hundreds of different shifts.

```luau
export type CallType = {
	id: string,
	service: string,
	priority: number,
	needed: number,
	minUnits: number,
	sites: string,
}

local TYPES: { CallType } = {
	{ id = "KitchenFire", service = "Fire", priority = 1, needed = 30, minUnits = 2, sites = "House" },
	{ id = "CatUpTree", service = "Fire", priority = 3, needed = 8, minUnits = 1, sites = "Park" },
	{ id = "TwistedAnkle", service = "Medic", priority = 2, needed = 12, minUnits = 1, sites = "Trail" },
	{ id = "LostChildStuffedToy", service = "Police", priority = 3, needed = 10, minUnits = 1, sites = "Shop" },
	{ id = "BrokenSignal", service = "Police", priority = 2, needed = 15, minUnits = 1, sites = "Road" },
}

local function eligible(onDuty: { [string]: number }): { CallType }
	local result: { CallType } = {}
	for _, call in TYPES do
		if (onDuty[call.service] or 0) >= call.minUnits then
			table.insert(result, call)
		end
	end
	return result
end

return { eligible = eligible }
```

Only offer calls that the people on duty can finish. Mix gentle calls with dramatic ones, and keep injuries clean: a limp, an ice pack and a stretcher.

## Scene work by role

A scene is better when each role has its own hands-on step.

| Service | Step one | Step two | Partner moment |
| --- | --- | --- | --- |
| Fire | Connect the hose to a hydrant | Sweep water over flames | One holds, one opens the valve |
| Medic | Check the patient | Bandage and lift | Two carry the stretcher |
| Police | Place cones | Take statements | One directs traffic |
| Rescue | Reach by rope or boat | Secure and tow | Spotter calls the direction |

Fire spread is popular. Simulate it as a grid of nodes on the server, each with heat and fuel, ticking once a second. Send only the nodes that changed, and draw flames on the client. Cap how far it can travel, so a solo player is never buried.

## Enforcement rules

Player against player enforcement makes or ruins the server. Write the rules into code rather than a sign.

- A stop needs a reason the server knows, such as speeding past a checked radar part or a reported incident.
- Detention lasts at most 60 to 90 seconds, then releases itself.
- A civilian who declines the crime system cannot be searched or cuffed.
- The wanted state is set by server events only, and it decays.
- Log arrests, and limit how often one officer can detain the same person.

Keep weapons rare and nonlethal tools first. If your game has firearms, read `roblox-guns-hitscan` and answer the content questionnaire accordingly.

## Civilians

Civilians create calls simply by living: driving, running a shop, ordering food. Give them houses, jobs and a phone button that opens a filtered or preset call. Preset choices are safer and translate well. Rate limit phone calls and let responders dismiss pranks.

## Progression

Ranks should widen choices: a second vehicle, a new tool, a supervisor radio that reprioritizes calls. Avoid ranks that give command over other players. Daily shift goals such as three medical calls move people between services.

## Server size and performance

A crew game works at 6 to 12. A city needs 30 to 50 and streaming. Vehicles are the main cost: anchor parked ones, limit spawned cars to one per player and remove them when the owner leaves. Give the driver network ownership and sanity check speed on the server (`roblox-network-ownership`). Sirens should be one looping sound per vehicle with a short roll off distance.

## Devices and accessibility

Offer large buttons for siren, lights and horn. Gamepad needs them on the directional pad. The work action should allow holding as well as tapping, with the server still counting at its own pace. Show flashing lights at a gentle rate and offer a setting that stops them flashing.

## First three updates

1. Better vehicle handling, three call types and a clearer waypoint.
2. A new district with a hazard of its own, such as a harbor.
3. A rare server wide incident that needs every service.

## Checklist

- [ ] First call accepted within one minute of joining.
- [ ] Every call can be finished by the number of units it asks for.
- [ ] No player can detain another without a server checked reason.
- [ ] Civilians can enjoy the map without being targeted.
- [ ] Vehicle and station names are your own.

Use invented agencies, badges and liveries. See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).
