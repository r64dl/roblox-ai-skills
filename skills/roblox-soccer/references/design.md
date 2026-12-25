# Soccer: deeper design

## Match state

```luau
export type Phase = "Warmup" | "Kickoff" | "Play" | "Goal" | "Half" | "Over"

export type Stats = { goals: number, assists: number, saves: number, passes: number }

export type Match = {
	phase: Phase,
	red: number,
	blue: number,
	clock: number,
	lastTouches: { number },
}

local function assistFor(touches: { number }, teamOf: { [number]: string }): (number?, number?)
	local scorer = touches[#touches]
	local previous = touches[#touches - 1]
	if scorer and previous and previous ~= scorer and teamOf[previous] == teamOf[scorer] then
		return scorer, previous
	end
	return scorer, nil
end

return { assistFor = assistFor }
```

Keep the last few distinct user ids that touched the ball. It settles assists and own goals without extra events. Stop the clock outside Play, and let a golden goal settle draws.

## Passing

Passing makes a team game. Give it help: a pass button aims at the teammate closest to the camera direction, with speed set by distance and a little lead based on the receiver's velocity. A receiver gets a wider claim radius for half a second. Count completed passes and reward them as much as dribbling.

## Curve and lift

After a kick, add a sideways force for under a second to bend the ball, chosen by a swipe or by holding a direction. The server applies it and fades it out. Keep the bend readable so keepers can react.

## The keeper

- Only the keeper, inside the box, can hold the ball in hands. The server checks both.
- A dive is a short committed lunge in a chosen direction with a large claim box for 0.4 seconds and a recovery afterward.
- Save judgement uses the ball's path between samples against the keeper's box, the same segment test as the goal line.
- A keeper who holds too long loses the ball, so play continues.

In penalty duels both sides choose at once. Hide the shooter's aim until the kick leaves.

## Positions and fairness

Offer soft roles: keeper is strict, the others are suggestions shown as spots at kickoff. Balance teams by rating at the start and fill leavers with a bot or by shrinking goals. Fouls, offsides and cards suit a serious ranked mode only. Casual players read them as the game breaking.

## Content plan

| Stage | Addition |
| --- | --- |
| Launch | 3v3, one court, one stadium, practice |
| Next | Keeper role and 5v5 |
| Later | Skill moves with cooldowns, clubs, weekly cup |
| Career | Short objectives between matches: score twice, keep a clean sheet |

Arena themes such as a rooftop or beach refresh the game without new rules.

## Progression and social play

Rating by match result matters most to competitors. Cosmetics and celebrations matter to everyone. Parties that queue together, a rematch button and private pitches keep friends playing.

## Server size

A single match server of 10 to 16 is simple. A lobby of 20 to 30 with several small courts lets newcomers watch and join quickly.

## Performance

- One physical ball. Replays and trails are client work.
- Crowds should be flat or heavily instanced and still when off screen.
- Give characters and the ball their own collision groups so bodies do not trap it (`roblox-collision-groups`).
- Send ball effects, not ball positions, over your own remotes. Physics already replicates it.

## Controls

| Action | Keyboard and mouse | Gamepad | Touch |
| --- | --- | --- | --- |
| Shoot | Hold left click | Right trigger | Large hold button |
| Pass | Right click or F | A | Medium button |
| Tackle | E | B | Button that shows without the ball |
| Skill move | Q | X | Swipe on a small pad |
| Sprint | Shift | Left stick click | Toggle |

Aim from camera direction so touch players do not need precise taps.

## Accessibility

Patterns on kits as well as colors, a ball outline option, reduced goal effects, and hold-to-charge or tap-twice charging.

## Bots and filling a match

A public pitch is rarely full. A simple bot holds a spot that shifts toward the ball, presses only if it is the closest on its team and passes forward after a short pause. Make bots a little worse than the average player, remove one the moment a person joins and never let a bot take the winning shot from a human who is better placed. Test a match with bots alone: if the ball gets stuck in a corner for ten seconds, add a referee drop that returns it to the nearest open spot.

## First three updates

1. Week 1: ball feel, steals, and a report button.
2. Week 3: keeper improvements and party queue.
3. Week 6: ranked season with cosmetic rewards.

## Checklist

- [ ] The first touch happens within 20 seconds of joining.
- [ ] A player can see why they lost the ball.
- [ ] Goals are never decided on a client.
- [ ] Uneven teams are handled.
- [ ] Kit names, crests and competitions are original.
