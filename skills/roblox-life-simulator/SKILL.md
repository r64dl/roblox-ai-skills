---
name: roblox-life-simulator
description: Build a life or career simulator with jobs, multi-step shifts, promotions, paychecks, homes, gentle needs and player choices. Use for work-your-way-up, town job or grow-up life games.
license: MIT
metadata:
  category: games-roleplay
---

# Life and career simulators

A life simulator turns ordinary things into a ladder a player can climb in an evening: first job, first paycheck, first room of their own. The draw is visible change in what you own and who you are.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Careers, homes and life choices are in `references/design.md`.

## Core loop

1. Choose a job.
2. Run a shift of short tasks at real places.
3. Get paid when the shift ends.
4. Spend on a home, outfit, vehicle or course.
5. Earn a promotion that changes the work.
6. Show the result to others.

Pay should arrive within 3 minutes of joining.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Town jobs and homes | Earning and decorating | Building, job variety |
| Career ladder | Intern to boss | Promotions that feel different |
| Year by year life | Choices and surprises | Writing, consequences |
| Single trade | Driver, rescuer, performer | Depth of the job |
| Neighborhood stories | Watching people | Character reactions |

## Build order

1. One job with three tasks and a paycheck. Is the walk between tasks pleasant?
2. A thing worth buying.
3. Promotion with a new task.
4. Saves (`roblox-player-data`).
5. Homes (`roblox-placement-system`, `roblox-creative-building`).
6. More careers.

## The key system

The server hands out a shift as an ordered list of stations, checks that each step is done in place and after enough time, then pays and records experience. Stations are parts in `workspace.JobStations`, each with a unique name.

```luau
-- ServerScriptService/Careers.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Job = { tasks: { string }, steps: number, pay: number }
type Shift = { job: string, queue: { string }, since: number }

local JOBS: { [string]: Job } = {
	Florist = { tasks = { "Cooler", "Table", "Register" }, steps = 5, pay = 80 },
	Courier = { tasks = { "Depot", "BlueHouse", "RedHouse", "Cafe" }, steps = 6, pay = 110 },
}
local RANK_XP = { 0, 5, 15, 35 }
local REACH, MIN_STEP = 10, 2.5

local remote = Instance.new("RemoteEvent")
remote.Name = "Career"
remote.Parent = ReplicatedStorage

local stations = workspace:WaitForChild("JobStations")
local shifts: { [Player]: Shift } = {}
local rng = Random.new()

local function rankFor(xp: number): number
	local rank = 1
	for index, needed in RANK_XP do
		if xp >= needed then
			rank = index
		end
	end
	return rank
end

local function build(job: Job): { string }
	local queue: { string } = {}
	local last = 0
	for _ = 1, job.steps do
		local index = rng:NextInteger(1, #job.tasks - (if last > 0 then 1 else 0))
		if last > 0 and index >= last then
			index += 1 -- never the same station twice in a row
		end
		last = index
		table.insert(queue, job.tasks[index])
	end
	return queue
end

local function atStation(player: Player, name: string): boolean
	local station = stations:FindFirstChild(name)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not station or not station:IsA("BasePart") or not root or not root:IsA("BasePart") then
		return false
	end
	return (station.Position - root.Position).Magnitude <= REACH
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, name: unknown)
	local shift = shifts[player]
	if action == "Start" and typeof(name) == "string" and JOBS[name] then
		if not shift then
			local queue = build(JOBS[name])
			shifts[player] = { job = name, queue = queue, since = os.clock() }
			remote:FireClient(player, "Next", queue[1])
		end
	elseif action == "Do" and shift then
		if os.clock() - shift.since < MIN_STEP or not atStation(player, shift.queue[1]) then
			return
		end
		table.remove(shift.queue, 1)
		shift.since = os.clock()
		if #shift.queue > 0 then
			remote:FireClient(player, "Next", shift.queue[1])
			return
		end
		shifts[player] = nil
		local key = "XP_" .. shift.job
		local xp = tonumber(player:GetAttribute(key)) or 0
		local rank = rankFor(xp)
		local pay = math.floor(JOBS[shift.job].pay * (1 + 0.25 * (rank - 1)))
		player:SetAttribute(key, xp + 1)
		player:SetAttribute("Money", (tonumber(player:GetAttribute("Money")) or 0) + pay)
		remote:FireClient(player, "Paid", pay, rankFor(xp + 1))
	elseif action == "Quit" then
		shifts[player] = nil
	end
end)

Players.PlayerRemoving:Connect(function(player)
	shifts[player] = nil
end)
```

Start with tasks that are more than a button: carry a box, drive to a door, match three flowers. Keep this server check as the gate behind each minigame.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Shift length | 60 to 120 seconds |
| Promotions | At 5, 15 and 35 shifts |
| Pay per rank | 25 percent more |
| First purchase | After 2 shifts |
| First home | After 30 minutes |

## Map and interface

- Keep first job, shop and starter homes within sight of spawn.
- Show one arrow to the next station and the money total.
- Display rank on a name badge players can hide.

## Money

Listed games sell large plots and extra floors, advanced placing tools, vehicles, furniture packs, themed passes, faster work, helpers and VIP. Convenience and style work well. Avoid selling the money that makes the whole ladder pointless.

## Common mistakes

- Every job is standing and clicking.
- Promotions that only raise pay.
- Needs that drain so fast that play becomes eating.
- Dating, marriage or gambling shown as life events.

## Test before launch

- Send `Do` from far away, twice at once and with no shift.
- Start two jobs.
- Leave mid shift.
- Compare money per minute across all jobs.

## Related skills

`roblox-economy-balance`, `roblox-player-data`, `roblox-placement-system`, `roblox-town-roleplay`, `roblox-quests`, `roblox-content-policy`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
