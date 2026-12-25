# American football, baseball and hockey: deeper design

## Downs as data

The server keeps one record of the drive and changes it only when a play ends.

```luau
export type Drive = {
	offense: "Home" | "Away",
	down: number,
	line: number,
	target: number,
}

local function endPlay(drive: Drive, spot: number): (Drive, string)
	-- Field positions run 0 to 100 toward the current offense's goal.
	if spot >= 100 then
		return drive, "Touchdown"
	end
	if spot >= drive.target then
		return { offense = drive.offense, down = 1, line = spot, target = math.min(spot + 10, 100) }, "FirstDown"
	end
	if drive.down >= 4 then
		local other: "Home" | "Away" = if drive.offense == "Home" then "Away" else "Home"
		local flipped = 100 - spot
		return { offense = other, down = 1, line = flipped, target = math.min(flipped + 10, 100) }, "Turnover"
	end
	return { offense = drive.offense, down = drive.down + 1, line = spot, target = drive.target }, "Next"
end

return { endPlay = endPlay }
```

## Passing and catching

The quarterback picks a target spot by aiming. The server computes an arc with a flight time and sends start, velocity and time to all clients. A receiver or defender catches by pressing within a short window while within reach of the arc. If both do, favor the one closer to the ball and facing it, and call a drop when nearly equal. Show the landing spot to the receiver only, or the defense reads every throw.

Offer three to five plays with drawn routes. A receiver following the route gets a ghost line, and one who improvises is allowed.

## Tackling

A dive with a short reach and a recovery time. The server checks distance from the ball carrier at the moment of the dive. Carriers get one juke on a cooldown. Keep ragdoll time under 2 seconds (`roblox-ragdoll`). Flag football, where a tackle is pulling a flag, is a gentle option.

## Hockey

Skating is movement with low friction: accelerate slowly, turn in arcs and offer a hard stop. The puck follows the carrier's stick position and pops loose on a check. Goalies need a butterfly button and a glove side choice more than free movement. Icing and offside rules can wait for a ranked mode.

## Fielding

Keep it simple. When a ball is hit, show a landing circle. The nearest fielder is highlighted, moves to it and catches automatically if inside the circle. Throwing is a tap on a base. Base runners choose to go or hold with one button.

## Content plan

| Stage | Addition |
| --- | --- |
| Launch | One mode, one field, bots, team colors |
| Next | Second field with weather, more pitches or plays |
| Later | Ranked, crews or clubs, a cup weekend |
| Ongoing | Celebrations, kits, training drills |

Drills such as home run derby or a quarterback accuracy range give lone players value and teach timing.

## Server size and social play

Duels work in pairs inside a lobby of 10 to 20. Full team games need 14 to 22 slots, so fill with bots and let joiners take over a bot between plays. Crews with a shared name and colors give reasons to return, and any typed name must be filtered (`roblox-text-filtering`).

## Performance

One ball, a handful of players and a stadium. The stadium is the risk: use repeated low detail seats, few lights and no animated crowd models.

## Controls

| Action | Keyboard and mouse | Gamepad | Touch |
| --- | --- | --- | --- |
| Aim | Mouse | Left stick | Drag on the target |
| Pitch, swing, throw | Click | Right trigger | Large button |
| Catch or tackle | E | A | Context button |
| Sprint | Shift | Left stick click | Toggle |
| Switch pitch or play | 1 to 3 | D-pad | Icons at bottom |

## Accessibility

Slow pitch practice, a sound cue at release, ball trail for visibility, team markers by shape and a rules card available at any time.

## Choosing roles without arguments

Give the key role, such as pitcher or quarterback, by rotation with a visible queue. After an inning or a set number of drives, pass it on. Let a player skip their turn, and move a bot in when nobody wants the job. In ranked matches, lock roles before the game starts so nobody is surprised.

## First three updates

1. Week 1: timing windows tuned from swing data, bot behavior.
2. Week 3: a new pitch or three new plays.
3. Week 6: ranked duels and season cosmetics.

## Checklist

- [ ] Every play ends with a readable call.
- [ ] Waiting players have something to do.
- [ ] Timing is judged on the server.
- [ ] A leaver does not freeze the game.
- [ ] Teams and logos are original.
