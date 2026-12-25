---
name: roblox-driving-test-comedy
description: Build pass-the-test comedy games with a server examiner that tracks speed, stop lines and cones, a reacting instructor, penalty points and retries. Use for driving, boat or bike license games and exam day comedies.
license: MIT
metadata:
  category: games-puzzle-story
---

# Pass the test comedy

Someone is judging you, and they are not calm about it. The player has a simple task with written rules, a loud or strange examiner and a report at the end. Failing has to be at least as entertaining as passing.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Examiner writing, course design and controls are in `references/design.md`.

## Core loop

1. Get the brief: one route, a few rules.
2. Drive, steer, land or answer.
3. The examiner reacts to what you do, at once.
4. Penalties add up where you can see them.
5. A verdict with a list of reasons.
6. Retry in seconds, or unlock the next license and a reward.

A first test should last 60 to 120 seconds.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Car test with instructor | Shouting and near misses | Handling and reactions |
| Silly student driver | Coaching a chaotic character | Readable mistakes to prevent |
| Other license (boat, plane, bike) | Novelty | One clear new skill |
| Exam room sneak | Risk and timing | Fair watcher behavior |
| Career after the test | Earning a car | Jobs that stay fun |

## Build order

1. A car that feels acceptable on a flat lot (`roblox-vehicles`).
2. Server rules for speed and cones, printed to the output.
3. Instructor lines tied to each rule.
4. Results card and instant retry.
5. A route with three set pieces.
6. License, garage and further tests (`roblox-player-data`).

## The key system

The server watches the car itself. It never asks the client whether a rule was broken. Put each car in a folder `TestCars` as a model with a `VehicleSeat`. Tag zones by putting parts in folders `SpeedZones` (with a `Limit` attribute), `StopLines`, `Cones` and give the course one `Finish` part.

```luau
-- ServerScriptService/Examiner.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Exam = { seat: VehicleSeat, points: number, ended: boolean, done: { [Instance]: boolean }, stoppedAt: { [Instance]: boolean }, lastSpeeding: number }

local FAIL_AT, DEFAULT_LIMIT, STILL = 10, 40, 1.5

local remote = Instance.new("RemoteEvent")
remote.Name = "Examiner"
remote.Parent = ReplicatedStorage

local exams: { [Player]: Exam } = {}

local function inside(zone: BasePart, position: Vector3): boolean
	local offset = zone.CFrame:PointToObjectSpace(position)
	local half = zone.Size / 2
	return math.abs(offset.X) <= half.X and math.abs(offset.Y) <= half.Y + 4 and math.abs(offset.Z) <= half.Z
end

local function partsIn(name: string): { BasePart }
	local list: { BasePart } = {}
	for _, child in workspace:WaitForChild(name):GetChildren() do
		if child:IsA("BasePart") then
			table.insert(list, child)
		end
	end
	return list
end

local speedZones, stopLines, cones = partsIn("SpeedZones"), partsIn("StopLines"), partsIn("Cones")
local finish = workspace:WaitForChild("Finish") :: BasePart

local function penalise(player: Player, exam: Exam, amount: number, reason: string)
	exam.points += amount
	remote:FireClient(player, "Penalty", reason, exam.points)
end

local function endExam(player: Player, passed: boolean)
	local exam = exams[player]
	if not exam or exam.ended then
		return
	end
	exam.ended = true
	exams[player] = nil
	remote:FireClient(player, "Verdict", passed, exam.points)
	if passed then
		player:SetAttribute("Licensed", true)
	end
end

local function check(player: Player, exam: Exam)
	local seat = exam.seat
	local position, speed = seat.Position, seat.AssemblyLinearVelocity.Magnitude
	local now = os.clock()
	local limit = DEFAULT_LIMIT
	for _, zone in speedZones do
		if inside(zone, position) then
			limit = math.min(limit, tonumber(zone:GetAttribute("Limit")) or limit)
		end
	end
	if speed > limit * 1.1 and now - exam.lastSpeeding > 3 then
		exam.lastSpeeding = now
		penalise(player, exam, 2, "Too fast")
	end
	for _, line in stopLines do
		if inside(line, position) then
			if speed < STILL then
				exam.stoppedAt[line] = true
			end
			exam.done[line] = false
		elseif exam.done[line] == false then
			exam.done[line] = true -- judged once, on leaving the box
			if not exam.stoppedAt[line] then
				penalise(player, exam, 4, "Did not stop")
			end
		end
	end
	for _, cone in cones do
		if not exam.done[cone] and (cone.Position - position).Magnitude < 5 then
			exam.done[cone] = true
			penalise(player, exam, 3, "Hit a cone")
		end
	end
	if exam.points >= FAIL_AT then
		endExam(player, false)
	elseif inside(finish, position) and speed < STILL then
		endExam(player, true)
	end
end

local function watch(seat: VehicleSeat)
	seat:GetPropertyChangedSignal("Occupant"):Connect(function()
		local humanoid = seat.Occupant
		local character = humanoid and humanoid.Parent
		local player = if character and character:IsA("Model") then Players:GetPlayerFromCharacter(character) else nil
		if player and not exams[player] then
			exams[player] = { seat = seat, points = 0, ended = false, done = {}, stoppedAt = {}, lastSpeeding = 0 }
			remote:FireClient(player, "Begin", FAIL_AT)
		elseif not humanoid then
			for owner, exam in exams do
				if exam.seat == seat then
					endExam(owner, false)
				end
			end
		end
	end)
end

for _, car in workspace:WaitForChild("TestCars"):GetChildren() do
	local seat = car:FindFirstChildWhichIsA("VehicleSeat", true)
	if seat then
		watch(seat)
	end
end

task.spawn(function()
	while true do
		task.wait(0.1)
		for player, exam in exams do
			check(player, exam)
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	exams[player] = nil
end)
```

The driver's client usually owns the car's physics, so a cheater can move it. Also require the car to pass checkpoints in order before the finish counts, and reject impossible jumps. Return each car to its start after a verdict.

## Starting numbers

These are starting points to test, not measured results. Speeds are in studs per second.

| Thing | Start with |
| --- | --- |
| Speed limit on the first test | 40 |
| Fail threshold | 10 points |
| Cone, speeding, missed stop | 3, 2, 4 points |
| First test length | 90 s |
| Retry time | Under 5 s |
| First fail that is possible | After 15 s |

## Map and interface

- Make rules visible as signs, painted lines and cones.
- Keep the instructor's face on screen in a small frame.
- Show points, limit and the next instruction. Nothing else.
- End on a report card worth sharing.

## Money

Passes seen on these games are double cash, VIP, seats and phones in exam themes, and extra protection from getting caught. `references/games.md` lists real prices. Sell cars, horns, instructor outfits and report card styles. Do not sell a guaranteed pass.

## Common mistakes

- Controls so bad that failing feels unfair.
- The same three lines on every mistake.
- Penalties with no visible cause.
- A long walk and a queue before each retry.
- Crash jokes with injuries, which do not suit all ages.

## Test before launch

- Jump out, reset and leave mid test.
- Cross a stop line backward and sit on it.
- Drive with touch, keyboard and gamepad.
- Count how long a fail takes to retry.

## Related skills

`roblox-vehicles`, `roblox-network-ownership`, `roblox-dialogue`, `roblox-shareable-moments`, `roblox-player-data`, `roblox-anti-cheat`

## Official docs

- [VehicleSeat](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
