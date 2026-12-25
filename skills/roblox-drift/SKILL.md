---
name: roblox-drift
description: Build a drift or touge game with slide scoring, angle and speed combos, wall clipping rules, tandem runs, tuning and car meets. Use for drifting, mountain pass runs, drift karts or gymkhana.
license: MIT
metadata:
  category: games-sports
---

# Drift and touge

Drifting is scored control of a car that is out of line with where it is going. The player should be able to start a slide in the first minute and still be refining it a month later.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Handling numbers, tandem scoring and tracks are in `references/design.md`.

## Core loop

1. Drive to a corner carrying speed.
2. Break the rear loose with handbrake, weight shift or power.
3. Hold angle, link into the next corner.
4. Straighten cleanly to bank the points, or hit something and lose them.
5. Spend earnings on parts and looks, then find a harder road.

The bank or lose moment is the heart of it. Without risk there is no reason to hold on.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Open free roam | Cruising, meets, photos | Customization and roads |
| Touge | Downhill runs and chases | Corner design and flow |
| Judged zones | Perfect lines | Clear scoring feedback |
| Tandem | Staying close to a friend | Netcode and proximity score |
| Toy drifting | Karts, carts, silly places | Instant fun, low skill floor |

## Build order

1. One car on a flat lot with cones. Tune until a slide is easy to start and save.
2. Slide detection and a combo counter.
3. Walls that end the combo.
4. One linked course with 6 to 8 corners.
5. Cash, parts and saved garage (`roblox-player-data`).
6. Tandem, meets and weekly course boards (`roblox-leaderboards`).

Seats, springs and network ownership are covered in `roblox-vehicles`.

## The key system

The server reads each car's velocity and facing, and scores the angle between them. Impacts are read from a sudden loss of speed, so no touch event from the client is needed.

```luau
-- ServerScriptService/DriftScore.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Drift = {
	car: BasePart,
	pot: number,
	multiplier: number,
	held: number,
	side: number,
	idle: number,
	lastSpeed: number,
	lastPosition: Vector3,
}

local MIN_SPEED, MIN_ANGLE, MAX_ANGLE = 35, math.rad(15), math.rad(100)
local CRASH_DROP, BANK_AFTER, MAX_SPEED = 30, 1.2, 250

local remote = Instance.new("RemoteEvent")
remote.Name = "Drift"
remote.Parent = ReplicatedStorage
local drifts: { [Player]: Drift } = {}

local function watch(player: Player, car: BasePart)
	drifts[player] = {
		car = car, pot = 0, multiplier = 1, held = 0, side = 0, idle = 0,
		lastSpeed = 0, lastPosition = car.Position,
	}
end

local function wipe(d: Drift)
	d.pot, d.multiplier, d.held, d.side, d.idle = 0, 1, 0, 0, 0
end

local function bank(player: Player, d: Drift)
	local earned = math.floor(d.pot * d.multiplier)
	wipe(d)
	if earned > 0 then
		player:SetAttribute("DriftCash", (tonumber(player:GetAttribute("DriftCash")) or 0) + earned)
		remote:FireClient(player, "Banked", earned)
	end
end

local function sample(player: Player, d: Drift, dt: number)
	local car = d.car
	if not car:IsDescendantOf(workspace) then
		drifts[player] = nil
		return
	end
	local flat = car.AssemblyLinearVelocity * Vector3.new(1, 0, 1)
	local speed = flat.Magnitude
	local moved = (car.Position - d.lastPosition).Magnitude
	d.lastPosition = car.Position

	if moved > MAX_SPEED * dt or speed > MAX_SPEED then
		wipe(d) -- teleport or impossible speed
	elseif d.lastSpeed - speed > CRASH_DROP then
		if d.pot > 0 then
			remote:FireClient(player, "Crashed")
		end
		wipe(d)
	else
		local facing = car.CFrame.LookVector * Vector3.new(1, 0, 1)
		local angle, side = 0, 0
		if speed > MIN_SPEED and facing.Magnitude > 0.1 then
			angle = math.acos(math.clamp(facing.Unit:Dot(flat.Unit), -1, 1))
			side = math.sign(facing:Cross(flat).Y)
		end
		if angle > MIN_ANGLE and angle < MAX_ANGLE then
			if d.side ~= 0 and side ~= d.side and d.held > 0.5 then
				d.multiplier = math.min(d.multiplier + 1, 6) -- clean transition
				d.held = 0
			end
			d.side, d.idle = side, 0
			d.held += dt
			d.pot += math.deg(angle) * speed * 0.02 * dt
			remote:FireClient(player, "Sliding", math.floor(d.pot), d.multiplier)
		elseif d.pot > 0 then
			d.idle += dt
			if d.idle > BANK_AFTER then
				bank(player, d)
			end
		end
	end
	d.lastSpeed = speed
end

task.spawn(function()
	while true do
		local dt = task.wait(0.1)
		for player, d in drifts do
			sample(player, d, math.clamp(dt, 0.05, 0.3))
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	drifts[player] = nil -- an unbanked pot is lost on leaving
end)

local bindable = Instance.new("BindableEvent")
bindable.Name = "WatchCar"
bindable.Parent = script
bindable.Event:Connect(watch)
```

Call `WatchCar` when a player sits in their own car, and again after any server teleport such as a garage return, so the jump is not judged. Donuts on the spot earn little because speed is low, but still cap income per minute (`roblox-anti-cheat`).

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Angle that counts | 15 to 100 degrees |
| Speed that counts | Above 35 studs per second |
| Grace before banking | 1.2 s |
| Multiplier | Plus 1 per left to right change, up to 6 |
| First part purchase | After 2 or 3 good runs |
| Practice lot | Visible from spawn |

## Map and interface

- Build corners in pairs that flow left then right.
- Leave run-off on early tracks and add walls on later ones.
- Show the pot large above the car and the multiplier beside it. Flash red on a loss.
- Smoke and tire sound must tell the player the angle without reading numbers.
- Make a lit meet-up area where parked cars can be admired.

## Money

Drift games mostly sell cars and car packs, smoke, flame and headlight colors, wraps, underglow, air suspension, horns, a radio, replay tools, double cash and VIP. `references/games.md` lists real prices. Cosmetics are the natural earner. Design your own car bodies and names, because copied real models, badges and famous liveries can be removed (see [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)). If your setting echoes street racing, keep it away from hurting pedestrians.

## Common mistakes

- Handling that spins out from a small correction.
- Scoring time sideways without speed, which rewards circles.
- A camera that turns with the car body instead of following velocity.
- Upgrades that make drifting harder without saying so.
- Other players' cars knocking a combo away in free roam.

## Test before launch

- Farm donuts, wall ride and reverse in a slide. Check what they pay.
- Reset, teleport and leave during a long combo.
- Drift on a phone with thumbs only.
- Tandem with 200 ms delay and see if both players agree on distance.
- Ask a new player to link two corners after five minutes.

## Related skills

`roblox-vehicles`, `roblox-network-ownership`, `roblox-racing`, `roblox-camera`, `roblox-vfx`, `roblox-game-passes`

## Official docs

- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [VehicleSeat](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat)
- [Gamepad input](https://create.roblox.com/docs/input/gamepad)
