---
name: roblox-train-bus-truck
description: Build a train, bus or truck game with routes, stops, timetables, doors, passengers, cargo contracts and scoring for smooth driving. Use for railway sims, bus sims, trucking or delivery hauling.
license: MIT
metadata:
  category: games-building-vehicles
---

# Trains, buses and trucks

The vehicle is big, slow to stop and full of responsibility. Players enjoy doing a calm job well: arriving on time, stopping at the right mark and keeping people or cargo safe.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Route data, cargo, content and controls are in `references/design.md`.

## Core loop

1. Choose a route or contract and a vehicle that fits it.
2. Pull out, follow signs, signals and speed limits.
3. Stop inside the marked zone, open doors or load.
4. Get graded on time, stop position and smoothness.
5. Earn pay, unlock longer routes and larger vehicles.

A first run should take 3 to 6 minutes. Offer long runs of 15 minutes or more only as a choice.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Railway sim | Signals, braking curves, real working roles | Braking feel, timetables, staff roles |
| Bus route sim | Passengers, punctuality, detailed buses | Stops, doors, mirrors and cameras |
| Cargo trucking | Long roads, weather, growing a fleet | Trailer handling, contract variety |
| Crash playground | Big things breaking | Damage, repeat speed, safe performance |
| Transport tycoon | A company that earns while you watch | Fleet screen, clear returns |

A train on fixed rails and a truck with a trailer are different engineering problems. Build one first.

## Build order

1. One vehicle, one straight road or track, two stops. Is braking into the mark fun with gray boxes?
2. Server grading of each stop.
3. Passengers or cargo you can see getting on and off.
4. A looping route with traffic or signals that asks for attention.
5. Saved money, three vehicles, unlocks (`roblox-player-data`).
6. Multiplayer roles such as dispatcher, guard or convoy partner.
7. Weather, night and events (`roblox-weather-daynight`).

Vehicle physics basics are covered by `roblox-vehicles`. For rails, consider moving the train yourself along a path of distances instead of letting wheels touch track.

## The key system

The server owns the timetable. It watches the vehicle it already knows about, decides when a stop counts and grades it. The client only asks to open doors.

```luau
-- ServerScriptService/RouteRunner.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Stop = { name: string, position: Vector3, direction: Vector3, due: number }
type Run = {
	vehicle: Model,
	nextStop: number,
	startedAt: number,
	roughness: number,
	lastVelocity: Vector3,
	boarding: boolean,
}

local ROUTE: { Stop } = {
	{ name = "Depot Road", position = Vector3.new(0, 3, 200), direction = Vector3.zAxis, due = 30 },
	{ name = "Mill Lane", position = Vector3.new(0, 3, 600), direction = Vector3.zAxis, due = 80 },
}
local ZONE, STOPPED, PERFECT = 14, 0.8, 3
local SMOOTH_LIMIT = 18 -- studs per second squared before riders complain

local remote = Instance.new("RemoteEvent")
remote.Name = "RouteDoors"
remote.Parent = ReplicatedStorage

local runs: { [Player]: Run } = {}

local function driverSeat(vehicle: Model): VehicleSeat?
	return vehicle:FindFirstChildWhichIsA("VehicleSeat", true)
end

local function isDriving(player: Player, vehicle: Model): boolean
	local seat = driverSeat(vehicle)
	local occupant = seat and seat.Occupant
	local character = occupant and occupant.Parent
	return character ~= nil and character:IsA("Model") and Players:GetPlayerFromCharacter(character) == player
end

local function startRun(player: Player, vehicle: Model)
	runs[player] = {
		vehicle = vehicle,
		nextStop = 1,
		startedAt = os.clock(),
		roughness = 0,
		lastVelocity = Vector3.zero,
		boarding = false,
	}
end

local function grade(run: Run, stop: Stop, offset: number): (number, string)
	local late = os.clock() - run.startedAt - stop.due
	local punctual = math.clamp(1 - math.max(math.abs(late) - 5, 0) / 30, 0, 1)
	local accurate = math.clamp(1 - math.max(offset - PERFECT, 0) / (ZONE - PERFECT), 0, 1)
	local smooth = math.clamp(1 - run.roughness / 20, 0, 1)
	local score = math.floor(40 * punctual + 35 * accurate + 25 * smooth + 0.5)
	local word = if late > 5 then "Late" elseif late < -5 then "Early" else "On time"
	return score, word
end

remote.OnServerEvent:Connect(function(player: Player)
	local run = runs[player]
	if not run or run.boarding or not isDriving(player, run.vehicle) then
		return
	end
	local stop = ROUTE[run.nextStop]
	local root = run.vehicle.PrimaryPart
	if not stop or not root then
		return
	end
	local offset = math.abs((root.Position - stop.position):Dot(stop.direction))
	local distance = (root.Position - stop.position).Magnitude
	if distance > ZONE or root.AssemblyLinearVelocity.Magnitude > STOPPED then
		remote:FireClient(player, "Refused", stop.name)
		return
	end
	run.boarding = true
	local score, word = grade(run, stop, offset)
	remote:FireClient(player, "Boarding", stop.name, score, word)
	task.delay(4, function()
		if runs[player] ~= run then
			return -- left or restarted while boarding
		end
		player:SetAttribute("Pay", (tonumber(player:GetAttribute("Pay")) or 0) + score)
		run.nextStop += 1
		run.roughness = 0
		run.boarding = false
		if run.nextStop > #ROUTE then
			runs[player] = nil
			remote:FireClient(player, "Finished")
		end
	end)
end)

task.spawn(function()
	while true do
		local dt = task.wait(0.2)
		for _, run in runs do
			local root = run.vehicle.PrimaryPart
			if root then
				local velocity = root.AssemblyLinearVelocity
				local change = (velocity - run.lastVelocity).Magnitude / dt
				run.lastVelocity = velocity
				if change > SMOOTH_LIMIT then
					run.roughness += dt * (change / SMOOTH_LIMIT)
				end
			end
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	runs[player] = nil
end)

-- Call this from your depot once it has spawned a vehicle for the player.
local start = Instance.new("BindableEvent")
start.Name = "StartRun"
start.Parent = script
start.Event:Connect(startRun)
```

