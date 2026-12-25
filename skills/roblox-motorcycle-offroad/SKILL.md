---
name: roblox-motorcycle-offroad
description: Build a dirt bike, moped or 4x4 game with wheelies, flips, trick combos, mud and rock trails, winching and crashes. Use for motocross, bike life, stunt riding, mudding or off-road trail games.
license: MIT
metadata:
  category: games-building-vehicles
---

# Motorcycles and off-road

The fun is in the fight between a machine and the ground. A rider balances on one wheel a second longer than they dared, or a truck claws up a ledge after four tries.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Surfaces, parts, trails and controls are in `references/design.md`.

## Core loop

1. Spawn a vehicle next to something rideable.
2. Attempt: a wheelie, a jump, a climb.
3. Land it or fail in a funny way.
4. Bank points or reach the next flag.
5. Buy a part that changes how the next attempt feels.

A failed attempt should cost under 5 seconds. Fast retry is the most important feature in the game.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Stunt and wheelie | Balance, style, showing off | Balance control, camera |
| Motocross | Jumps, rhythm sections, racing | Suspension and landings |
| Trail off-road | Slow problem solving with friends | Grip, gearing, winch |
| Drag bikes | Tuning and shift timing | Short races, clear results |
| City bike life | Riding together through traffic | Social meetups, customization |

## Build order

1. One vehicle that is fun on a flat field with three ramps.
2. Instant reset to the last safe spot.
3. Trick or obstacle detection and a banked score.
4. Two surfaces that handle differently.
5. Garage, parts and saved ownership (`roblox-player-data`).
6. A trail map with gates, and friends who can help each other.

Handling and seats are in `roblox-vehicles`. Keep the rider's client as the physics owner so the bike answers at once.

## The key system

A combo scorer on the server. It samples what the bike is really doing, pays only when the rider lands upright and drops the combo on a crash. The client never sends a score.

```luau
-- ServerScriptService/Stunts.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local CollectionService = game:GetService("CollectionService")

type Combo = {
	points: number,
	multiplier: number,
	airTime: number,
	wheelieTime: number,
	spin: number,
	lastLook: Vector3,
	calm: number,
}

local remote = Instance.new("RemoteEvent")
remote.Name = "Stunt"
remote.Parent = ReplicatedStorage

local combos: { [Model]: Combo } = {}

local function rider(bike: Model): Player?
	local seat = bike:FindFirstChildWhichIsA("VehicleSeat", true)
	local human = seat and seat.Occupant
	local character = human and human.Parent
	if character and character:IsA("Model") then
		return Players:GetPlayerFromCharacter(character)
	end
	return nil
end

local function touching(bike: Model, wheelName: string): boolean
	local wheel = bike:FindFirstChild(wheelName, true)
	if not wheel or not wheel:IsA("BasePart") then
		return false
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { bike }
	local reach = wheel.Size.Y / 2 + 0.6
	return workspace:Raycast(wheel.Position, Vector3.new(0, -reach, 0), params) ~= nil
end

local function fresh(look: Vector3): Combo
	return { points = 0, multiplier = 1, airTime = 0, wheelieTime = 0, spin = 0, lastLook = look, calm = 0 }
end

local function step(bike: Model, dt: number)
	local root = bike.PrimaryPart
	local player = rider(bike)
	if not root or not player then
		combos[bike] = nil
		return
	end
	local look = root.CFrame.LookVector
	local combo = combos[bike] or fresh(look)
	combos[bike] = combo
	local front, rear = touching(bike, "FrontWheel"), touching(bike, "RearWheel")
	local speed = root.AssemblyLinearVelocity.Magnitude
	local upright = root.CFrame.UpVector.Y

	if upright < 0.2 and (front or rear) then
		if combo.points > 0 then
			remote:FireClient(player, "Crashed", math.floor(combo.points))
		end
		combos[bike] = fresh(look)
		return
	end

	if not front and not rear then
		combo.airTime += dt
		combo.spin += math.acos(math.clamp(look:Dot(combo.lastLook), -1, 1))
		combo.calm = 0
	elseif rear and not front and speed > 15 and look.Y > 0.25 then
		combo.wheelieTime += dt
		combo.points += 40 * dt
		combo.calm = 0
	elseif front and rear and upright > 0.75 then
		if combo.airTime > 0.6 then
			local turns = math.floor(combo.spin / math.pi + 0.25)
			combo.points += 60 * combo.airTime + 100 * turns
			combo.multiplier = math.min(combo.multiplier + 1, 5)
		end
		combo.airTime, combo.spin, combo.wheelieTime = 0, 0, 0
		combo.calm += dt
		if combo.calm > 1.5 and combo.points > 0 then
			local earned = math.floor(combo.points * combo.multiplier)
			player:SetAttribute("Style", (tonumber(player:GetAttribute("Style")) or 0) + earned)
			remote:FireClient(player, "Banked", earned, combo.multiplier)
			combos[bike] = fresh(look)
			return
		end
	end
	combo.lastLook = look
	if combo.points > 0 then
		remote:FireClient(player, "Running", math.floor(combo.points), combo.multiplier)
	end
end

-- State is kept per bike: a rider who jumps off or leaves empties the seat, and the next step drops the combo.
CollectionService:GetInstanceRemovedSignal("StuntBike"):Connect(function(bike)
	if bike:IsA("Model") then
		combos[bike] = nil
	end
end)

task.spawn(function()
	while true do
		local dt = task.wait(0.1)
		for _, bike in CollectionService:GetTagged("StuntBike") do
			if bike:IsA("Model") and bike:IsDescendantOf(workspace) then
				step(bike, math.min(dt, 0.25))
			end
		end
	end
end)
```

