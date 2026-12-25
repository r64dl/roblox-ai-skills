# Build and ride games: deeper design

## Data model

```luau
export type PartDef = { name: string, health: number, density: number, price: number, power: number? }
export type Placed = { part: string, x: number, y: number, z: number, turn: number }

export type BuilderProfile = {
	version: number,
	coins: number,
	stock: { [string]: number },
	designs: { [string]: { Placed } },
	lastDesign: string,
	record: number,
}

local function canAfford(stock: { [string]: number }, design: { Placed }): boolean
	local used: { [string]: number } = {}
	for _, placed in design do
		used[placed.part] = (used[placed.part] or 0) + 1
		if used[placed.part] > (stock[placed.part] or 0) then
			return false
		end
	end
	return true
end

return { canAfford = canAfford }
```

Parts are owned in quantity and returned after every run, destroyed or not.

## Propulsion

Use constraints and forces on an assembly. A `VectorForce` pushing along the core, capped by top speed, behaves well for any shape.

```luau
local function thrust(core: BasePart, force: number, topSpeed: number): () -> ()
	local attachment = Instance.new("Attachment")
	attachment.Parent = core
	local push = Instance.new("VectorForce")
	push.Attachment0 = attachment
	push.RelativeTo = Enum.ActuatorRelativeTo.Attachment0
	push.ApplyAtCenterOfMass = true
	push.Parent = core

	local function update()
		local speed = core.AssemblyLinearVelocity.Magnitude
		push.Force = if speed < topSpeed then Vector3.new(0, 0, force) else Vector3.zero
	end
	return update
end

return thrust
```

Call the returned function a few times a second. Floating comes free in Terrain water from part density, so choose materials with different densities and let players discover ballast. For cars, offer wheel parts with hinge constraints and keep the wheel count limited.

## Hazards

| Hazard | Teaches | Counter |
| --- | --- | --- |
| Rocks | Hull strength | Metal front |
| Waterfall | Staying together | Low, wide shape |
| Cannons | Spreading weak points | Armor around the seat |
| Narrow gate | Size matters | Slim design |
| Storm | Weight and balance | Ballast |

Announce damage: cracks, darker color and a sound before a block goes. Players should be able to name what killed the run.

## Content plan and progression

- Materials first, then propulsion, then gadgets such as balloons or a bumper.
- Treasure chests at distance marks, larger ones farther out.
- Weekly challenges with rules: wood only, under 40 blocks, no engine.
- A second course with a different medium, such as ice or air.
- Design slots as a long-term unlock.

## Server size and social play

Six to eight docks. Let friends ride along and build together with permission. Crew roles (helm, repair, lookout) make a shared vessel work. Stop strangers from placing blocks on others, and give the owner a kick button.

## Performance

- Cap blocks per vehicle and merge cosmetic detail.
- Set `CanTouch` to false on parts that do not need touch events.
- Destroy finished runs and loose debris after a few seconds.
- Use `roblox-collision-groups` so vehicles do not collide with each other.
- Give the driver network ownership for feel, and keep the server distance cap.

## Controls and accessibility

- Touch: tap to place, buttons to rotate and delete, two large steering arrows while riding.
- Gamepad: cursor placement, triggers for throttle.
- Offer ready-made designs for those who dislike building.
- A comfort camera that does not roll with the craft.

## First three updates

1. Week 1: saving and build tool fixes, plus two parts.
2. Week 3: a new hazard zone.
3. Week 6: a themed course and a design sharing board with moderation.

## Checklist

- [ ] A starter design launches with one tap.
- [ ] Bad designs still earn something.
- [ ] Parts return after each run.
- [ ] The server computes distance.
- [ ] No design can crash the server.

## Tuning with test runs

Before launch, keep a small set of reference designs: the starter, a long thin one, a tall one and a brick of metal. After every balance change, run all four and write down distance and pay. If one shape always wins, change a hazard and not the price of its parts, so that players who already bought them keep their value.
