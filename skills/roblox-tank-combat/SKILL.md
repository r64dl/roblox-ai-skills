---
name: roblox-tank-combat
description: Build a tank game with weighty driving, slow turrets, server shells, armor angles, weak spots, upgrade trees and team battles. Use for realistic tank battles, crew tanks, tank arenas or tank evolution games.
license: MIT
metadata:
  category: games-shooter
---

# Tank combat

Tanks are slow, loud and strong. The fun is in position: showing your thick side, finding their thin side and making each shot count while the gun reloads.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Tank data, progression and controls are in `references/design.md`.

## Core loop

1. Pick a tank and spawn with your team.
2. Move to cover, watching the map for enemies.
3. Aim, lead the target, fire, then hide while reloading.
4. Read the result: bounced, penetrated, track broken.
5. Earn from damage, spotting and objectives.
6. Unlock a part or a new tank that plays differently.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Arcade arena | Shooting shapes, picking upgrades | Upgrade variety, instant respawn |
| Team battles | Tactics and flanking | Armor rules, maps |
| Crewed tank | Friends sharing one machine | Seat roles, communication |
| Tank builder | Mixing hulls and guns | Part balance, editor |
| Base raiding | Buying an army | Economy, raid protection |

## Build order

1. A tank that drives well on hills (`roblox-vehicles`). Fix this before anything shoots.
2. A turret that turns at its own speed.
3. Server shells with drop and travel time.
4. Armor zones, angles and clear hit messages.
5. One small map with cover, two teams and respawns.
6. A second and third tank that trade speed for armor.

## The key system

The server turns the turret at a limited speed, flies the shell and decides whether it goes through. Each tank is a Model in `workspace.Tanks` with a PrimaryPart, an `OwnerId` and `Health` attribute, and invisible armor parts with an `Armor` thickness.

