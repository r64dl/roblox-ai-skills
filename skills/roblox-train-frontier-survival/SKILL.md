---
name: roblox-train-frontier-survival
description: Build survival on a moving base such as a train, truck or RV with fuel, stops, looting, defense and a distance goal. Use for frontier rail survival, last train horror and road escape games.
license: MIT
metadata:
  category: games-survival
---

# Survival on a moving base

The home moves and the clock is the fuel gauge. At each stop the player chooses between one more building and leaving while there is still time.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Route data, enemies and controls are in `references/design.md`.

## Core loop

1. Ride: repair, sort loot and keep watch.
2. A stop appears ahead.
3. Jump off, search and fight.
4. Carry fuel and goods back.
5. Feed the engine and improve the vehicle.
6. Go farther, where stops are richer and meaner.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Frontier train | Crew defense and long hauls | Car upgrades, hordes |
| Patchwork RV | Keeping a wreck alive | Parts, breakdowns, driving |
| Night train horror | Watching passengers | Judgment (`roblox-anomaly`) |
| Station by station | Rules at each stop | Varied stops |
| Raft or ship | Sailing and sunken loot | Water feel, building |

Invent your own route, era and threat. Do not reuse another game's locomotive, map order or monsters.

## Build order

1. A still vehicle, scrolling scenery and a fuel gauge. Does it feel like travel?
2. One stop with fuel to carry back.
3. An engine that accepts fuel, and a failure when empty.
4. One enemy that attacks the vehicle.
5. A shop or upgrade point.
6. A route with stops of rising danger and a final goal.
7. Saved unlocks between runs (`roblox-player-data`).

## The key system

Keep the vehicle still and move the world. Players can walk, build and shoot on anchored floors with no physics jitter. The server tracks fuel, speed and distance, and clients use the same numbers to scroll scenery.

```luau
-- ServerScriptService/Journey.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local TOP_SPEED, ACCEL, BURN, TANK = 30, 3, 0.8, 100
local STOP_EVERY, REACH, FUEL_VALUES = 900, 10, { Plank = 8, Coal = 25 } :: { [string]: number }

local engine = workspace:WaitForChild("Engine") :: BasePart

local control = Instance.new("RemoteEvent")
control.Name = "Journey"
control.Parent = ReplicatedStorage

local state = Instance.new("Configuration")
state.Name = "JourneyState"
state.Parent = ReplicatedStorage

local fuel, speed, distance = 40, 0, 0
local throttle = false
local nextStop = STOP_EVERY

local function near(player: Player, position: Vector3): boolean
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not humanoid or humanoid.Health <= 0 or not root or not root:IsA("BasePart") then
		return false
	end
	return (root.Position - position).Magnitude <= REACH
end

control.OnServerEvent:Connect(function(player: Player, action: unknown, item: unknown)
	if not near(player, engine.Position) then
		return
	end
	if action == "Throttle" then
		throttle = not throttle
	elseif action == "Feed" and typeof(item) == "Instance" and item:IsA("Tool") then
		local value = FUEL_VALUES[item.Name]
		-- the tool must be held by this player, and fuel tools are made only by the server
		if value and item.Parent == player.Character and item:GetAttribute("Used") ~= true and fuel < TANK then
			item:SetAttribute("Used", true)
			item:Destroy()
			fuel = math.min(fuel + value, TANK)
		end
	end
end)

local sinceSend = 0
RunService.Heartbeat:Connect(function(dt)
	local target = if throttle and fuel > 0 then TOP_SPEED else 0
	speed += math.clamp(target - speed, -ACCEL * dt, ACCEL * dt)
	if throttle and fuel > 0 then
		fuel = math.max(fuel - BURN * dt, 0)
	end
	distance += speed * dt
	if distance >= nextStop then
		distance, speed, throttle = nextStop, 0, false
		state:SetAttribute("Stop", nextStop // STOP_EVERY) -- your director loads this stop
		nextStop += STOP_EVERY
	end
	sinceSend += dt
	if sinceSend >= 0.2 then
		sinceSend = 0
		state:SetAttribute("Fuel", fuel)
		state:SetAttribute("Speed", speed)
		state:SetAttribute("Distance", distance)
	end
end)

-- nobody left aboard means the train waits
Players.PlayerRemoving:Connect(function()
	if #Players:GetPlayers() <= 1 then
		throttle = false
	end
end)
```

Load the stop's buildings beside the track when `Stop` changes, and remove them once the train has left. On the client, move scenery pieces backward by speed times delta time and recycle them. If players must be able to stay behind and catch up, decide that early, because a still train makes it simple to wait or to teleport them back.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Ride between stops | 45 to 90 s |
| Time at a stop | As long as they like, with danger rising after 90 s |
| Starting fuel | Enough to reach stop one with little left |
| Run length | 20 to 40 minutes, with checkpoints |
| Crew | 1 to 8 |
| Trip to first upgrade | Two stops |

## Map and interface

- Show fuel, distance to next stop and distance to the goal.
- Make stops readable from far away: a water tower means one thing, a church another.
- Give everyone a job on the ride: driver, lookout, stoker, repairer.
- Color and label fuel items so new players pick them up.
- Ring a bell before departure.

## Money

Passes seen in `references/games.md` include extra storage, starting kits, classes, weapons, revives, skins and furniture. Sell kits that change style or save a little time, and keep the route beatable without them. Cap paid revives per run. Random class or crate rolls follow `roblox-paid-random-items`.

## Common mistakes

- Driving the whole vehicle with physics and watching players fall through.
- Long rides with nothing to do.
- Leaving a friend behind with no way back.
- Fuel so scarce that one mistake ends an hour.
- Loot that two players can both take.

## Test before launch

- Feed the engine from far away, twice in one frame and with a fake item.
- Leave mid-stop as the last driver.
- Finish a route solo and with a full crew.
- Check part count after ten stops.

## Related skills

`roblox-inventory`, `roblox-enemy-ai`, `roblox-procedural-generation`, `roblox-guns-hitscan`, `roblox-night-survival`, `roblox-teleport-matchmaking`

## Official docs

- [Streaming](https://create.roblox.com/docs/workspace/streaming)
- [Attributes](https://create.roblox.com/docs/studio/properties#instance-attributes)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
