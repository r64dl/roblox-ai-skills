# Deflect the ball: deeper design

## Fairness under delay

The player sees the ball later than the server moves it, and their press arrives later still. Three things help.

- Send the ball's state with a server time, using `workspace:GetServerTimeNow()`, and let each client draw it forward to the present. Smooth toward corrections and never snap.
- Allow a grace period: when the ball reaches the target and no parry has arrived, wait up to 0.1 s before judging.
- Cap the allowance. A player with a very slow connection should not get a much wider window than everyone else.

The sample moves an anchored part, which is simple and fine for a first version. For smooth play, keep the ball as server numbers, send updates over an `UnreliableRemoteEvent` and draw a local copy (`roblox-network-optimization`).

## Ability data

Abilities should change the duel without removing timing.

```luau
export type Ability = {
	id: string,
	cooldown: number,
	duration: number,
	needsBeingTargeted: boolean,
}

local ABILITIES: { [string]: Ability } = {
	Curve = { id = "Curve", cooldown = 12, duration = 0, needsBeingTargeted = true },
	Step = { id = "Step", cooldown = 18, duration = 0.2, needsBeingTargeted = false },
	Freeze = { id = "Freeze", cooldown = 30, duration = 0.6, needsBeingTargeted = true },
}

local function canUse(ability: Ability, now: number, readyAt: number, targeted: boolean): boolean
	return now >= readyAt and (targeted or not ability.needsBeingTargeted)
end

return { ABILITIES = ABILITIES, canUse = canUse }
```

| Ability | Effect | Counter |
| --- | --- | --- |
| Curve | The parried ball swings wide before homing | Watch, do not press early |
| Step | A short dash sideways | The ball still homes |
| Freeze | The ball hangs, then resumes | Count the beat |
| Swap | Trade places with another player | Long cooldown |

Never ship an ability that makes a player immune for more than a moment.

## Modes

- **Duel finale**: when two remain, pull them to a small ring and face them off.
- **Teams**: the ball only targets the other team, and a teammate can spend a revive.
- **Two balls**: for large servers, in different colors, never both on one player.
- **Catch and dodge**: balls are thrown by players, a catch revives a teammate, and a dash dodges. Server owns each throw and checks the catch the same way as a parry.
- **Practice**: a wall that returns the ball at a chosen speed. New players need it badly.

## Reading the ball

Speed tiers should change look and sound in steps: white, then yellow, then red with a longer trail. Add a ring on the floor under the ball to show distance. These cues are the content of the game, so spend art time here before spending it on skins.

## Progression

Coins for surviving and winning, ranks from wins with a floor so beginners cannot fall forever, blade skins, finishers, emotes. Keep a free path to every ability. A visible win streak above heads gives the lobby a target.

## Server size

Ten to sixteen players gives long enough chains without endless waiting. Fill early rounds with bots that miss sometimes, so a player alone can learn.

## Performance traps

- A finisher effect from every knockout stacking up. Keep one at a time.
- Replicating the ball part at full rate plus a client copy, which shows two balls. Keep the server copy out of view or remove it.
- Trails that grow with speed without a cap.

## The lobby and the wait

Knocked out players are most of the server by the end of a round, so give them something: a practice wall, a small obstacle course, or a prediction of the winner for a cosmetic point with no money or bought currency involved. Start the next round within ten seconds of the last one ending, and let late joiners stand in at once.

## Controls

| Action | Keyboard and mouse | Touch | Gamepad |
| --- | --- | --- | --- |
| Parry | F or click | Tap a large button | R1 |
| Ability | Q | Smaller button | X |
| Aim | Camera | Drag | Right stick |

Offer an auto-aim setting that sends the ball to the nearest opponent for players who find camera aim hard.

## Accessibility

Color must not be the only speed or target cue. Use an icon over the target, a sound for being targeted and optional controller rumble. Provide a flash-reduction setting.

## First three updates

1. Week 1: adjust growth and window from how long rounds last.
2. Week 3: one ability and the practice wall.
3. Week 6: team mode and a season of blades.

## Checklist

- [ ] A first-time player parries once in their first round.
- [ ] Spamming the button loses.
- [ ] The target always knows they are the target.
- [ ] Rounds end even if two experts meet, since speed keeps rising.
- [ ] Bought items change looks, not the window.
