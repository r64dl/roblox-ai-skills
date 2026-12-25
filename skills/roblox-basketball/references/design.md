# Basketball: deeper design

## Player builds

```luau
export type Build = {
	name: string,
	shooting: number,
	finishing: number,
	handling: number,
	defense: number,
	rebounding: number,
}

local BUDGET, CAP = 300, 90

local function valid(build: Build): boolean
	local stats = { build.shooting, build.finishing, build.handling, build.defense, build.rebounding }
	local total = 0
	for _, value in stats do
		if value ~= value or value < 25 or value > CAP then
			return false
		end
		total += value
	end
	return total <= BUDGET
end

return { valid = valid }
```

A fixed budget keeps builds different without making any one better at everything. The server checks the build whenever it is saved or equipped. Stats should widen or narrow windows a little, never replace timing.

## Moves and counters

| Offense | Beaten by | Punishes |
| --- | --- | --- |
| Crossover | Staying back | Reaching for a steal |
| Step back | Closing fast | Sagging off |
| Pump fake | Waiting | Early jumps |
| Drive | Body position | A defender too high |
| Pass | Reading the lane | A double team |

Every move needs an answer. Animate a readable wind-up of at least a few frames, and let the server decide a stumble from who committed first. Ankle breakers are fun because they are rare.

## Rebounds and loose balls

After a miss, the ball is a normal physics object owned by the server. A jump button raises a catch volume above the player for a short time. If two players overlap the ball, favor the one with position between ball and hoop, then rebounding stat, then chance. After a steal or defensive rebound in half court, the team must take the ball past the line before it can score.

## Dunks

Allow a dunk when a driving player is close, has speed and the lane is clear enough. A jumping defender near the rim can block if timed well. Play dunk animations without moving control away for long, and check the start distance on the server.

## Courts and matchmaking

- Each court is its own state machine: waiting, playing, finished. Keep them in one module with a table per court.
- Players step on a marked circle to claim a side. Winners stay, up to a limit of three games.
- A practice hoop needs no opponents and records your streak.
- Ranked queues can use reserved servers (`roblox-teleport-matchmaking`).

## Server size

A park with four half courts suits 18 to 24 players. A single full court arena needs 10 to 14 with spectators.

## Content plan

Start with one park, one indoor arena and ten cosmetics. Add a themed court each season, a new dribble style each few weeks, and a weekly event such as three point contest or king of the court. Career objectives give solo goals between games.

## Progression

Show win rate, points and assists on a profile. Reputation or park rank can unlock cosmetic rooms and jerseys. Reward assists and rebounds as much as points, or nobody will pass.

## Performance

- One ball per court and tween or compute arcs on the server at a modest rate, smoothing on clients.
- Crowd and arena detail costs more than the players. Keep it flat.
- Particle aura effects should be limited and off for distant courts.

## Controls

| Action | Keyboard and mouse | Gamepad | Touch |
| --- | --- | --- | --- |
| Shoot or jump | Hold Space or click | X, held | Large hold button |
| Pass | E | A | Button |
| Dribble move | Z, C, V | Right stick flick | Swipe on a pad |
| Steal or contest | F | B | Button on defense |
| Sprint | Shift | Right trigger | Toggle |

Swap button labels when possession changes.

## Accessibility

Offer a larger meter, a sound cue at the peak, a mode where release is not timed with slightly lower odds, and jersey patterns for color vision.

## Out of bounds and dead balls

Every possession needs a clean restart. When the ball leaves the court, give it to the other team at the nearest sideline spot, and give the passer two or three seconds with no steals. If a ball rests on the rim or behind the board, respawn it after a short delay. Log how often this happens, since a high count usually means the court walls or the hoop collision parts need work.

## First three updates

1. Week 1: meter tuning from make rate data and court queue bugs.
2. Week 3: pass targeting and a new park.
3. Week 6: ranked season with builds locked per match.

## Checklist

- [ ] Shot feedback says why it missed.
- [ ] A contested shot is visibly contested.
- [ ] A new player touches the ball within 30 seconds.
- [ ] No paid item adds stats in ranked.
- [ ] Every court recovers if all players leave mid game.
