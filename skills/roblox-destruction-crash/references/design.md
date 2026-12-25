# Crash and destruction: deeper design

## Data model

```luau
export type TargetDef = { name: string, pieces: number, payPerPiece: number, resetSeconds: number }
export type ToolDef = { name: string, radius: number, damage: number, cooldown: number, price: number }

export type WreckProfile = {
	version: number,
	cash: number,
	tools: { [string]: boolean },
	cars: { [string]: boolean },
	bestScore: { [string]: number },
}

local function payout(def: TargetDef, broken: number): number
	local share = math.clamp(broken / def.pieces, 0, 1)
	local bonus = if share >= 0.9 then 1.25 else 1
	return math.floor(broken * def.payPerPiece * bonus)
end

return { payout = payout }
```

## Second mechanic: vehicle impact damage

Damage should come from the change in speed. Sample the car body and compare with the last sample.

```luau
local function watchImpacts(core: BasePart, onImpact: (number) -> ()): () -> ()
	local last = core.AssemblyLinearVelocity
	local function sample()
		local current = core.AssemblyLinearVelocity
		local change = (current - last).Magnitude
		last = current
		if change > 35 then
			onImpact(change)
		end
	end
	return sample
end

return watchImpacts
```

Call it from a `Heartbeat` connection. If the driver owns the car's physics, the server sees replicated values that can be faked or delayed, so cap the pay per run and check that the car actually travelled to the target.

Panels break by destroying their weld when their share of the impact passes a threshold. Change color, add a dent mesh and emit glass on the client.

## Resetting

Keep a pristine copy of each target in `ServerStorage`. To reset, destroy the live one and clone the copy over a few frames. Warn players in the area first and move anyone inside. Do not try to reassemble loose pieces.

## Content plan

| Target | Weakness | Surprise |
| --- | --- | --- |
| Brick wall | Base | Teaches aiming |
| Watchtower | One leg | Falls in a direction |
| Bridge | Middle pier | Takes a car with it |
| Warehouse | Corner columns | Barrels that chain |
| Castle | Gate and keep | Server team event |

Each tool should suggest a different plan: a ball for reach, a charge for timing, a truck for momentum.

## Progression

- Tools and vehicles bought with cash from damage.
- A star per target for stretch goals, such as dropping it with one hit.
- New districts with stronger materials.
- A rebirth that resets tools for a pay multiplier and keeps trophies.

## Server size and social play

Eight to twelve players. Give each player a target bay when damage pays out, and one shared skyscraper for events, with pay split by damage done. Protect players from being hit by other players' vehicles unless they are in an arena.

## Performance

- Debris goes in a collision group that ignores characters and other debris.
- Turn off `CanTouch`, `CanQuery` and `CastShadow` on falling pieces after a moment.
- Keep effects and sounds on clients, pooled.
- Set server network ownership for large collapses so they look the same.
- Measure with a full server at maximum debris.

## Controls and accessibility

- Touch: tap the target to aim, a large fire button.
- Gamepad: stick aim, right trigger to fire, vehicle triggers for throttle.
- Settings for screen shake, flashes and slow motion.
- A low detail option that shows fewer chunks.

## First three updates

1. Week 1: performance and reset bugs, one target.
2. Week 3: a tool with a new behavior.
3. Week 6: a shared event target and a weekly score board.

## Checklist

- [ ] The break follows the hit.
- [ ] Debris never grows without limit.
- [ ] Targets reset without trapping anyone.
- [ ] Pay is computed by the server.
- [ ] No gore and no real tragedies.

## Making the hit readable

Players judge destruction by timing and sound more than by piece count. Hold the first frame of a big impact for a fraction of a second on the client, then let the pieces go. Give each material its own noise and debris: wood splinters into long bits, brick drops in chunks, glass vanishes into a short sparkle. Show the damage that did not break anything, with cracks or a darker color, so a near miss teaches where to aim next. A counter that keeps ticking while the structure settles is worth more than one large number at the start.
