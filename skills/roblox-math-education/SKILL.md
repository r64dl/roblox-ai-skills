---
name: roblox-math-education
description: Build a learning or school game with server-made questions, fair answer checks, adaptive difficulty and feedback that teaches. Use for math races, quiz survival, classroom sims and study games.
license: MIT
metadata:
  category: games-party
---

# Math and education games

A learning game works when the player wants the next question. The sum is the control scheme: answering builds a tower, opens a bridge or keeps a pupil happy. If the game would be just as good with the questions removed, the learning is decoration.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Question design, progression and controls are in `references/design.md`.

## Core loop

1. A question appears with a clear time limit.
2. The player answers, usually by choosing one of four options.
3. The world reacts at once: a block rises, a pane holds, a hand goes down.
4. A wrong answer shows the right one for two or three seconds.
5. Difficulty moves toward the level where the player succeeds most of the time, with some effort.
6. A summary shows what improved, and a reason to play another round.

A question should take 3 to 15 seconds. A round of 8 to 15 questions fits a short visit.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Quiz race or survival | Being faster than friends | Fairness across ages, instant feedback |
| Question bridge or obby | Risking a step on an answer | Checkpoints that do not punish a slow reader |
| Play the teacher | Feeling in charge of a funny class | Pupils with personality, varied tasks |
| Puzzle rooms | Solving something clever | Hints, many puzzle shapes |
| Practice tool | Seeing real progress | Topic choice, review of mistakes |

A practice tool and a party game pull in different directions. A party game may eliminate people. A practice tool never should.

## Build order

1. One question type, four buttons, server checked. Is it fun for two minutes with gray boxes?
2. The world reaction: tower, bridge or classroom.
3. Levels of difficulty and a way to move between them.
4. A mistake review screen.
5. A second and third topic built as separate generators.
6. Saved progress per topic (`roblox-player-data`), then group rounds (`roblox-round-system`).

## The key system

The server makes the question, keeps the answer and decides what is correct. The client receives only the text and the choices. This stops answer reading and lets one place control difficulty.

```luau
-- ServerScriptService/Quiz.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Question = { text: string, choices: { number }, correct: number }
type Learner = { level: number, streak: number, misses: number, id: number, open: Question?, sentAt: number }

local TIME_LIMIT, MIN_ANSWER, PAUSE, GRACE = 15, 0.4, 2.5, 0.5
local rng = Random.new()

local remote = Instance.new("RemoteEvent")
remote.Name = "Quiz"
remote.Parent = ReplicatedStorage

local learners: { [Player]: Learner } = {}

local function build(level: number): Question
	local a, b, answer, symbol
	if level <= 2 then
		a, b = rng:NextInteger(1, 5 * level), rng:NextInteger(1, 5 * level)
		answer, symbol = a + b, "+"
	elseif level <= 4 then
		a = rng:NextInteger(10, 30 * (level - 2))
		b = rng:NextInteger(1, a)
		answer, symbol = a - b, "-"
	else
		a, b = rng:NextInteger(2, level), rng:NextInteger(2, 10)
		answer, symbol = a * b, "x"
	end
	-- wrong choices sit near the answer, so guessing by size does not work
	local choices: { number } = { answer }
	while #choices < 4 do
		local other = answer + rng:NextInteger(-6, 6)
		if other >= 0 and not table.find(choices, other) then
			table.insert(choices, other)
		end
	end
	rng:Shuffle(choices)
	local correct = table.find(choices, answer) :: number
	return { text = `{a} {symbol} {b} = ?`, choices = choices, correct = correct }
end

local function ask(player: Player)
	local learner = learners[player]
	if not learner then
		return
	end
	learner.id += 1
	local id = learner.id
	local question = build(learner.level)
	learner.open, learner.sentAt = question, os.clock()
	remote:FireClient(player, "Ask", id, question.text, question.choices, TIME_LIMIT)
	task.delay(TIME_LIMIT + GRACE, function()
		if learners[player] == learner and learner.id == id and learner.open then
			learner.open = nil
			remote:FireClient(player, "Timeout", question.correct)
			task.delay(PAUSE, ask, player)
		end
	end)
end

local function grade(learner: Learner, right: boolean)
	if right then
		learner.streak += 1
		learner.misses = 0
		if learner.streak >= 3 then
			learner.level, learner.streak = math.min(learner.level + 1, 10), 0
		end
	else
		learner.misses += 1
		learner.streak = 0
		if learner.misses >= 2 then
			learner.level, learner.misses = math.max(learner.level - 1, 1), 0
		end
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, id: unknown, pick: unknown)
	if action == "Start" then
		if not learners[player] then
			learners[player] = { level = 1, streak = 0, misses = 0, id = 0, open = nil, sentAt = 0 }
			ask(player)
		end
		return
	end
	local learner = learners[player]
	if action ~= "Answer" or not learner or id ~= learner.id or typeof(pick) ~= "number" then
		return
	end
	local question = learner.open
	local took = os.clock() - learner.sentAt
	if not question or took < MIN_ANSWER or took > TIME_LIMIT + GRACE or not question.choices[pick] then
		return
	end
	learner.open = nil -- close before rewarding, so a second click does nothing
	local right = pick == question.correct
	grade(learner, right)
	if right then
		player:SetAttribute("Points", (tonumber(player:GetAttribute("Points")) or 0) + learner.level)
	end
	remote:FireClient(player, "Result", right, question.correct, learner.level)
	task.delay(PAUSE, ask, player)
end)

Players.PlayerRemoving:Connect(function(player)
	learners[player] = nil
end)
```

A script can still solve arithmetic it can read. The minimum answer time slows it, and you should not give tradable prizes for raw speed.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Time per question | 15 s for new players, 8 to 10 s at high levels |
| Level up | 3 correct in a row |
| Level down | 2 misses in a row |
| Target success rate | About 70 to 85 percent |
| Correct answer on screen after a miss | 2.5 s |
| Questions per round | 10 |
| Choices | 4, or 2 for a bridge |

## Map and interface

- Put the question in one large panel at a fixed place. The world is for reactions.
- Use big buttons in two rows of two, at least a thumb wide.
- Show the timer as a shrinking bar with a sound near the end, not only a color change.
- Let players pick a topic and starting level by walking through a labelled door.
- A scoreboard per difficulty band lets a young player top something.

## Money

Passes seen on games of this type are cosmetics, pets, doubled currency, longer answer time, a calculator, skips, movement items and admin commands. `references/games.md` lists real prices. Cosmetics and pets are safe. Selling a calculator or extra time in a ranked race decides the winner with money and teaches nothing, so keep paid help out of competitive rounds.

## Common mistakes

- Sending the correct answer to the client before the player picks.
- One difficulty for everyone, which bores some and drives others out.
- Wrong choices that are obviously wrong.
- Elimination on the first mistake with a long wait to rejoin.
- A question bank with errors. One wrong key destroys trust.
- Claiming the game raises grades or measures intelligence. An arcade score is not a test.

## Test before launch

- Generate 10,000 questions per level and assert exactly one correct choice and no duplicates.
- Answer twice, answer an old id, send a string or index 99. Nothing should change.
- Leave while a question is open. No timer should keep asking.
- Watch a young player: can they read every question in time?
- Ask a teacher to check the wording and the answers.

## Related skills

`roblox-round-system`, `roblox-obby`, `roblox-player-data`, `roblox-leaderboards`, `roblox-localization`, `roblox-secure-remotes`, `roblox-text-filtering`, `roblox-category-quiz`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
