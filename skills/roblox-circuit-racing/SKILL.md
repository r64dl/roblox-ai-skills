---
name: roblox-circuit-racing
description: Build a circuit or formula racing game with qualifying, sector times, track limits, penalties, pit stops and tire wear. Use for grand prix, touring car, motorcycle road racing or drag events.
license: MIT
metadata:
  category: games-sports
---

# Circuit and formula racing

Circuit racing is about doing the same corners a little better each time, next to other people trying the same. The clock must be trusted and the rules must feel fair.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Track data, race weekends, strategy and controls are in `references/design.md`.

For gates, lap counting, positions and ghosts, start with `roblox-racing`. This skill adds what makes it motorsport.

## Core loop

1. Qualify alone against the clock.
2. Start from a grid on a light sequence.
3. Race: overtake, defend, manage tires, avoid penalties.
4. See the podium, sector times and what you lost.
5. Upgrade or practice, then queue again.

A sprint of 3 to 5 laps at 40 to 70 seconds each fits a public server.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Formula weekend | Qualifying, strategy, teams | Handling at speed, rules |
| Sprint lobby | Quick rematches | Matchmaking and restarts |
| Time trial | Personal bests and boards | Timing and ghosts |
| Rally stages | Loose surfaces, pace notes | Surfaces and stage variety |
| Drag events | Tuning and reaction | Start timing, shift windows |

## Build order

1. One car that is satisfying through one corner, then one track.
2. Server lap and sector timing with a delta to your best.
3. Track limits with a clear warning.
4. Grid, lights and jump start detection.
5. Qualifying, race, results, rematch (`roblox-round-system`).
6. Tires and a pit lane, only when basic races are already close.

## The key system

A race steward. It samples each car on the server, finds the nearest point on a centerline, times three sectors, voids a lap for leaving the track and punishes speeding in the pit lane.

```luau
-- ServerScriptService/Steward.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Entry = {
	car: BasePart,
	node: number,
	sector: number,
	sectorStart: number,
	times: { number },
	offTime: number,
	invalid: boolean,
	best: number?,
	penalty: number,
	pitFlag: boolean,
}

local folder = workspace:WaitForChild("Centerline")
local nodes: { Vector3 } = {}
for i = 1, #folder:GetChildren() do
	local part = folder:WaitForChild(tostring(i)) :: BasePart
	nodes[i] = part.Position
end
assert(#nodes >= 6, "Centerline needs numbered parts")

local HALF_WIDTH, OFF_GRACE, PIT_LIMIT = 30, 0.6, 60
local PIT = { from = 2, to = 5, side = 45 }

local remote = Instance.new("RemoteEvent")
remote.Name = "Timing"
remote.Parent = ReplicatedStorage
local entries: { [Player]: Entry } = {}

local function nearest(position: Vector3, from: number): (number, number)
	local best, bestDistance = from, math.huge
	for step = -2, 4 do
		local i = (from - 1 + step) % #nodes + 1
		local a, b = nodes[i], nodes[i % #nodes + 1]
		local line = b - a
		local t = math.clamp((position - a):Dot(line) / math.max(line:Dot(line), 0.001), 0, 1)
		local distance = (position - (a + line * t)).Magnitude
		if distance < bestDistance then
			best, bestDistance = i, distance
		end
	end
	return best, bestDistance
end

local function sectorOf(node: number): number
	return math.min(math.floor((node - 1) / #nodes * 3) + 1, 3)
end

local function join(player: Player, car: BasePart)
	entries[player] = {
		car = car, node = 1, sector = 1, sectorStart = os.clock(), times = {},
		offTime = 0, invalid = false, penalty = 0, pitFlag = false,
	}
end

local function sample(player: Player, entry: Entry, dt: number)
	if not entry.car:IsDescendantOf(workspace) then
		entries[player] = nil
		return
	end
	local node, distance = nearest(entry.car.Position, entry.node)
	entry.node = node
	local inPit = node >= PIT.from and node <= PIT.to and distance > HALF_WIDTH and distance <= PIT.side
	if inPit then
		if entry.car.AssemblyLinearVelocity.Magnitude > PIT_LIMIT and not entry.pitFlag then
			entry.pitFlag = true
			entry.penalty += 5
			remote:FireClient(player, "Penalty", "Pit speed", 5)
		end
	else
		entry.pitFlag = false
		entry.offTime = if distance > HALF_WIDTH then entry.offTime + dt else 0
		if entry.offTime > OFF_GRACE and not entry.invalid then
			entry.invalid = true
			remote:FireClient(player, "LapInvalid")
		end
	end

	local sector = sectorOf(node)
	if sector ~= entry.sector % 3 + 1 then
		return -- same sector, or a jump that skipped one
	end
	local now = os.clock()
	entry.times[entry.sector] = now - entry.sectorStart
	remote:FireClient(player, "Sector", entry.sector, entry.times[entry.sector])
	entry.sectorStart = now
	entry.sector = sector
	if sector == 1 then
		local total = 0
		for i = 1, 3 do
			total += entry.times[i] or math.huge
		end
		if not entry.invalid and total < (entry.best or math.huge) then
			entry.best = total
			player:SetAttribute("BestLap", total)
		end
		table.clear(entry.times)
		entry.invalid = false
	end
end

task.spawn(function()
	while true do
		local dt = task.wait(0.05)
		for player, entry in entries do
			sample(player, entry, math.min(dt, 0.2))
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	entries[player] = nil
end)

local bindable = Instance.new("BindableEvent")
bindable.Name = "JoinGrid" -- fire at lights out, so the first lap time starts with the race
bindable.Parent = script
bindable.Event:Connect(join)
```

