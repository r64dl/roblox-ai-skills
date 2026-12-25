# Elimination game shows: deeper design

## A show is a schedule

```luau
export type Skill = "nerve" | "memory" | "balance" | "social" | "speed"
export type Segment = { name: string, skill: Skill, seconds: number, keep: number, minimum: number }

local SHOW: { Segment } = {
	{ name = "Stop and Go", skill = "nerve", seconds = 60, keep = 0.7, minimum = 4 },
	{ name = "Memory Bridge", skill = "memory", seconds = 75, keep = 0.6, minimum = 3 },
	{ name = "Shrinking Stage", skill = "balance", seconds = 45, keep = 0.3, minimum = 2 },
}

return SHOW
```

`keep` is the share you aim to keep, which you reach by tuning the round, not by removing people at random. `minimum` is how many must remain for the next segment to make sense; below it, jump to the final.

## The memory bridge

The server picks the safe side of each pair and never sends it to clients before it is revealed. Panes look identical.

```luau
local safe: { number } = {}

local function build(rows: number, rng: Random)
	table.clear(safe)
	for row = 1, rows do
		safe[row] = rng:NextInteger(1, 2)
	end
end

local function holds(row: number, side: number): boolean
	return safe[row] == side
end

return { build = build, holds = holds }
```

On touch, break the wrong pane on the server. Do not put the answer in a name or attribute, because clients can read them. Fixed order is unfair to whoever goes first, so rotate the order each show or let a study phase flash the path to everyone.

For quiz bridges, check your facts, avoid trick wording, and give reading time.

## Voting

A vote round needs one vote per living player, a hidden tally until the end, a visible tie rule and protection against piling on. Rounds that target a person can turn into bullying: use set phrases for accusations, let players leave with dignity, and give a report path (`roblox-moderation-bans`). If players can type a speech, filter it.

## Balancing by the numbers

Record, for each segment, how many entered, how many survived and how many quit the server within a minute of going out. Aim each segment at its keep share by changing time limits, gap sizes or signal speed. If everyone survives, the round felt like a walk; if almost nobody does, later rounds are empty and most of the server is watching.

Finals need their own design. A shrinking platform, a relay of the earlier skills or a slow memory duel works well with two to six people. Set a hard time limit with a clear tiebreak, such as distance to the goal, so a cautious pair cannot stall the show forever. When only one contestant remains early, skip to the celebration rather than making them play alone.

## Host and pacing

The host carries the mood: a short welcome, the rule, a countdown, one reaction to the result. Keep every line under five seconds and skippable for returning players. Change music between safe and tense moments, and leave a second of quiet before each reveal.

## Spectators

Offer follow cameras, a harmless cheer, a prediction of the winner for cosmetic points with no paid entry, and a side arena for those who are out. Do not let spectators decide who survives unless every contestant agreed to that format.

## Roles

A guard or host role for a volunteer adds life if it only has harmless tools. Scripted characters are safer than paid players holding power over others.

## Content plan

Launch with four segments and two finals. Draw three per show at random with a rule that the skills differ. Add one segment every two weeks and theme a season with a new set and host outfit.

## Progression

Count wins, rounds survived and shows played. Reward all three, so a player who never wins still moves forward.

## Server size and social play

Fifteen to thirty. Start with bots or a short wait when quiet. Let friends stand together at spawn and join private shows.

## Performance

- Check movement only for living contestants during red.
- Animate the host and big props on clients.
- Reuse pooled breaking panes.
- Keep ragdolls short and remove them.

## Touch, gamepad and access

Movement, jump and an emote are enough. Add a stop button that halts the character instantly, which helps thumbstick users during red. Pair every color signal with a word and sound, reduce flashing and keep scares mild (`roblox-content-policy`).

## First three updates

1. Balance each segment toward its keep share.
2. A new final and spectator side game.
3. Private shows with a chosen schedule.

## Checklist

- [ ] The rule is shown before the round starts.
- [ ] No answer can be read from the client.
- [ ] Out players can watch or play at once.
- [ ] Theme and characters are your own.
- [ ] Paid items do not decide the winner.
