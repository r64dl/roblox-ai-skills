# Skate, snow and surf: deeper design

## Riding feel

Project the character's speed along the ground surface each step. Downhill adds speed, uphill removes it, and friction takes a little.

```luau
export type Board = { drag: number, turnRate: number, pop: number }

local function roll(velocity: Vector3, normal: Vector3, board: Board, dt: number): Vector3
	local gravity = Vector3.new(0, -workspace.Gravity, 0)
	local alongSlope = gravity - normal * gravity:Dot(normal)
	local onSurface = velocity - normal * velocity:Dot(normal)
	local faster = onSurface + alongSlope * dt
	return faster * math.max(1 - board.drag * dt, 0)
end

local function carve(velocity: Vector3, steer: number, board: Board, dt: number): Vector3
	return CFrame.Angles(0, -steer * board.turnRate * dt, 0):VectorToWorldSpace(velocity)
end

return { roll = roll, carve = carve }
```

The normal comes from a ray below the board. Turning should rotate speed rather than remove it, so carving feels rewarding. A pump input at the bottom of a ramp that adds a little speed is how experts climb higher.

## Grinds

Mark rails with a tag and two end points. When a jumping rider comes near the line between them with speed along it, snap them onto it and move by distance along the rail. A balance value drifts left or right and the player corrects it. Falling off ends the combo. The server can check that the rider stayed close to a tagged rail for the time claimed.

## Snow and ski jumps

For a jump event, score distance and form: crouch timing at the lip, a held posture in the air and a press on landing. Each is one input, which suits phones. Post hill records per server and overall.

## Waves

A wave is best made as a moving shape that all clients compute from the server clock, not as physics water. The rider's height and allowed area come from the same function. Danger is the breaking lip, which advances along the wave and pushes riders to stay ahead. A barrel is a zone that multiplies score while inside.

## Spot design

| Area | Features | Lesson |
| --- | --- | --- |
| Learner plaza | Flat, small bank, low rail | Push, turn, jump |
| Bowl | Curved walls | Pumping and airs |
| Street block | Stairs, ledges, rails | Choosing lines |
| Mountain run | Kickers, trees, a gap | Speed control |
| Night or storm variant | Same layout, new look | Variety |

Show each spot's three best lines with painted arrows or a demo ghost.

## Challenges and progression

Per spot goals keep players looking: land a full turn off the fountain, grind the whole rail, finish under a time. Rewards are boards, wheels, trails and outfits. A resort or shop management layer can sit on top, but build the riding first.

## Social play

Trick contests where riders take turns and others vote with fixed buttons work well. So does a follow game: one rider sets a line and the others repeat it. A replay or free camera invites clips (`roblox-shareable-moments`).

## Server size

Parks suit 10 to 16. Large mountains can take 20 to 30. Turn off collisions between riders.

## Performance

Snow spray and wave foam are client effects with tight limits. Stream large mountains, keep the landing areas persistent and avoid fine collision meshes on ramps, which catch wheels.

## Controls

| Action | Keyboard | Gamepad | Touch |
| --- | --- | --- | --- |
| Steer | A, D | Left stick | Left side stick |
| Jump | Space, hold to charge | A | Big right button |
| Spin | A, D in air | Left stick in air | Same stick in air |
| Grab | J, K, L | Face buttons X, Y, B | Three buttons shown only in air |
| Reset | R | D-pad down | Small button |

## Accessibility

Auto align on landing as an option, camera roll off, high contrast edges and a slower practice speed.

## Teaching and checkpoints

Put a short coached strip at spawn with signs for push, jump, spin and land, each on its own piece of ground so failing one does not repeat the others. In long runs, save a checkpoint after each section and offer a quick return there. Show a faint ghost of a clean line when a player bails twice on the same feature. Help of this kind should be optional and disappear once the player lands it.

## First three updates

1. Week 1: collision snags and landing tolerance.
2. Week 3: a new spot with a new feature type.
3. Week 6: weekly line contest and ghost replays.

## Checklist

- [ ] Rolling is fun before any trick is learned.
- [ ] Every ramp has a safe landing.
- [ ] A bail names why.
- [ ] Records exclude paid movement boosts.
- [ ] Graphics and names are original.
