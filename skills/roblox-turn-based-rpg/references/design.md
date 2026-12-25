# Turn-based RPG: deeper design

## Data model

Skills are data with a small set of effects, so new content rarely needs new code.

```luau
export type Effect =
	{ kind: "Damage", power: number }
	| { kind: "Heal", power: number }
	| { kind: "Status", status: string, turns: number }
	| { kind: "Focus", amount: number }

export type Skill = {
	id: string,
	cost: number,
	target: "Self" | "Ally" | "Enemy" | "AllEnemies",
	effects: { Effect },
}

export type Status = { id: string, turns: number, stacks: number }

export type RunSave = {
	version: number,
	seed: number,
	floor: number,
	party: { { class: string, hp: number, skills: { string } } },
	relics: { string },
	gold: number,
}

local Cleave: Skill = {
	id = "Cleave",
	cost = 2,
	target = "AllEnemies",
	effects = { { kind = "Damage", power = 0.8 } },
}

return Cleave
```

Save a run between battles, not inside them. On rejoin, restart the current battle from its beginning with the same seed so leaving is not a reroll.

## Statuses that make combos

| Status | Effect | Partner play |
| --- | --- | --- |
| Soaked | Next shock hits harder | One wets, another shocks |
| Marked | Takes more from the next hit | Sets up the heavy hitter |
| Burning | Damage at turn start | Rewards stalling behind guards |
| Stunned | Loses one turn, then immune once | Stops a big attack |

Always give immunity after a stun so nobody is locked out of the game.

## Timed actions

A tap at the moment of impact adds depth, but the server cannot know what the player saw. Send the impact time using `workspace:GetServerTimeNow()`, let the client report the moment of the press, accept only a time close to that impact and received within a short delay, and cap the benefit (for example, half damage, never zero). Offer an assist setting that blocks automatically for a little less.

## Deckbuilder variant

Replace skill buttons with a hand drawn from the player's deck, three energy a turn, and a choice of one card out of three after each win. Removing cards should be as valuable as adding them. In co-op, let all players play during a shared phase and end it when everyone presses ready or the timer runs out.

## Content plan

Launch with 3 classes, 8 skills each, 15 enemies with visible habits, 3 bosses and one full region. Each enemy should ask a question: the one that charges up asks you to guard or stun, the one that heals asks you to focus. Write your own world and creatures. If you borrow a mood from a famous series, do not borrow its names or art.

## Progression

Story games unlock skills by level and party members by chapter. Roguelikes unlock new cards and classes into the pool, not flat power. Both need a visible next unlock on the result screen.

## Social play and server size

Battles for 1 to 4 players inside servers of 20 to 50 work well: others can see a fight and ask to join at the next round. Scale enemy health with party size and give each player their own reward choice.

## Performance

Turn-based games are light. The traps are UI rebuilt every update, sound and particle objects left behind, and battle tables never removed when everyone leaves.

## Controls and accessibility

Every action must work with taps and with gamepad selection, so set selected objects when menus open. Offer large text, battle logs that can be scrolled, icons beside colors and a no-time-limit option for solo play.

## First three updates

1. Balance from win rates per class and per boss.
2. A new region and two enemies that use a new status.
3. A new class that opens different combos with the old ones.

## Checklist

- [ ] A first battle teaches guard without a wall of text.
- [ ] Each class wins the first boss.
- [ ] The log explains why damage happened.
- [ ] Disconnects never stall a party.
- [ ] Odds for traits are shown and match the server.

## Enemy intent

Pick each enemy's next move at the end of its turn and store it, so the icon the player saw is the move that happens. Vary intent by simple rules a player can learn: a shaman heals when an ally is below half, a brute charges every third turn. Random choice is fine for weak foes, but bosses should follow a pattern with one surprise at half health. Let a stun or guard break cancel a charged attack, which turns reading the icon into the best play in the game.
