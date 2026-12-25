# Spot the anomaly: deeper design

## Content is the game

Code for this type is small. The clue library decides how long people play. Describe each clue as data so that writers can add them without touching logic.

```luau
export type ClueDef = {
	id: string,
	kind: "look" | "sound" | "behavior" | "tool" | "papers",
	difficulty: number, -- 1 obvious to 3 subtle
	minNight: number,
	journalText: string,
}

local function available(clues: { ClueDef }, night: number, maxDifficulty: number): { ClueDef }
	local result: { ClueDef } = {}
	for _, clue in clues do
		if clue.minNight <= night and clue.difficulty <= maxDifficulty then
			table.insert(result, clue)
		end
	end
	return result
end

return { available = available }
```

## Five families of clues

| Family | Example idea | Note |
| --- | --- | --- |
| Body | One extra finger, a reversed knee | Keep it readable at a distance |
| Behavior | Never blinks, answers before being asked | Needs a moment of waiting |
| Sound | Footsteps that do not stop | Add a visual cue too |
| Records | Name tag and ticket differ | Good for tools and careful players |
| World | A clock runs backward, a window shows day | Strong in looping spaces |

Write "false alarms" too: normal people who are tired, odd or oddly dressed, but who show no real clue. State in the rules what counts, so that strange clothing alone is never an anomaly. Never make a clue out of a real disability, skin color, body type or culture.

## Looping corridor variant

One hallway, two exits. Walk on if it is normal, turn back if it is not. Three rules make it work:

1. The first loop is always normal.
2. A wrong choice returns the counter to zero, or in a gentler mode, back one.
3. Changes already found show up less often until all have appeared.

Build the hallway once. Store each change as a function that alters the hallway and returns a function that undoes it. Run changes on the server so all co-op players see the same thing, and reset fully before the next loop. With instance streaming on, make sure the whole loop is loaded (`roblox-streaming`).

## Pacing a night

| Part | What happens |
| --- | --- |
| Opening | Two easy, normal cases that teach the tools |
| Middle | Mixed cases, one scripted oddity between them |
| Late | Power flickers, a second task competes for attention |
| End | One hard case, then daylight and pay |

Silence is part of the pacing. Let normal cases feel boring enough that the player relaxes.

## Consequences

A mistake should be seen: a chair left empty, a new scratch on the wall, a shorter fuse for the lights. Save the loud scare for the final strike. Skip it with a shorter version on repeat deaths.

## Progression

- A journal that fills with each clue the player has caught, with hidden slots for the rest.
- New nights with new rules, not just faster ones.
- Money from correct calls buys tools that make checking more comfortable, such as a better flashlight.
- Alternate endings for perfect nights.

## Server size and social play

One to four players per shift. With friends, split the work: one checks papers, one watches the camera, one holds the door. Let everyone mark a suspicion before the leader decides. Put teams in separate servers or separate copies of the room.

## Performance

- One or two detailed rooms are cheap. Spend the budget on faces and lighting.
- Reuse visitor rigs and swap parts and textures.
- Remove old visitors fully so effects and sounds do not pile up.
- Test subtle clues at the lowest graphics level, where shadows and some effects disappear. Never make shadows the only clue.

## Touch and gamepad

Tools sit in a row of large buttons. Drag to look around the visitor, pinch to zoom. Put the two judgment buttons far apart and ask for a short hold, so no one refuses by accident. On gamepad, cycle tools with bumpers and hold a face button to judge.

## Accessibility

Captions for every meaningful sound, a reduced flashing and jump scare setting, a brightness slider and a slow mode with no timer.

## First three updates

1. Week 1: remove or enlarge clues that most testers missed for the wrong reasons.
2. Week 3: fifteen new clues and one new tool.
3. Week 6: a second workplace with its own rules.

## Checklist for a designer

- [ ] Normal is taught before it is tested.
- [ ] Every wrong call can be explained on screen.
- [ ] No clue depends only on color or only on sound.
- [ ] The answer never reaches the client early.
- [ ] A second night contains things the first did not.
