# Drift and touge: deeper design

## Handling model

Most drift games do better with a scripted arcade model than with realistic tires. Split the velocity into forward and sideways parts each physics step on the owner client, then remove the sideways part at a rate set by grip.

```luau
export type Tune = {
	gripNormal: number,
	gripDrift: number,
	power: number,
	steer: number,
	counterAssist: number,
}

local function slide(velocity: Vector3, facing: Vector3, grip: number, dt: number): Vector3
	local flat = velocity * Vector3.new(1, 0, 1)
	local look = facing * Vector3.new(1, 0, 1)
	if look.Magnitude < 0.01 then
		return velocity
	end
	local forward = look.Unit * flat:Dot(look.Unit)
	local sideways = flat - forward
	local kept = sideways * math.exp(-grip * dt)
	return forward + kept + Vector3.yAxis * velocity.Y
end

return { slide = slide }
```

With grip near 8 the car follows its nose. With grip near 1.5 it slides. The handbrake, a hard flick or full throttle in a turn lower grip, and releasing them raises it again over half a second so recovery is smooth. Counter steer assist gently turns the front toward the velocity, strong for beginners and adjustable.

## Tandem scoring

Pair a leader and a chaser. The leader scores normally. The chaser earns a bonus while both are sliding the same way and within a set distance, with more for closer, and loses it on contact. The server compares both positions from the same sample. Because each car is simulated on its owner's device, what the chaser sees is slightly old. Keep the closest scoring band generous, about 6 to 10 studs, and never punish light touches in casual rooms.

## Zones and clipping points

- A zone is a strip of road where points double if the car stays inside it while sliding.
- A clipping point is a marker to pass close to. Score by the closest distance reached.
- Show both on the road before the corner, with a small popup naming the result.

## Tuning

| Part | Effect | Cost of taking it |
| --- | --- | --- |
| Steering angle kit | More lock | Twitchier at speed |
| Power stage | Easier to hold long slides | Harder to start gently |
| Rear tires | Grip or smoke | Speed or control |
| Differential | Predictable exit | Less tight turning |
| Body kit, wheels, wrap | Look only | None |

Give a stock car that already drifts well. Parts should change style more than raise scores, so boards can group by car class.

## Track set

| Course | Lesson |
| --- | --- |
| Parking lot | Start and hold a slide |
| Dock loop | One wide sweeper |
| Hill road | Linking and transitions |
| Night pass | Narrow road, walls, long run |
| Snow route | Low grip and patience |

Reverse layouts and weather double the content cheaply.

## Progression and social play

Daily course targets with bronze, silver and gold pull players to specific roads. Ghosts let a lone player chase a friend's run (`roblox-racing`). Meets need a way to park, lock the car and show parts. A photo camera and saved liveries get shared. Vote contests for best looking car should use fixed choices and one vote each.

## Server size

Free roam runs well with 16 to 30 if players can ghost others. Judged rooms work with 6 to 10 taking turns or running in staggered starts.

## Performance

- Smoke is the main cost. Limit particles per car and switch off for far cars.
- Skid marks should be pooled and fade.
- Replicate engine sound from a few values, not many sound instances.
- Stream long mountain roads and make the current car persistent.

## Controls

| Action | Keyboard | Gamepad | Touch |
| --- | --- | --- | --- |
| Throttle, brake | W, S | Triggers | Two pedals |
| Steer | A, D | Left stick | Arrows or stick |
| Handbrake | Space | A | Large button beside throttle |
| Clutch kick | Shift | B | Optional small button |
| Camera | V | Right stick | Drag |

## Accessibility

Steering assist, adjustable sensitivity, no camera shake option, readable combo text and sound cues for losing the pot.

## First three updates

1. Week 1: handling presets and fixes for unfair crash detection.
2. Week 3: tandem scoring and one new road.
3. Week 6: weekly course board with class limits and a livery editor.

## Checklist

- [ ] A first slide happens within a minute.
- [ ] Spinning in place pays almost nothing.
- [ ] A lost combo has a visible reason.
- [ ] Free cars can reach every course medal.
- [ ] Car designs are original.
