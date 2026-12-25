# Tennis, wrestling and other sports: deeper design

## Racket rallies

Compute the ball as arcs from the server clock and judge each swing against where the ball should be. The player chooses a shot and a direction.

```luau
export type Shot = { airTime: number, depth: number, risk: number }

local SHOTS: { [string]: Shot } = {
	Drive = { airTime = 0.9, depth = 30, risk = 0.10 },
	Lob = { airTime = 1.6, depth = 34, risk = 0.05 },
	Drop = { airTime = 1.0, depth = 8, risk = 0.20 },
	Smash = { airTime = 0.55, depth = 26, risk = 0.30 },
}

local function land(shot: Shot, side: number, aim: number, timing: number, rng: Random): Vector3
	local wobble = shot.risk * math.abs(timing) * 40
	local x = math.clamp(aim, -1, 1) * 16 + rng:NextNumber(-wobble, wobble)
	local z = side * (shot.depth + rng:NextNumber(-wobble, wobble))
	return Vector3.new(x, 0, z)
end

return { SHOTS = SHOTS, land = land }
```

`timing` runs from minus 1 to 1, with 0 perfect. A risky shot hit late can sail out, which makes safe shots worth choosing. Scoring in tennis (15, 30, 40, deuce) is charming but confuses newcomers, so consider plain points in casual play.

## Table tennis and badminton

Let the paddle follow the pointer or stick, and take swing speed and curve as power and spin. The server receives one small message per hit with position and velocity, checks they are near the ball path and within limits, and sends the new arc.

## Move design

| Action | Beats | Loses to |
| --- | --- | --- |
| Quick strike | Grab wind up | Block |
| Grab | Block | Quick strike |
| Block | Quick strike | Grab |
| Heavy move | A tired or stunned foe | Everything, if read |

Three options in a triangle give a mind game with very few buttons.

## Push out and contests

Sumo: charge, sidestep and brace, with pushes as server applied impulses and the ring edge as the only loss. Arm wrestling: a moving marker and a press window, faster as the match goes on, with training that widens the window a little. Cap training advantages in ranked so skill still counts.

## Tournaments

An 8 player bracket fits a server. Seed by rating, play two matches at once, show the tree on a board and let eliminated players cheer with fixed reactions. Give everyone a small reward for finishing.

## Career and management

A promotion or club layer, with seats, fans and a roster, adds a tycoon goal around the matches. Keep it optional and make the fighting stand alone (`roblox-tycoon`).

## Content plan

Start with one arena, one court, six moves or shots and bots. Add surfaces that change bounce, ring types, entrance pieces and a weekly champion title. New moves should add a choice, not replace an old one with a stronger one.

## Server size

Duels suit hubs of 10 to 20 with several courts. Tag matches need four players and clear turn signals.

## Performance

Ragdolls and particles are the main costs. Allow one ragdoll per bout and remove it quickly. Spectator crowds should be still or very few.

## Controls

| Action | Keyboard and mouse | Gamepad | Touch |
| --- | --- | --- | --- |
| Strike or swing | Click | X | Big button |
| Grab or alternate shot | E | Y | Second button |
| Block or lob | F, held | Left trigger | Hold button |
| Pin or special | R | B | Context button |
| Kick out | Space | A | Tap anywhere |

## Accessibility

A hold-to-kick-out option in place of rapid pressing, referee calls in text and sound, markers for ball landing and reduced flashes.

## Handling delay in duels

Two players never see quite the same moment. Show your own wind up at once, let the server decide the result and design windows wide enough that a normal connection can respond: a readable attack should take at least 0.4 seconds from tell to contact. In rankings, prefer servers near both players and record ping with each match so you can see whether losses follow delay rather than skill.

## First three updates

1. Week 1: balance from move usage data and input fixes.
2. Week 3: brackets and a second venue.
3. Week 6: a new style with a clear counter, plus rankings.

## Checklist

- [ ] Every attack has an answer.
- [ ] A count or point is never ambiguous.
- [ ] Bots fill an empty queue.
- [ ] Waiting players can watch and react.
- [ ] Fighters and titles are original.
