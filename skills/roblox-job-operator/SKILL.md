---
name: roblox-job-operator
description: Build job and operator simulators where players take requests, judge them, act in steps and get scored, from dispatcher and lifeguard to barber, mechanic or courier. Includes a server ticket queue and ranks.
license: MIT
metadata:
  category: games-puzzle-story
---

# Job and operator simulators

The player does one job and does it better each shift. A request arrives, needs a judgement, then a few hands-on steps, then a reaction from a customer or caller. The charm is in the people and in the small mistakes.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Request design, progression and controls are in `references/design.md`.

## Core loop

1. A request arrives with a face and a line.
2. Read it and notice what matters.
3. Choose the tool, unit or recipe.
4. Carry out two to five steps.
5. Get a rating with a reason.
6. Spend pay on better gear and harder requests.

One request should take 15 to 60 seconds.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Desk operator | Deciding under pressure | Writing, queue rhythm |
| Rescue patrol | Spotting and reaching | Visible warning signs |
| Service counter | Satisfying a picky customer | Tool feel and reactions |
| Workshop | Diagnosing and fixing | Readable faults |
| Delivery round | Routes and driving | Handling and map |

## Build order

1. One request type, one tool, a rating.
2. A queue with patience.
3. Three request types that need different choices.
4. Ranks that unlock new cases (`roblox-player-data`).
5. A workplace that visibly improves.
6. Co-op roles for a shared shift.

## The key system

The server creates tickets, knows the right answer and scores the result. This sample is a dispatch desk: each call needs a certain kind of unit, urgent calls run out sooner and units stay busy for a while.

```luau
-- ServerScriptService/Dispatch.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Call = { text: string, need: string, patience: number }
type Ticket = { call: Call, opened: number }
type Shift = { tickets: { [number]: Ticket }, busy: { [string]: number }, nextId: number, score: number }

local CALLS: { Call } = {
	{ text = "Smoke is coming from the bakery oven", need = "Fire", patience = 35 },
	{ text = "Grandpa slipped and cannot stand up", need = "Medic", patience = 40 },
	{ text = "A goose is blocking the school door", need = "Animal", patience = 60 },
}
local RETURN_TIME: { [string]: number } = { Fire = 25, Medic = 20, Animal = 15 }
local MAX_OPEN = 4

local rng = Random.new()
local remote = Instance.new("RemoteEvent")
remote.Name = "Dispatch"
remote.Parent = ReplicatedStorage
local shifts: { [Player]: Shift } = {}

local function openCount(shift: Shift): number
	local total = 0
	for _ in shift.tickets do
		total += 1
	end
	return total
end

local function ring(player: Player, shift: Shift)
	shift.nextId += 1
	local id = shift.nextId
	local call = CALLS[rng:NextInteger(1, #CALLS)]
	shift.tickets[id] = { call = call, opened = os.clock() }
	remote:FireClient(player, "Ring", id, call.text, call.patience)
	task.delay(call.patience, function()
		if shifts[player] == shift and shift.tickets[id] then
			shift.tickets[id] = nil
			shift.score = math.max(0, shift.score - 5)
			remote:FireClient(player, "Missed", id, shift.score)
		end
	end)
end

local function startShift(player: Player)
	if shifts[player] then
		return
	end
	local shift: Shift = { tickets = {}, busy = {}, nextId = 0, score = 0 }
	shifts[player] = shift
	task.spawn(function()
		ring(player, shift)
		while shifts[player] == shift do
			task.wait(math.max(6, 16 - shift.score / 20))
			if shifts[player] == shift and openCount(shift) < MAX_OPEN then
				ring(player, shift)
			end
		end
	end)
end

local function send(player: Player, shift: Shift, id: number, unit: string)
	local ticket = shift.tickets[id]
	local back = RETURN_TIME[unit]
	local now = os.clock()
	if not ticket or not back or (shift.busy[unit] or 0) > now then
		return
	end
	shift.busy[unit] = now + back
	local right = unit == ticket.call.need
	if right then
		local left = 1 - (now - ticket.opened) / ticket.call.patience
		shift.score += 10 + math.floor(math.clamp(left, 0, 1) * 10)
		shift.tickets[id] = nil
	else
		shift.score = math.max(0, shift.score - 3) -- the call stays open for a second try
	end
	remote:FireClient(player, "Result", id, right, shift.score, unit, back)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, id: unknown, unit: unknown)
	if action == "Start" then
		startShift(player)
	elseif action == "Stop" then
		shifts[player] = nil
	elseif action == "Send" and typeof(id) == "number" and typeof(unit) == "string" then
		local shift = shifts[player]
		if shift then
			send(player, shift, id, unit)
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	shifts[player] = nil
end)
```

The call text reaches the client, but the needed unit does not. With three call texts a player learns them fast, so write many and vary the clue: tone, background sound, a second sentence. Limit repeated `Start` and `Stop` if the first call gives a reward.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Open requests at once | 1 at first, up to 4 |
| Time between requests | 16 s, falling to 6 s |
| Shift length | 4 to 6 min |
| Request types at launch | 25 or more lines of text |
| First upgrade | End of the first shift |
| Wrong choice cost | Small, with a retry |

## Map and interface

- The workplace is the menu. Put tools where the hand expects them.
- Show the current request large, with the customer visible.
- A shift summary with stars, best moment and worst mistake.
- Keep a manual in the game for players who want to study.

## Money

Passes seen on these games are auto answering, double pay, staff, faster restocking, extra vehicles, uniforms, lights and private server controls. `references/games.md` lists real prices. Sell the look of your station and time savers that still leave the fun job to the player.

## Common mistakes

- A job that is one button pressed repeatedly.
- Ratings with no reason.
- Randomly unfair requests with no clue.
- Real emergencies or tragedies used as jokes. Keep calls invented and gentle.
- Upgrades that play the game for the player.

## Test before launch

- Answer a closed ticket, use a busy unit and send unknown names.
- Leave mid shift. No more calls should be made.
- Play twenty minutes. Which lines repeat too much?
- Watch a new player: is the first request solvable without instructions?

## Related skills

`roblox-dialogue`, `roblox-player-data`, `roblox-economy-balance`, `roblox-quests`, `roblox-npc-pathfinding`, `roblox-emergency-services`, `roblox-shop-tycoon`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)