Because the rider simulates the bike, a cheater can still fake motion. Cap style per minute, ignore air times no ramp could give and keep leaderboards server side (`roblox-anti-cheat`).

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Reset after a crash | 2 to 3 s, or at once with a button |
| Wheelie assist | On for new riders, gently holds the front near 30 degrees |
| Counted jump | 0.6 s of air or more |
| Combo window | 1.5 s of calm riding before points bank |
| First trail | 3 to 5 minutes with 4 checkpoints |
| Mud slowdown | 40 to 60 percent of dry speed, never a full stop |

## Map and interface

- Put a jump and a flat practice strip within sight of spawn.
- Mark trails by difficulty with a shape and a color.
- Show running combo large, speed small, and nothing else during a stunt.
- Leave a garage or meet-up area where riders can look at each other's bikes.
- Build climbs with more than one line, so skill shows.

## Money

These games mostly sell extra or faster vehicles, vehicle packs, paint, exhaust and tire smoke colors, a radio, a drone or free camera, extra truck slots, rocket boost, double cash and building allowances for stunt parks. `references/games.md` lists real prices. Keep boost and faster bikes out of ranked times, or give them their own class. Invent your own makes and models, and never copy badges or liveries (see [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)).

## Common mistakes

- A bike that falls over at rest or wobbles from tiny bumps.
- Long walks back to the vehicle after a crash.
- Mud that only slows, with no technique that helps.
- Camera locked rigidly to a bouncing frame.
- Making police chases or weapons the main draw in a game young riders will join. Check your content maturity answers (`roblox-content-policy`).

## Test before launch

- Ride into walls, water and other players. Every case must recover.
- Sit as a passenger, jump off mid combo and leave the game during a jump.
- Play with 200 ms delay while a friend watches your bike.
- Ride ten minutes on a phone without touching the settings.
- Spawn twenty vehicles and watch the frame rate.

## Related skills

`roblox-vehicles`, `roblox-physics-constraints`, `roblox-network-ownership`, `roblox-ragdoll`, `roblox-camera`, `roblox-terrain`

## Official docs

- [Physics](https://create.roblox.com/docs/physics)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
