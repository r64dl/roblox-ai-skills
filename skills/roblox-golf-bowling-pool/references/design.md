# Golf, bowling, pool and target sports: deeper design

## Scoring bowling

Scoring is the part most often written wrong. Keep the list of rolls and compute the score from it.

```luau
local function bowlingScore(rolls: { number }): number
	local total, i = 0, 1
	for _ = 1, 10 do
		local first = rolls[i]
		if not first then
			break
		end
		local second, third = rolls[i + 1] or 0, rolls[i + 2] or 0
		if first == 10 then
			total += 10 + second + third
			i += 1
		elseif first + second == 10 then
			total += 10 + third
			i += 2
		else
			total += first + second
			i += 2
		end
	end
	return total
end

return { bowlingScore = bowlingScore }
```

Test it with all gutters, all spares and twelve strikes, which must give 300.

## Pool rules

The referee is a small state machine. Record during each shot the first ball touched, balls pocketed, whether a rail was hit after contact and whether the cue ball fell. Judge only after everything stops. Give ball in hand for a foul, and show the reason in words.

Roblox physics can feel loose for many touching balls. A custom simulation is often better for pool: balls as circles on a flat table, fixed time steps on the server, and clients replaying the same steps. It is also repeatable, which real physics across devices is not.

## Spin and wind

- Pool: a dot on a picture of the cue ball chooses follow, draw or side. Apply it as a change after the first contact.
- Golf: wind as an arrow with a number, constant for the hole. Spin adds a small curve.
- Bowling: release position, angle and hook. Hook grows as the ball slows.

Introduce one of these at a time, and allow a beginner mode that hides them.

## Course and venue design

| Hole | Teaches |
| --- | --- |
| Straight lane | Power |
| Dogleg | Bank shots |
| Ramp over water | Committing to speed |
| Windmill | Timing |
| Two routes | Risk against safety |

Theme sets of nine share props and save building time. Give every hole a par you have tested with real players.

## Venues around the game

A hall or clubhouse with several tables lets people watch, chat and challenge. Sitting at a table starts a match. Spectators get the same camera as players, read only.

## Progression

Unlock venues by wins or level rather than by spending. Trick shot challenges and daily targets give lone players goals. Cues and balls should change looks, or change stats by very little with matched ranked rules.

## Server size

A social hall holds 16 to 30 with many tables. A golf course works with groups of 4 to 6 playing separate copies of holes, or reserved servers (`roblox-teleport-matchmaking`).

## Performance

Sleeping balls cost little, moving ones cost more. Run each table only while a shot is live. For custom simulation, send the stroke and the final positions, not every frame.

## Controls

| Action | Mouse | Gamepad | Touch |
| --- | --- | --- | --- |
| Aim | Move or drag | Left stick, D-pad for fine steps | Drag around the ball |
| Power | Pull back and release | Hold right trigger | Pull a side slider |
| Spin | Click the ball icon | Right stick | Tap the ball icon |
| Camera | Right drag | Bumpers | Two fingers |
| Overhead view | V | Y | Button |

Fine aim matters more here than speed. Offer a slow adjust mode.

## Accessibility

Ball numbers as well as colors and stripes, a longer aim line option, untimed practice and large score text.

## Waiting turns well

Turn games lose players in the gaps. Let others look around the hole or table while someone aims, show their predicted position in the score order, and allow simultaneous play in mini golf by giving every player their own ball with no collisions. For casual rooms, simultaneous play removes most of the waiting and then needs only a per player stroke state instead of a single turn index.

## First three updates

1. Week 1: stuck balls, camera and turn timer.
2. Week 3: a new themed set or table mode.
3. Week 6: ranked play and a weekly trick shot.

## Checklist

- [ ] A first shot happens within 15 seconds of joining.
- [ ] Every ball eventually stops.
- [ ] The scorecard matches a hand count.
- [ ] A leaver never freezes the turn order.
- [ ] No real brands on balls, cues or courses.
