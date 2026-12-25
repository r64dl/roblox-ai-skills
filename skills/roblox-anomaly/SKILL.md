---
name: roblox-anomaly
description: Build a spot the anomaly horror game with loops, night shifts, suspicious visitors, clues and fair judgment. Use for anomaly hunts, inspector jobs, is it human games and looping corridor horror.
license: MIT
metadata:
  category: games-survival
---

# Spot the anomaly

The player learns what normal looks like, then has to notice when it is not. The fear comes from their own doubt, so every answer must be provably there on screen.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Content data and controls are in `references/design.md`.

## Core loop

1. Learn the normal room, person or routine.
2. Observe the next one.
3. Decide: normal or anomaly.
4. Act: keep going or turn back, let in or refuse, serve or report.
5. Learn whether it was right, at once or at the end of the night.
6. Survive the night and unlock stranger cases.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Looping corridor | A pure memory test | One dense space, subtle changes |
| Inspector at a door | Judging visitors with tools | Clue variety, the refusal moment |
| Night job | Chores while something is off | The job itself, pacing |
| Camera watch | Comparing feeds | Camera views, report menu |
| Vehicle shift | Suspicious passengers | Seats, conversation, the stop |

Make your own place and creatures. A job your players know from daily life is a good start. Do not copy another game's monsters or maps.

## Build order

1. One room and ten changes. Can a tester find them without being told?
2. The judgment and the loop reset.
3. The server picking cases so clients cannot read the answer.
4. A reason to stay in the room: chores, customers, a meter.
5. A consequence for mistakes that is short and memorable.
6. A case journal saved per player (`roblox-player-data`).
7. Co-op, then a second location.

## The key system

The server builds each case from separate visible clues and keeps the answer to itself. The client receives only what the player can see or ask to see. An anomaly always has at least one clue, a normal visitor has none, and streaks of the same answer are broken up.

```luau
-- ServerScriptService/Checkpoint.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Clue = { id: string, tool: string }
type Case = { anomaly: boolean, clues: { Clue }, seen: { [string]: boolean }, openedAt: number }
type Shift = { case: Case?, correct: number, strikes: number, served: number, lastAnswer: boolean?, streak: number }

local CLUES: { Clue } = {
	{ id = "NoShadow", tool = "Look" },
	{ id = "TooManyTeeth", tool = "Look" },
	{ id = "ColdHands", tool = "Thermometer" },
	{ id = "WrongBirthday", tool = "Papers" },
}
local CASES, MAX_STRIKES, MIN_LOOK = 10, 3, 2

local action = Instance.new("RemoteFunction")
action.Name = "Checkpoint"
action.Parent = ReplicatedStorage

local shifts: { [Player]: Shift } = {}
local rng = Random.new()

local function newCase(shift: Shift): Case
	local anomaly = rng:NextNumber() < 0.45
	if shift.lastAnswer == anomaly and shift.streak >= 2 then
		anomaly = not anomaly
	end
	shift.streak = if shift.lastAnswer == anomaly then shift.streak + 1 else 1
	shift.lastAnswer = anomaly
	local clues: { Clue } = {}
	if anomaly then
		local pool = table.clone(CLUES)
		local count = if shift.served < 3 then 2 else 1 -- early cases are easier
		for _ = 1, count do
			table.insert(clues, table.remove(pool, rng:NextInteger(1, #pool)) :: Clue)
		end
	end
	return { anomaly = anomaly, clues = clues, seen = {}, openedAt = os.clock() }
end

local function inspect(case: Case, tool: string): { string }
	local found: { string } = {}
	for _, clue in case.clues do
		if clue.tool == tool then
			case.seen[clue.id] = true
			table.insert(found, clue.id) -- the client shows this on the visitor
		end
	end
	return found
end

action.OnServerInvoke = function(player: Player, verb: unknown, value: unknown): { [string]: any }?
	local shift = shifts[player]
	if verb == "Start" then
		shift = { correct = 0, strikes = 0, served = 0, streak = 0 }
		shift.case = newCase(shift)
		shifts[player] = shift
		return { served = 0 }
	end
	local case = if shift then shift.case else nil
	if not shift or not case then
		return nil
	end
	if verb == "Inspect" and (value == "Look" or value == "Thermometer" or value == "Papers") then
		return { found = inspect(case, value :: string) }
	end
	if verb ~= "Judge" or typeof(value) ~= "boolean" or os.clock() - case.openedAt < MIN_LOOK then
		return nil
	end
	local right = value == case.anomaly
	local reveal: { string } = {}
	for _, clue in case.clues do
		table.insert(reveal, clue.id)
	end
	shift.served += 1
	if right then
		shift.correct += 1
	else
		shift.strikes += 1
	end
	local over = shift.strikes >= MAX_STRIKES or shift.served >= CASES
	shift.case = if over then nil else newCase(shift)
	return {
		right = right,
		clues = reveal,
		served = shift.served,
		strikes = shift.strikes,
		over = over,
		won = over and shift.strikes < MAX_STRIKES,
	}
end

Players.PlayerRemoving:Connect(function(player)
	shifts[player] = nil
end)
```

`Look` results must reach the client, because the player has to see the clue. A cheater can request every tool at once, so give tools a time cost or limited uses if scores matter. For co-op, keep one shift per team and decide who may press the final button.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Share of anomalies | 40 to 50% |
| Cases per night | 8 to 12, about 30 to 60 s each |
| Mistakes allowed | 3 |
| Clues on an early anomaly | 2 obvious ones |
| Clues on a late anomaly | 1 subtle one |
| Cases before a repeat | At least 30 unique clues |

## Map and interface

- Keep one small, detailed space and light the important spots.
- Give a normal reference the player can reread: a poster, a photo, a rule sheet.
- Show night progress and strikes, nothing else.
- After a wrong call, point at the clue that was missed. Players accept a loss they can see.
- Offer zoom. Phone screens hide small changes.

## Money

Passes seen in `references/games.md` include double currency, faster movement, extra lives or health, fast rolls, VIP, outfits, vehicles and tool skins. Cosmetics and private servers are safe. A pass that reveals the answer empties the game, and random bundles follow `roblox-paid-random-items`.

## Common mistakes

- A change so small it cannot be seen on a phone.
- An answer flag stored as an attribute on the visitor model.
- The same order every night, so players memorize the list.
- Jump scares on every case, which stop working by the fourth.
- Chores that hide the judging, or take longer than it.

## Test before launch

- Read what the client receives before inspecting. No answer should be in it.
- Judge twice in one frame, and leave mid-case.
- Have testers find each clue on a phone at low graphics quality.
- Count how many nights pass before a tester says they have seen it all.
- Check flashing and sound levels against `roblox-content-policy`, and fill in the maturity questionnaire truthfully.

## Related skills

`roblox-horror`, `roblox-dialogue`, `roblox-lighting`, `roblox-audio`, `roblox-content-policy`, `roblox-social-deduction`

## Official docs

- [Content maturity and compliance](https://create.roblox.com/docs/production/promotion/content-ratings)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