The driver's client usually simulates the vehicle for smooth steering, so its position can be faked. Cap the pay per minute, reject runs that finish faster than the road allows and log outliers (`roblox-network-ownership`, `roblox-anti-cheat`).

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Stop zone | 14 studs from the mark, perfect within 3 |
| On time | Within 5 s of the timetable |
| Time between stops | 40 to 90 s |
| Stops on a first route | 3 or 4 |
| Boarding wait | 4 s, shorter with a second door |
| Full stopping distance | Long enough that braking needs planning, about 80 to 150 studs |
| First new vehicle | After 3 or 4 runs |

## Map and interface

- Put stop marks on the road and a countdown of distance to the next one on screen.
- Speed, limit, next stop and time early or late are the only things the driver must see while moving.
- Use landmarks every 20 seconds of driving so players learn the route without a map.
- Give trains clear signals with shapes as well as colors, and give the reason when one holds you.
- Let passengers ride along and see the same next-stop sign.

## Money

Games of this type mostly sell special or premium vehicles, emergency or classic vehicle packs, paint, plates and horns, a personal radio, extra fuel or cargo protection, double pay and tools for serious players such as a timetable editor. `references/games.md` lists real prices. Keep every route drivable in a free vehicle, and never sell safety from a penalty that you made harsher to sell it. Do not use real company names, liveries or bus and train models you have no right to. Design your own operator (see [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)).

## Common mistakes

- Vehicles that stop instantly, which removes the skill.
- Ten minutes of empty road with nothing to decide.
- Trailers joined with stiff welds or loose constraints that shake the whole rig.
- Passengers simulated as full physics characters inside a moving vehicle.
- Failing a whole run for one small error instead of lowering the grade.

## Test before launch

- Fire the door remote while moving, from the passenger seat, far from the stop and twice at once.
- Leave the server while boarding, then rejoin.
- Drive the first route with 200 ms of delay and a passenger aboard. Do they jitter?
- Drive on a phone using only the on-screen pedals.
- Have someone who does not know the route finish it without help.

## Related skills

`roblox-vehicles`, `roblox-network-ownership`, `roblox-player-data`, `roblox-economy-balance`, `roblox-secure-remotes`, `roblox-streaming`

## Official docs

- [VehicleSeat](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
