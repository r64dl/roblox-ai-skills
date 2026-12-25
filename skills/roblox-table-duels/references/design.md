# Table duels: deeper design

## Table state and rule modules

Keep seating, timers and forfeits in one controller, and put each game in a small module with the same four functions. A new table game then costs one file.

```luau
export type Move = { kind: string, value: number }

export type Rules<S> = {
	create: (players: number, rng: Random) -> S,
	legal: (state: S, seat: number, move: Move) -> boolean,
	apply: (state: S, seat: number, move: Move) -> number?, -- returns the losing seat, or nil
	view: (state: S, seat: number) -> { [string]: any }, -- only what this seat may see
}

export type Glass = { level: number, limit: number }

local Pour: Rules<Glass> = {
	create = function(_players, rng)
		return { level = 0, limit = rng:NextInteger(70, 100) }
	end,
	legal = function(_state, _seat, move)
		return move.kind == "pour" and move.value % 1 == 0 and move.value >= 5 and move.value <= 25
	end,
	apply = function(state, seat, move)
		state.level += move.value
		return if state.level > state.limit then seat else nil
	end,
	view = function(state, _seat)
		return { level = state.level } -- the limit stays secret
	end,
}

return Pour
```

The pouring game is a second variant worth building: each turn you must add at least a little, more is bolder, and nobody knows the exact brim. Show the brim getting nervous (ripples, a creaking glass) from level 60 upward, so the tension is readable and still uncertain.

## More rules that work at a table

| Game | Choice per turn | Hidden part |
| --- | --- | --- |
| Loose tooth | Press one tooth of a friendly monster | Which tooth snaps |
| Block stack | Pull one block | A stability number on the server |
| Secret cards | Play face down and claim a value | The real card |
| Buzzer | Press when the light changes | The random delay |
| Grid sink | Call one square | Where each boat was placed |

For towers, do not use real physics to decide the loser. Physics differs with lag and ownership. Keep a number for risk on the server, roll against it, then play the fall as an effect.

## Speed duels and latency

When first answer wins, a player with a slower connection starts behind. Two honest options: give both a fixed window and score by correctness first, or let both finish and compare each client's time only within a sensible bound of the server's measure. Never accept a reaction time of a few milliseconds.

## Camera and reveal

The reveal is the product. Cut to the chosen object, hold for half a second, play one sound, then show the winner's and loser's reactions. Vary the reaction with cosmetics. Keep it gentle: a splash, a puff of feathers or a jack-in-the-box suits all ages better than injury.

## Content plan

Launch with one game at its best and three looks for the table. Add choice through modifiers before new games: two bad berries, a skip card both players get once, a double turn. Offer them as separate labelled tables so players know the rules before sitting.

## Progression and social play

- Track wins, best streak and games played. Show streak above the head only while it is running.
- Unlock chairs, cups and win poses at play counts as well as win counts, so losers progress too.
- Offer rematch first and "new opponent" second.
- Friends sit together by invitation. A "friends only" switch on a table helps.
- Servers of 16 to 30 give enough strangers to fill tables without a long walk.

If players can chat at the table, use Roblox's chat and do not build your own text channel without filtering (`roblox-chat`).

## Computer opponent

A bot keeps a quiet server alive. Give it a random delay of one to four seconds, legal moves only and a simple taste, such as cautious or bold. Label it as a bot. Do not give it access to hidden state, and do not let bot wins count toward leaderboards.

## Performance

- Tables are cheap. The costs come from reveal effects and many spot lights, so light tables with a few shared sources.
- Run camera work and tweens on each client.
- Send short events, not the whole state, and resend the full view only when someone rejoins the table.

## Controls and accessibility

- Choices are large world or screen buttons that work with tap, click and a gamepad selection ring.
- Gamepad: move between choices with the stick, confirm with A, and highlight the selection with an outline.
- Mark turn with position and an arrow, not color only.
- Give a sound at your turn and at three seconds left.
- Offer reduced camera shake and no flashing reveals.

## First three updates

1. Week 1: fix seat problems, tune timer and pause from real matches, add rematch polish.
2. Week 3: a second table game and two cosmetic sets.
3. Week 6: a knockout event where eight seated players play down to one, on a schedule.

## Checklist

- [ ] A new player is in a match within 30 seconds.
- [ ] The rule fits on the table sign.
- [ ] No client ever receives hidden information before the reveal.
- [ ] Leaving at any moment frees the table.
- [ ] Nothing bought changes the odds.
- [ ] Losing is funny enough to rematch.