```luau
-- ServerScriptService/Gunnery.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local SPEED, RELOAD, PENETRATION, DAMAGE, TURN = 600, 5, 120, 340, math.rad(35)

type Gun = { aim: Vector3, yaw: number, ready: number }
type Shell = { position: Vector3, velocity: Vector3, born: number, tank: Model, shooter: Player }

local tanks = workspace:WaitForChild("Tanks")
local remote = Instance.new("RemoteEvent")
remote.Name = "Gunnery"
remote.Parent = ReplicatedStorage

local guns: { [Player]: Gun } = {}
local shells: { Shell } = {}

local function tankOf(player: Player): Model?
	for _, tank in tanks:GetChildren() do
		if tank:IsA("Model") and tank:GetAttribute("OwnerId") == player.UserId
			and (tonumber(tank:GetAttribute("Health")) or 0) > 0 then
			return tank
		end
	end
	return nil
end

local function barrel(tank: Model, gun: Gun): CFrame
	local base = (tank:GetPivot() * CFrame.new(0, 4, 0)) * CFrame.Angles(0, gun.yaw, 0)
	local localAim = base:PointToObjectSpace(gun.aim)
	local flat = math.max(math.sqrt(localAim.X ^ 2 + localAim.Z ^ 2), 1)
	local pitch = math.clamp(math.atan2(localAim.Y, flat), math.rad(-8), math.rad(20))
	return base * CFrame.Angles(pitch, 0, 0) * CFrame.new(0, 0, -10)
end

local function impact(shell: Shell, hit: RaycastResult)
	local target = hit.Instance:FindFirstAncestorOfClass("Model")
	local armor = hit.Instance:GetAttribute("Armor")
	if not target or target.Parent ~= tanks or typeof(armor) ~= "number" then
		return
	end
	local facing = math.clamp(-shell.velocity.Unit:Dot(hit.Normal), 0, 1)
	local result = "Ricochet"
	if facing > math.cos(math.rad(70)) then
		local effective = armor / facing
		if PENETRATION >= effective then
			result = "Penetrated"
			local health = tonumber(target:GetAttribute("Health")) or 0
			target:SetAttribute("Health", math.max(health - DAMAGE, 0))
		else
			result = "Bounced"
		end
	end
	remote:FireClient(shell.shooter, "Hit", result, hit.Position)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, point: unknown)
	if typeof(point) ~= "Vector3" or point ~= point or point.Magnitude > 1e5 then
		return
	end
	local tank = tankOf(player)
	if not tank then
		return
	end
	local gun: Gun = guns[player] or { aim = point, yaw = 0, ready = 0 }
	guns[player] = gun
	gun.aim = point
	local now = os.clock()
	if action == "Fire" and now >= gun.ready then
		gun.ready = now + RELOAD
		local muzzle = barrel(tank, gun)
		table.insert(shells, {
			position = muzzle.Position,
			velocity = muzzle.LookVector * SPEED,
			born = now,
			tank = tank,
			shooter = player,
		})
		remote:FireAllClients("Tracer", muzzle.Position, muzzle.LookVector * SPEED)
	end
end)

RunService.Heartbeat:Connect(function(dt: number)
	for player, gun in guns do
		local tank = tankOf(player)
		if tank then
			local localAim = tank:GetPivot():PointToObjectSpace(gun.aim)
			local wanted = math.atan2(-localAim.X, -localAim.Z)
			local diff = math.atan2(math.sin(wanted - gun.yaw), math.cos(wanted - gun.yaw))
			gun.yaw += math.clamp(diff, -TURN * dt, TURN * dt)
			tank:SetAttribute("TurretYaw", gun.yaw)
		end
	end
	for index = #shells, 1, -1 do
		local shell = shells[index]
		shell.velocity -= Vector3.yAxis * 40 * dt
		local params = RaycastParams.new()
		params.FilterType = Enum.RaycastFilterType.Exclude
		params.FilterDescendantsInstances = { shell.tank }
		local hit = workspace:Raycast(shell.position, shell.velocity * dt, params)
		if hit then
			impact(shell, hit)
		end
		if hit or os.clock() - shell.born > 6 then
			table.remove(shells, index)
		else
			shell.position += shell.velocity * dt
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	guns[player] = nil
end)
```

Clients rotate the turret mesh from `TurretYaw` and draw tracers themselves. Destroyed tanks, respawns and rewards belong in your round code (`roblox-round-system`).

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Top speed | 20 studs/s heavy, 45 light |
| Turret turn | 25 to 50 degrees per second |
| Reload | 3 s light, 8 s heavy |
| Shots to destroy an equal tank | 3 to 5 |
| Front, side, rear armor | 140, 80, 50 |
| Match length | 7 to 10 minutes |

## Map and interface

- Give ridges, buildings and ditches that hide a hull, with three lanes and a flank.
- Show reload as a ring at the crosshair, plus a second mark where the barrel really points.
- Say bounced or penetrated every time. Silent failure feels broken.
- Keep spawn areas out of enemy sight.

## Money

Tank games sell premium tanks or paint, faster research, extra slots and crates. `references/games.md` has real prices. Sell looks and faster unlocking rather than armor free players cannot beat. Random crates bought directly or indirectly with Robux follow `roblox-paid-random-items`.

## Common mistakes

- Physics that flips tanks on pebbles. Keep the center of mass low and drive simple hidden colliders.
- Turrets that snap to the mouse.
- Flat open maps where the first shot wins.
- Using national symbols or real war tragedies carelessly. Invent your own factions.

## Test before launch

- Fire at every face of every tank and at 75 degrees.
- Spam the remote during reload and send absurd aim points.
- Leave while a shell is in flight.
- Drive every slope on the map with the heaviest tank.

## Related skills

`roblox-vehicles`, `roblox-projectiles`, `roblox-network-ownership`, `roblox-physics-constraints`, `roblox-round-system`, `roblox-content-policy`

## Official docs

- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Mechanical constraints](https://create.roblox.com/docs/physics/mechanical-constraints)
- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
