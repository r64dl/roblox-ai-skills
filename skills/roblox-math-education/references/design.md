# Math and education: deeper design

## Question model

Treat each skill as a small generator or a written list. Both produce the same shape, so the rest of the game does not care.

```luau
export type Question = {
	skill: string,
	prompt: string,
	choices: { string },
	correct: number,
	explain: string,
}

export type Skill = {
	id: string,
	level: number,
	make: (rng: Random) -> Question,
}

local function halves(rng: Random): Question
	local half = rng:NextInteger(2, 20)
	local choices = { tostring(half), tostring(half * 2), tostring(half + 1), tostring(half - 1) }
	rng:Shuffle(choices)
	return {
		skill = "halving",
		prompt = `Half of {half * 2} is?`,
		choices = choices,
		correct = table.find(choices, tostring(half)) :: number,
		explain = `{half} + {half} = {half * 2}`,
	}
end

local skill: Skill = { id = "halving", level = 3, make = halves }
return { skill }
```

Written banks suit science, geography or vocabulary. Keep each entry with a source you checked, and give every entry an id so reports can point at it. Good wrong answers come from real mistakes: adding when the question multiplies, being off by one, swapping digits.

## Practice scheduling

A second mechanic separates a study game from a quiz: bring back what was missed. Keep a short queue per learner.

```luau
type Card = { key: string, due: number, box: number }

local GAPS = { 2, 5, 12, 30 } -- questions until the card returns

local function review(queue: { Card }, key: string, right: boolean, asked: number)
	for index, card in queue do
		if card.key == key then
			if right then
				card.box += 1
				if card.box > #GAPS then
					table.remove(queue, index)
					return
				end
			else
				card.box = 1
			end
			card.due = asked + GAPS[card.box]
			return
		end
	end
	if not right then
		table.insert(queue, { key = key, due = asked + GAPS[1], box = 1 })
	end
end

return { review = review }
```

Before generating a new question, serve any card whose `due` has passed. The player meets a hard fact again while it is fresh, then later, then stops seeing it.

## Teaching in the feedback

- Show the working, not only the answer: a row of counted blocks for adding, a grid for multiplying.
- Let the player press a button to move on once they have read it. In group rounds, use a fixed pause.
- After a round, list up to three missed items with one tap to practice them.
- Avoid mocking a wrong answer. A funny wobble is fine, a laughing crowd is not.

## The teacher variant

When the player is the teacher, questions are still the core but the verbs change.

| Task | What the player does | What is checked |
| --- | --- | --- |
| Register | Tap who is present | Matches the seats |
| Call on a pupil | Pick the hand with the right answer | Server knows each pupil's answer |
| Mark a paper | Tick or cross five lines | Each line against the key |
| Catch a distraction | Walk over and tap | Distance and timing |

Pupils need names you invent, a face and one habit each. A class of 8 to 12 is enough. Unlock new rooms and subjects with stars for accuracy, so rushing does not pay.

## Content plan

Launch with three skills of ten levels each, or one bank of at least 300 checked entries. Repeats are noticed within minutes, so count how many questions a ten minute session uses, then multiply by ten. Generators solve this for arithmetic. Written banks need steady additions.

Order levels by what builds on what. Write one line per level that says what is new, such as "adding across ten". Let players skip ahead with a three question check.

## Progression

- Stars per skill, earned by accuracy, never only by time played.
- A map or bookshelf that fills as skills are completed.
- A daily set of ten mixed questions drawn from the player's own weak spots.
- Cosmetics tied to mastery, such as a cap for finishing a subject.

Save level, stars and the review queue. Do not save a history of every answer.

## Social play and server size

Races work at 6 to 10 players. Each player should get questions at their own level, with points weighted by level, so a seven year old and a teenager can share a race. Tower height should follow the weighted points. In co-op rounds, give each player one part of a larger problem so every answer is needed.

Do not post a player's level or mistakes to others. Show wins and streaks only.

Private servers where a host sets the topics are useful for families. If a host can type custom questions, filter every string with the text filtering service before anyone else sees it (`roblox-text-filtering`).

## Performance traps

- One `RemoteEvent` message per question is plenty. Do not stream the timer from the server; send the limit once and animate it on the client.
- Reuse answer buttons and tower blocks.
- Anchored blocks that rise should move on the client, with the server holding the height as a number.
- A bridge of sixty stages is cheap if the panes are simple parts and streaming is on.

## Controls and accessibility

- Touch: tap the big button. Keyboard: number keys 1 to 4. Gamepad: map the four face buttons to the four positions and show the glyph on each.
- Offer a calm mode with no timer and no elimination.
- Never rely on red and green alone. Add a tick, a cross and two different sounds.
- Use a plain font, large digits and a proper minus sign or clear wording.
- A read aloud option needs recorded audio or a checked speech feature. Confirm what is available before promising it.
- If you translate, check decimal marks and multiplication symbols for each language (`roblox-localization`).

## First three updates

1. Week 1: fix reported wrong or unclear questions, then tune level up and down rules from success rates.
2. Week 3: one new skill and the mistake review room.
3. Week 6: a co-op round or a class mode, with a new cosmetic set tied to mastery.

## Checklist

- [ ] The first question appears within 20 seconds of joining.
- [ ] A struggling player gets easier questions without asking.
- [ ] Every wrong answer shows why.
- [ ] No paid item changes who wins a ranked round.
- [ ] All written content has been checked by a second reader.
- [ ] The game is playable with sound off and without color vision.
