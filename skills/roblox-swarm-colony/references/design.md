# Swarm and army games: deeper design

## Data model

Never save individual workers. Save counts by type, and save separate records only for units with names, levels or mutations.

```luau
export type UnitDef = { name: string, carry: number, speed: number, power: number, cost: number }
export type NamedUnit = { id: string, kind: string, level: number, trait: string? }

export type Profile = {
	version: number,
	food: number,
	counts: { [string]: number },
	named: { NamedUnit },
	homeLevel: number,
	fields: { [string]: boolean },
}

local function costOf(def: UnitDef, owned: number): number
	return math.floor(def.cost * 1.15 ^ owned)
end

return { costOf = costOf }
```

## Drawing the swarm

Each client makes anchored, non-colliding models and moves them all with one call per frame. `workspace:BulkMoveTo` is made for this.

```luau
local function follow(parts: { BasePart }, leader: CFrame, clock: number)
	local frames: { CFrame } = table.create(#parts)
	for index in parts do
		local angle = index * 2.4
		local radius = 2 + math.sqrt(index) * 1.6
		local bob = math.sin(clock * 6 + index) * 0.3
		local offset = Vector3.new(math.cos(angle) * radius, bob, 4 + math.sin(angle) * radius)
		local goal = leader * CFrame.new(offset)
		frames[index] = parts[index].CFrame:Lerp(goal, 0.15)
	end
	workspace:BulkMoveTo(parts, frames, Enum.BulkMoveMode.FireCFrameChanged)
end

return follow
```

The golden angle spreads units without stacking. Flying swarms can ignore the ground. Walking ones need a downward raycast, but only for a few units per frame. Skip drawing for swarms far from the camera and show a single cluster instead.

## Second mechanic: battles without physics

Resolve a fight as two pools. Each tick, both sides deal damage from their living units at the same moment.

```luau
local function battleTick(a: number, aPower: number, b: number, bPower: number, dt: number): (number, number)
	local lossA = b * bPower * 0.08 * dt
	local lossB = a * aPower * 0.08 * dt
	return math.max(0, a - lossA), math.max(0, b - lossB)
end

return battleTick
```

Clients show units charging, popping and fading to match the numbers. Add a counter triangle (shield beats arrow, arrow beats rider, rider beats shield) so composition matters as much as size. Tell the player why they lost in one line.

## Orders that stay simple

| Order | Input | Depth it adds |
| --- | --- | --- |
| Gather | Tap a field | Which field suits which unit |
| Attack | Tap an enemy | Timing and counters |
| Guard | Tap home | Risk against income |
| Recall | One button | Saving units from a losing fight |

## Content plan

Start with worker, soldier and scout. Add one unit at a time, each with a job no other unit does. Fields should favor different units: sticky ground slows the small ones, deep flowers need long tongues, a river needs flyers. Quests from a few invented characters give direction (`roblox-quests`).

Design your own creatures and factions. Do not copy a popular hive game's bees or a film's soldiers. See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines). Keep defeat bloodless: units poof, flee or go home.

## Progression

- Early: more units. Middle: better units. Late: traits, a second nest and server events.
- Rebirth can grant a queen or commander with a passive skill that changes how you play.
- Offline gathering should use stored rates and stop after about 8 hours.

## Server size and social play

Five or six players suit home plots; 12 to 20 suit team battles. Cooperative bosses that need several swarms work well. Raids on other players should be opt-in, take only a small share of unbanked resources, and never remove named units.

## Performance

- The server loop is cheap if it only does arithmetic. Keep it at two ticks a second.
- One mesh per unit type, no per-unit scripts, no per-unit sounds.
- Turn off shadows and collisions on unit parts.
- Cap drawn units by device and offer a low detail setting.

## Controls and accessibility

- Touch: tap targets at least as large as a thumb, with a drag only for the camera.
- Gamepad: a cursor that snaps between fields, one button to send and one to recall.
- Let players choose send amounts as all, half or one.
- Reduce motion option that shows swarms as a few larger icons.

## First three updates

1. Week 1: income pacing, clearer idle warnings, one new field.
2. Week 3: a new caste with a new job and a shared boss.
3. Week 6: nest decorations and an opt-in raid mode.

## Checklist

- [ ] The swarm visibly grows in the first minute.
- [ ] No server object exists per worker.
- [ ] Every unit type answers a different problem.
- [ ] A new player cannot be raided.
- [ ] A full server holds frame rate on a phone.
