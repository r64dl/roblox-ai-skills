# Escape rooms: deeper design

## Rooms as a puzzle graph

Write each room as steps with requirements. The server unlocks a step only when everything before it is done, which also prevents skipping.

```luau
export type Step = {
	id: string,
	needs: { string },
	hint: { string },
}

local ATTIC: { Step } = {
	{ id = "findFuse", needs = {}, hint = { "Something is out of place.", "Look inside the trunk." } },
	{ id = "lights", needs = { "findFuse" }, hint = { "The fuse box has a gap.", "Put the fuse in the box." } },
	{ id = "portraits", needs = { "lights" }, hint = { "Look at who is facing whom.", "Read the portraits by their gaze." } },
}

local function available(done: { [string]: boolean }, step: Step): boolean
	if done[step.id] then
		return false
	end
	for _, need in step.needs do
		if not done[need] then
			return false
		end
	end
	return true
end

return { steps = ATTIC, available = available }
```

Draw the graph before building. A straight line is easy to follow. Two or three branches that meet at the end let a party split up.

## Puzzle types

| Type | Example | Good for parties | Risk |
| --- | --- | --- | --- |
| Code lock | Digits found around the room | Searching in parallel | Guessing |
| Order | Ring bells as the tune plays | One watches, one acts | Sound only clues |
| Split view | One sees the map, one stands in the maze | Talking | Silent partners |
| Weight and place | Put items on matching plates | Carrying | Items lost |
| Light and mirror | Steer a beam to a sensor | Fine adjustment | Fiddly controls |
| Cipher | Symbols matched with a key | Thinking | Looks like homework |

Randomize the answer, not the logic. Portrait order, digits and symbol pairs can change per room copy while the method stays.

## Split information

A second mechanic worth building for pairs: send different clues to different players. The server picks a symbol key, shows the symbols on a wall only one side can reach, and sends the meaning to the other player's screen with `FireClient`. Neither can solve it alone. Offer a ping and a symbol wheel so players without voice or typing can still tell each other what they see.

## Hints

Use three rungs: what to look at, how it connects, then the answer. Start the timer for offering a hint when no step has been completed for a while. Count hints used and show it on the results screen, without shame. Test each hint on a stuck tester, because builders write hints that assume the solution.

## Content plan

A room takes much longer to build than to play, so plan releases around that. Reuse systems: one keypad, one socket, one dial, one pressure plate, one split view. A new room is then art, clues and a graph. Give each a theme of your own with one signature moment, such as the floor flooding or the clock running backward.

Keep a fail state gentle. In most rooms, time up should offer a continue with no timer.

## Progression

- A hub with a door per room, showing best time and stars.
- Stars for escaping, escaping with no hints and escaping under a target time.
- A wall of trophies from finished rooms.
- A daily variant with shuffled answers and its own board.

Save the highest room and best times. For long series, save the stage after every room.

## Social play and server size

Parties of two to four work best, since everyone can touch something. A lobby with visible party pads and an open or friends switch fills quickly. If parties run on reserved servers, carry the party list through the teleport and handle someone failing to arrive (`roblox-teleport-matchmaking`).

Horror themes change your content maturity answers. Check `roblox-content-policy` and keep warnings honest.

## Performance

- Destroy empty rooms, or pool them if cloning causes hitches.
- Limit dynamic lights and shadows in each copy, since many copies exist at once.
- Place copies far apart and turn on streaming so players load only their own.
- Use one script for all rooms, not a script inside each object.

## Controls and accessibility

- Interact with one button. A `ProximityPrompt` covers keyboard, touch and gamepad.
- A keypad screen needs big keys and gamepad selection.
- Let players zoom on a clue and reread it from the notebook.
- Back up sound puzzles with a visual pulse and color puzzles with symbols.
- Offer brighter lighting and no jumpscares as a setting where the story allows.

## First three updates

1. Week 1: find where parties quit and fix that clue.
2. Week 3: hint polish, a results card worth sharing and a daily variant.
3. Week 6: a new room with one new puzzle type.

## Checklist

- [ ] Something opens in the first minute.
- [ ] Every lock has a clue that can be explained in one sentence.
- [ ] Answers are chosen by the server per room.
- [ ] Solo players can finish rooms marked for one.
- [ ] No room can reach a state with no way forward.
