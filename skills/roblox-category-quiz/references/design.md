# Name it, category and quiz games: deeper design

## Question bank

```luau
export type Question = {
	id: string,
	topic: string,
	prompt: string,
	choices: { string },
	answer: number,
	level: number,
	source: string,
	checked: string,
}

local function shuffled(question: Question, rng: Random): ({ string }, number)
	local order = table.clone(question.choices)
	local right = question.choices[question.answer]
	rng:Shuffle(order)
	return order, table.find(order, right) or 1
end

return shuffled
```

Keep banks in ServerStorage so clients cannot read answers. Note where each fact came from and when you checked it. Avoid questions about politics, religion, tragedies and anything that changes monthly.

## Matching that forgives

Players judge a quiz by the answers it refuses. Beyond plurals and spacing, add common short names, both British and American spellings and frequent typos of long words. A small typo allowance, one wrong letter in words of seven or more, is helpful, but apply it only when exactly one accepted answer is that close, or a different animal may be credited.

Log every rejected answer with its category and a count, not with the player's name. Each week, sort by count: the top of that list is what your bank is missing. Nonsense will sit at the bottom and can be ignored.

## Writing good categories

A good category has dozens of answers that most people know and a few that only some do. Fruits work. Kitchen things work but argue at the edges, so decide where the line is and keep it. Categories about your own game or about real famous people age quickly and can lead to unkind answers, so prefer everyday things.

## Survey show variant

Teams guess the most popular answers to a prompt. Rankings must come from somewhere honest: write them as your own estimates and say so, or collect votes in game from fixed choices. Buzzing is decided by server arrival time. Give the other team one steal after three misses.

## Bluff and prove variant

Players bid how many items they can name until one says prove it. It is a small turn machine: bidding, proving, result. Enforce that each bid is higher than the last, give the prover a clock sized to the bid and end the turn on the server.

## Rarity that stays fair

Start with hand-set points. Once you have data, count how often each answer is given and lower the points of common ones. Recalculate weekly, not during a match, so players can learn. Never let rarity reward misspellings.

## Maps and flags

Countries and flags are a popular topic. Draw or license your own map and flag art, keep names neutral, accept common alternative names, and check the list carefully, because borders and names are sensitive.

## Reveal pacing

The reveal is the reward. Show answers one at a time from common to rare, with a rising note, and pause on answers only one player gave. Keep it under fifteen seconds for a table and let players skip after the first few rounds.

## Content plan

| Week | Add |
| --- | --- |
| Launch | 30 categories across animals, food, home, sport, nature |
| Every week | 3 categories and fixes from the rejected log |
| Month 1 | Picture rounds with your own art |
| Season | Holiday themes |

Sort topics by level and open with easy ones, so a first match is never all zeros.

## Progression

A passport or sticker book with a page per category, stars for reaching 10, 20 and 40 answers, daily topic with a shared board, and duel ratings. Reward taking part.

## Server size and social play

Two to eight per table, many tables per server, plus a stage show for everyone. Chat can give answers away, so private typing boxes matter. Spectators see lists only at the reveal.

## Performance

- Build the lookup once per round.
- Send reveal lists in one message each and cap their length.
- UI lists should recycle rows.

## Balancing a duel

Pair players by how many answers they usually give, and let both see the category at the same instant by sending a start time rather than relying on message arrival. If one player types with a keyboard and the other on a phone, score by the answer and never by its length or typing speed.

## Touch, gamepad and access

Typing is slow on phones and slower on a gamepad. Offer choice mode, or split matches by input. Keep the box open after submitting. Read prompts with large text, allow a longer clock in casual rooms and pair sound cues with icons.

## First three updates

1. Add the most rejected correct answers.
2. Tables for friends and a daily topic.
3. A survey show stage.

## Checklist

- [ ] Every category was reviewed by a second person.
- [ ] Answers never reach the client early.
- [ ] Only listed or filtered text is shown to others.
- [ ] A player who cannot type fast has a mode to enjoy.
- [ ] Facts have sources.
