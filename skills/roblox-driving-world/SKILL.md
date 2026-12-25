---
name: roblox-driving-world
description: Build an open-world driving game with a road network, delivery and passenger jobs, fuel, traffic, car meets and map streaming. Use for cruising, truck, bus, taxi, road trip or driving roleplay games.
license: MIT
metadata:
  category: games-building-vehicles
---

# Open world driving

A driving world has to be pleasant when nothing is happening. Good handling, roads with character and a reason to go somewhere matter more than the size of the map.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. Get in the car.
2. Choose a destination: a job, a friend, a meet, a view.
3. Drive, with small decisions on the way (route, speed, fuel).
4. Arrive and get paid or rewarded.
5. Spend on the car or a new one.
6. Unlock farther places.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Cruise and collect | Cars and meets | Looks, sound, photo spots |
| Jobs driving | Being a driver with a route | Clear contracts and roads |
| Road trip co-op | One car, friends, breakdowns | Shared tasks |
| Traffic weaving | Risk and speed | Traffic and near-miss feel |
| Town roleplay | A role with a vehicle | Moderation and role tools |

For owning and selling cars see `roblox-vehicle-collection-tycoon`, and for laps see `roblox-racing`.

## Build order

1. One car on one loop of road until it is a joy (`roblox-vehicles`).
2. Spawning, seats, reset and flip recovery.
3. A delivery job between two points.
4. Money, a second car and saving.
5. More districts with streaming on.
6. Traffic, meets, events.

## The key system

The player's machine usually simulates the car, so the server cannot trust what the car says. It can still trust its own clock: it issues the job, records the start and checks that the trip took a possible time.

```luau
-- ServerScriptService/Jobs.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local TOP_SPEED, REACH, PAY_PER_STUD, MIN_TRIP = 160, 30, 0.2, 200

local remote = Instance.new("RemoteEvent")
remote.Name = "Job"
remote.Parent = ReplicatedStorage

type Job = { pickup: BasePart, dropoff: BasePart, loadedAt: number? }
local jobs: { [Player]: Job } = {}
local rng = Random.new()

local function stops(): { BasePart }
	local found: { BasePart } = {}
	for _, child in workspace:WaitForChild("Stops"):GetChildren() do
		if child:IsA("BasePart") then
			table.insert(found, child)
		end
	end
	return found
end

local function drivingAt(player: Player, place: BasePart): boolean
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local seat = humanoid and humanoid.SeatPart
	if not seat or not seat:IsA("VehicleSeat") or seat:GetAttribute("Owner") ~= player.UserId then
		return false
	end
	return (seat.Position - place.Position).Magnitude <= REACH and seat.AssemblyLinearVelocity.Magnitude < 8
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown)
	local job = jobs[player]
	if action == "Take" and not job then
		local list = stops()
		if #list < 2 then
			return
		end
		local from = list[rng:NextInteger(1, #list)]
		local options: { BasePart } = {}
		for _, stop in list do
			if (stop.Position - from.Position).Magnitude >= MIN_TRIP then
				table.insert(options, stop)
			end
		end
		if #options == 0 then
			return
		end
		local to = options[rng:NextInteger(1, #options)]
		jobs[player] = { pickup = from, dropoff = to, loadedAt = nil }
		remote:FireClient(player, "Go", from)
	elseif action == "Load" and job and not job.loadedAt and drivingAt(player, job.pickup) then
		job.loadedAt = os.clock()
		remote:FireClient(player, "Go", job.dropoff)
	elseif action == "Deliver" and job and job.loadedAt and drivingAt(player, job.dropoff) then
		local distance = (job.dropoff.Position - job.pickup.Position).Magnitude
		if os.clock() - job.loadedAt < distance / TOP_SPEED then
			jobs[player] = nil -- faster than any honest car
			remote:FireClient(player, "Cancelled")
			return
		end
		jobs[player] = nil
		local cash = tonumber(player:GetAttribute("Cash")) or 0
		player:SetAttribute("Cash", cash + math.floor(distance * PAY_PER_STUD))
		remote:FireClient(player, "Paid")
	elseif action == "Quit" then
		jobs[player] = nil
	end
end)

Players.PlayerRemoving:Connect(function(player)
	jobs[player] = nil
end)
```

The car spawner sets the `Owner` attribute on the seat. Set `TOP_SPEED` above your fastest honest car, including downhill, so fair players are never refused.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First job length | 30 to 60 s |
| Later jobs | 3 to 8 minutes, paying more per stud |
| Time to a second car | 20 to 40 minutes |
| Lane width | At least 1.5 times the widest car |
| Something to see | Every 10 to 15 seconds of road |
| Fuel | A full tank lasts several jobs |

## Map and interface

- Build loops, not dead ends, with a few shortcuts to discover.
- Landmarks visible from far away beat minimap reading.
- Show the destination as a marker and a simple line on the road.
- Keep speed and fuel at the edges, away from thumbs.

## Money

Passes here usually sell special vehicles, extra job pay, custom plates or horns, radios and tuning. `references/games.md` lists prices. Use your own vehicle designs and place names unless you hold a license. Typed plates must pass text filtering.

## Common mistakes

- A huge empty map.
- Handling tuned only on keyboard.
- Job rewards given on a client touch.
- Cars stuck forever with no reset.
- Ramming at spawn with no protection.

## Test before launch

- Teleport to a drop-off and deliver at once. It must refuse.
- Leave mid-job and while seated.
- Drive across the map at top speed on a phone with streaming on.
- Spawn a car inside another and inside a wall.

## Related skills

`roblox-vehicles`, `roblox-streaming`, `roblox-network-ownership`, `roblox-collision-groups`, `roblox-racing`, `roblox-text-filtering`, `roblox-anti-cheat`

## Official docs

- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
