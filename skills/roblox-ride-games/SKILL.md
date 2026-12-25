---
name: roblox-ride-games
description: Build cart rides, coasters and downhill rides with smooth track movement, speed control, derailing, checkpoints and co-op seats. Use for cart rides, sled or bike descents and silly-vehicle downhill runs.
license: MIT
metadata:
  category: games-obby
---

# Cart rides and downhill rides

A ride game gives players a vehicle, a track going somewhere high or silly, and just enough control to ruin it. The pleasure is momentum, the view, and friends shouting in the same cart.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Track data, downhill steering and controls are in `references/design.md`.

## Core loop

1. Hop on at a station.
2. Push, brake or steer as the track throws curves, gaps and jokes.
3. Misjudge one, fly off, and laugh.
4. Return to the last station in a few seconds.
5. Finish, take a badge or a new cart, and try the next track.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Rail cart ride | Traps, gags and sharing a cart | Smooth motion and set pieces |
| Downhill racing | Speed and clean lines | Steering feel and camera |
| Distance sledding | Beating your own record | Upgrades and pacing |
| Ride builder | Making tracks for others | Editor limits and saving |
| Scenic coaster | The view and the drop | Scenery and sound |

## Build order

1. One cart on ten track points with push and brake. Ride it for ten minutes.
2. Slopes, a derail speed and station checkpoints.
3. Six set pieces: a jump, a tunnel, a crossing train, a loop, a false ending, a finale.
4. A second seat and simple cosmetics.
5. Saved stations, coins and badges (`roblox-player-data`).
6. More tracks, then leaderboards or an editor.

## The key system

For rails, do not fight the physics engine. Each cart is one anchored model, and the server moves it by distance along the track. Riders only send a throttle value. The cart can never clip through the rail, spin away or be flung by another player.

Number parts `1`, `2`, `3` in `workspace.Track`. Optional attributes are `MaxSpeed` (derail above this) and `Station`. Put carts in `workspace.Carts`, each a model with an anchored PrimaryPart, a `VehicleSeat` named `Drive` and other parts welded or anchored as one model.

```luau
-- ServerScriptService/Carts.server.luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

type Node = { position: Vector3, along: number, limit: number, station: boolean }
type Cart = { model: Model, seat: VehicleSeat, along: number, speed: number, station: number }

local GRAVITY, DRAG, PUSH, TOP_SPEED, IDLE_SPEED = 60, 0.25, 18, 90, 6

local track: { Node } = {}
local folder = workspace:WaitForChild("Track")
while true do
	local part = folder:FindFirstChild(tostring(#track + 1))
	if not part or not part:IsA("BasePart") then
		break
	end
	local last = track[#track]
	table.insert(track, {
		position = part.Position,
		along = if last then last.along + (part.Position - last.position).Magnitude else 0,
		limit = tonumber(part:GetAttribute("MaxSpeed")) or math.huge,
		station = part:GetAttribute("Station") == true,
	})
end
assert(#track >= 2, "Track needs at least two numbered parts")

local function sample(along: number): (number, CFrame)
	local i = 1
	while i < #track - 1 and track[i + 1].along <= along do
		i += 1
	end
	local a, b = track[i], track[i + 1]
	local t = math.clamp((along - a.along) / math.max(b.along - a.along, 0.001), 0, 1)
	local position = a.position:Lerp(b.position, t)
	return i, CFrame.lookAt(position, position + (b.position - a.position))
end

local carts: { Cart } = {}
for _, model in workspace:WaitForChild("Carts"):GetChildren() do
	local seat = model:FindFirstChild("Drive")
	if model:IsA("Model") and model.PrimaryPart and seat and seat:IsA("VehicleSeat") then
		table.insert(carts, { model = model, seat = seat, along = 0, speed = 0, station = 1 })
	end
end

local function reset(cart: Cart)
	cart.along, cart.speed = track[cart.station].along, 0
	local occupant = cart.seat.Occupant
	if occupant then
		occupant.Sit = false
	end
	local _, frame = sample(cart.along)
	cart.model:PivotTo(frame)
end

local function step(cart: Cart, dt: number)
	local occupant = cart.seat.Occupant
	local rider = occupant and Players:GetPlayerFromCharacter(occupant.Parent :: Model)
	if not rider then
		if cart.along ~= track[cart.station].along then
			reset(cart) -- abandoned carts go home
		end
		return
	end
	local index, frame = sample(cart.along)
	local throttle = math.clamp(cart.seat.ThrottleFloat, -1, 1)
	local slope = -frame.LookVector.Y -- positive when heading downhill
	cart.speed += (GRAVITY * slope + PUSH * throttle - DRAG * cart.speed) * dt
	cart.speed = math.clamp(cart.speed, if throttle < 0 then 0 else IDLE_SPEED, TOP_SPEED)
	if cart.speed > track[index].limit then
		rider:SetAttribute("Derails", (tonumber(rider:GetAttribute("Derails")) or 0) + 1)
		reset(cart)
		return
	end
	cart.along = math.min(cart.along + cart.speed * dt, track[#track].along)
	for i = cart.station + 1, index do
		if track[i].station then
			cart.station = i
		end
	end
	local _, nextFrame = sample(cart.along)
	cart.model:PivotTo(nextFrame)
	rider:SetAttribute("CartSpeed", math.floor(cart.speed))
	if cart.along >= track[#track].along then
		rider:SetAttribute("Finishes", (tonumber(rider:GetAttribute("Finishes")) or 0) + 1)
		cart.station = 1
		reset(cart)
	end
end

RunService.Heartbeat:Connect(function(dt)
	for _, cart in carts do
		step(cart, math.min(dt, 0.1))
	end
end)
```

`ThrottleFloat` comes from the seated player, so it is clamped and only ever changes their own cart's push. Server-moved models can look steppy on slow connections. Smooth them with a client copy that follows the server position (`design.md` shows how).

## Starting numbers

These are starting points to test on your own track.

| Thing | Start with |
| --- | --- |
| Idle creep speed | 6 studs/s, so nobody stalls on a hill |
| Comfortable cruise | 25 to 40 studs/s |
| Derail limit on sharp turns | 30 to 45, shown by a sign well before |
| Stations | Every 45 to 90 s of riding |
| Track length at launch | 6 to 10 minutes |
| Something new | Every 15 s |

## Map and interface

- Let riders see far ahead. Anticipation is half the fun.
- Mark dangerous turns with color and a sign, not color alone.
- Show a speed bar with the safe zone, and nothing else during the ride.
- Give each section one theme so clips are recognizable.
- Put a free walk route from each station back to friends.

## Money

Ride games sell cart skins, trails, a radio, a flying carpet or speed item for walking, extra cart power, more editor slots and coin boosts. See real prices in `references/games.md`. Do not sell the only way to survive a turn. Stage skips belong in developer products (`roblox-developer-products`).

## Common mistakes

- A cart on loose physics that flips for no visible reason.
- Long flat stretches with nothing to look at.
- One cart for a full server.
- Derails with no warning.
- Restarting the whole track after a mistake.

## Test before launch

- Ride with two seated players, then have the driver jump out mid-track.
- Leave the game on a slope and confirm the cart returns.
- Hold push for the whole track and see which turns punish it.
- Try to knock a cart with tools or bodies.
- Ride on a phone and check that seat controls are reachable.

## Related skills

`roblox-vehicles`, `roblox-building`, `roblox-camera`, `roblox-collision-groups`, `roblox-obby`, `roblox-audio`

## Official docs

- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [VehicleSeat](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
