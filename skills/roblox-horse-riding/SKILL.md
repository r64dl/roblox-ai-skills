---
name: roblox-horse-riding
description: Build a horse game with gaits, stamina, care and bonding, wild horse taming, breeding with inherited coats, stables, trails and competitions. Use for ranches, equestrian roleplay, show jumping and horse racing.
license: MIT
metadata:
  category: games-rpg
---

# Horse games

Horse players want a relationship with an animal and a skill in riding it. A horse must feel alive underfoot, answer to the rider and look like nobody else's. Speed alone is a car with legs.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Genetics, care and competitions are in `references/design.md`.

## Core loop

1. Visit your horse in the stable.
2. Care for it: water, feed, brush.
3. Ride out on a trail or into an arena.
4. Earn from shows, jobs or finds.
5. Buy tack, train a skill, expand the barn.
6. Tame or breed the next horse.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Realistic riding | Gaits, tack, coats | Animation and coat art |
| Wild taming | Finding and roping | Chase and rarity |
| Breeding | Planning a foal | Honest genetics |
| Competition | Clean rounds and times | Courses and controls |
| Stable or motel manager | Running a busy yard | Care tasks and flow |

## Build order

1. One horse whose walk, trot, canter and gallop feel right (`roblox-animation`).
2. Mounting, camera and a jump.
3. A trail with things to look at.
4. Care tasks and bond.
5. Coats and saved horses (`roblox-player-data`).
6. A jumping course, then taming or breeding.

## The key system

The horse follows the rider's gait request, but the server decides which gaits are allowed. It drains stamina by gait, measures real movement and grows the bond from riding and brushing.

```luau
-- ServerScriptService/Riding.server.luau
-- workspace.Horses holds horse models with a Humanoid, a VehicleSeat or Seat, and attribute OwnerId.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Gait = { speed: number, stamina: number } -- stamina change per second
local GAITS: { Gait } = {
	{ speed = 8, stamina = 6 }, -- walk
	{ speed = 18, stamina = 1 }, -- trot
	{ speed = 30, stamina = -4 }, -- canter
	{ speed = 44, stamina = -10 }, -- gallop
}
local TICK = 0.5

type Ride = { horse: Model, gait: number, stamina: number, last: Vector3, changed: number }

local remote = Instance.new("RemoteEvent")
remote.Name = "Riding"
remote.Parent = ReplicatedStorage

local rides: { [Player]: Ride } = {}

local function ridden(player: Player): Model?
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local seat = humanoid and humanoid.SeatPart
	local horse = seat and seat.Parent
	local herd = workspace:FindFirstChild("Horses")
	if horse and horse:IsA("Model") and horse.Parent == herd and horse:GetAttribute("OwnerId") == player.UserId then
		return horse
	end
	return nil
end

-- A bonded horse tires more slowly and will gallop.
local function topGait(ride: Ride): number
	local bond = tonumber(ride.horse:GetAttribute("Bond")) or 0
	if ride.stamina <= 0 then
		return 2
	end
	return if bond >= 20 then 4 else 3
end

local function setGait(ride: Ride, gait: number)
	ride.gait = gait
	ride.horse:SetAttribute("Gait", gait)
	local humanoid = ride.horse:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.WalkSpeed = GAITS[gait].speed
	end
end

remote.OnServerEvent:Connect(function(player: Player, step: unknown)
	local ride = rides[player]
	if not ride or (step ~= 1 and step ~= -1) or os.clock() - ride.changed < 0.3 then
		return
	end
	ride.changed = os.clock()
	setGait(ride, math.clamp(ride.gait + (step :: number), 1, topGait(ride)))
end)

local function update(player: Player, horse: Model, dt: number)
	local root = horse.PrimaryPart
	if not root then
		return
	end
	local current = rides[player]
	if not current or current.horse ~= horse then
		local fresh: Ride = { horse = horse, gait = 1, stamina = 100, last = root.Position, changed = 0 }
		rides[player] = fresh
		root:SetNetworkOwner(player) -- the rider steers smoothly
		setGait(fresh, 1)
		return
	end
	local ride: Ride = current
	local offset = (root.Position - ride.last) * Vector3.new(1, 0, 1)
	local speed = offset.Magnitude / dt
	ride.last = root.Position
	if speed > GAITS[ride.gait].speed * 1.6 + 8 then
		root:SetNetworkOwner(nil) -- too fast: take control back and stop
		root.AssemblyLinearVelocity = Vector3.zero
		rides[player] = nil
		return
	end
	local moving = speed > 1
	local change = if moving then GAITS[ride.gait].stamina else 10
	ride.stamina = math.clamp(ride.stamina + change * dt, 0, 100)
	player:SetAttribute("HorseStamina", math.floor(ride.stamina))
	if ride.gait > topGait(ride) then
		setGait(ride, topGait(ride))
	end
	if moving then
		local bond = tonumber(horse:GetAttribute("Bond")) or 0
		horse:SetAttribute("Bond", math.min(bond + dt / 30, 100))
	end
end

Players.PlayerRemoving:Connect(function(player)
	rides[player] = nil
end)

local previous = os.clock()
while true do
	task.wait(TICK)
	local now = os.clock()
	local dt = now - previous
	previous = now
	for _, player in Players:GetPlayers() do
		local horse = ridden(player)
		if horse then
			update(player, horse, dt)
		else
			local ride = rides[player]
			if ride then
				setGait(ride, 1)
				rides[player] = nil
			end
		end
	end
end
```

The client moves the horse with `Humanoid:Move` from the rider's input while it owns the parts. Because the owner can change its own physics, the server's speed check is what counts.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Gallop from full stamina | About 10 seconds |
| Recovery standing | 10 seconds to full |
| Care round | Under 1 minute, two or three times a session |
| First trail | 3 to 5 minutes end to end |
| Foal to rideable | 15 to 30 minutes of play, not real days |

## Map and interface

- Stable, paddock and trail head within sight of spawn.
- Show gait and stamina only while riding.
- Make trails loop, with water, hills and a view.

## Money

Games of this type mostly sell rare breeds and coats, extra stalls and inventory, training boosts, tack and cosmetic packs and VIP. `references/games.md` lists real prices. Breeding and random foals bought with Robux or bought currency count as paid random items (`roblox-paid-random-items`).

## Common mistakes

- A horse that turns like a boat or slides on slopes.
- Care that punishes a day away with a sick or lost horse.
- Coats that hide in shadow and look alike.
- Empty open land with nowhere worth riding.

## Test before launch

- Sit on another player's horse.
- Jump off at a gallop and leave the game mounted.
- Ride every slope, fence and shallow river.
- Try all gait controls on a phone.

## Related skills

`roblox-animation`, `roblox-procedural-animation`, `roblox-network-ownership`, `roblox-pets`, `roblox-racing`, `roblox-stylized-landscapes`

## Official docs

- [Physics network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Seat](https://create.roblox.com/docs/reference/engine/classes/Seat)
- [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