Space centerline parts closely on corners. The search only looks a few nodes ahead, so a car that cuts across the infield stays behind and cannot finish a sector early. A teleporting cheater can still move node by node, so also reject lap times below a floor you set from real testing.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Lap length | 40 to 70 s |
| Grid | 8 to 12 cars |
| Qualifying | 2 timed laps or 3 minutes |
| Start lights | Five steps, then a random 0.5 to 2 s hold |
| Track width | At least 4 car widths, wider into overtaking corners |
| Off track allowance | 0.6 s before the lap is void |
| Tire life | One stop needed only in races of 8 laps or more |

## Map and interface

- Give every track two clear overtaking places: a long straight into a slow corner.
- Braking boards at fixed distances help new drivers more than a driving line.
- Show position, lap, gap ahead, and your sector delta with a plus or minus sign as well as color.
- Let finished drivers and newcomers watch the race.

## Money

Racing games here mostly sell cars or season car packs, team liveries and helmets, a track or VIP pass, private server tools such as race control, extra setup slots, double cash and cosmetics. `references/games.md` lists real prices. In ranked races, equalize performance. Real teams, drivers, series names and liveries belong to others, so create your own championship (see [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)).

## Common mistakes

- One first corner that eats the whole grid. Widen it, or turn car collisions off for the first seconds.
- Penalties with no message or no reason.
- Upgrades that make the back of the grid hopeless.
- Judging a photo finish on the client.
- Waiting several minutes to join the next race.

## Test before launch

- Cut every corner, reverse over the line and drive the pit lane flat out.
- Leave during qualifying and during the lights.
- Run two cars side by side with 200 ms delay.
- Compare a keyboard, gamepad and phone driver on one track.
- Check that a void lap never reaches a leaderboard.

## Related skills

`roblox-racing`, `roblox-vehicles`, `roblox-round-system`, `roblox-leaderboards`, `roblox-collision-groups`, `roblox-teleport-matchmaking`

## Official docs

- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Teams](https://create.roblox.com/docs/players/teams)
- [Matchmaking](https://create.roblox.com/docs/matchmaking)
