# Liminal horror: deeper design

## What makes a space liminal

Use a place built for people, then take the people away and bend one rule.

| Ingredient | Example |
| --- | --- |
| Familiar purpose | Waiting room, changing room, hotel hall |
| Repetition with flaws | Identical doors, one hung upside down |
| Wrong scale | A ceiling far too high, a corridor too narrow |
| Signs of use | A warm cup, a running tap |
| Impossible link | A stair up that arrives below |
| Steady sound | Fans, pipes, a distant announcement |

Soft, even light is often more unsettling than darkness. Save darkness for a level about darkness.

## Levels as data

```luau
export type LevelDef = {
	id: string,
	name: string,
	goal: string,
	items: number,
	creature: string?,
	roomWeights: { [string]: number },
}

local function pickRoom(level: LevelDef, rng: Random): string?
	local names: { string } = {}
	local total = 0
	for name, weight in level.roomWeights do
		table.insert(names, name)
		total += weight
	end
	table.sort(names) -- same seed must give the same room
	local roll = rng:NextNumber() * total
	for _, name in names do
		roll -= level.roomWeights[name]
		if roll <= 0 then
			return name
		end
	end
	return names[#names]
end

return { pickRoom = pickRoom }
```

For story levels, hand build the important rooms and generate only the stretches between them.

## Placing the goal

Choose item and exit cells from the level seed at a set distance from spawn, for example 6 to 12 cells for items and farther for the exit. Force those cells to load an authored room. Add a faint cue that carries: a phone ringing, a draught, a light color. Without a cue, an endless maze is just chores.

## Creatures

Give each one a single rule that players can discover.

| Rule | What players learn |
| --- | --- |
| Hunts noise | Walk, do not sprint |
| Moves only when unwatched | Keep one person looking |
| Fears running water | Plan routes past taps |
| Follows the last in line | Take turns at the back |

Run sight and path checks on the server a few times a second. Spawn out of view and at a distance, and despawn after a while to restore calm. A jump scare without a warning sound teaches nothing.

## Sound map

Sound carries more than sight here. Give each room kit a base loop, then add small local sources: a vent, a dripping pipe, a far lift bell. Play them on the client and fade them by distance. Reserve one sound for danger and never reuse it as decoration. Test with headphones and a phone speaker, since low hums vanish on small speakers.

## Extraction variant

Players enter with a few tools, pick up samples and must reach a lift to keep them. Loot stays server side in a run bag and moves to the profile only at the exit. Deeper floors pay more and have less light. Losing a run should cost the bag, never bought items.

## Progression

A journal of levels seen, creatures learned and notes found. Cosmetics for suits and lamps. Hidden exits that lead to bonus levels reward the curious, and give videos something to show.

## Server size and social play

One to six per group in a reserved server. Voice makes this type, but do not depend on it: add pings and a simple whistle. Show friends' flashlights clearly. Let a downed player be carried or revived.

## Performance

- Reuse room models and keep each under a few dozen parts.
- Turn off shadows on ceiling panels and use few real lights.
- Cap cells built per step if frame time spikes.
- Use instance streaming with atomic room models, and test teleports (`roblox-streaming`).
- Destroy connections and sounds with their room (`roblox-events-cleanup`).

## Touch and gamepad

Move, look, sprint, flashlight and one context button. Never require a quick precise tap during a chase. On gamepad, sprint on a stick click or bumper and flashlight on Y.

## Accessibility

Captions with direction for sounds that matter, a reduced flicker option, a brightness slider and a field of view setting to ease motion sickness. Avoid strong head bob.

## First three updates

1. Week 1: fix places where players get stuck and clearer goal cues.
2. Week 3: a level with its own rule and one creature.
3. Week 6: a secret exit and journal rewards.

## Checklist for a designer

- [ ] Every level can be named by its look in a thumbnail.
- [ ] The goal is clear without a wiki.
- [ ] The creature has a rule players can learn.
- [ ] Walking far does not slow the server.
- [ ] All places and creatures are original.
