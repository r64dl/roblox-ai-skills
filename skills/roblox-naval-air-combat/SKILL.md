---
name: roblox-naval-air-combat
description: Build warship, plane and combined arms battles with simple flight and sailing, turrets, missile lock and flares, carriers and team objectives. Use for dogfights, sea battles, ship duels or air and sea wars.
license: MIT
metadata:
  category: games-shooter
---

# Ships, planes and combined arms

A combined battle gives each player a different speed of thought. Pilots react in seconds, captains plan a minute ahead and gunners guard both. The design job is making each depend on the others.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Vehicle roles, damage and controls are in `references/design.md`.

## Core loop

1. Spawn at a harbor, airfield or carrier and choose a craft.
2. Travel to the fight, with something to watch on the way.
3. Attack a target suited to that craft.
4. Survive, return to repair and rearm, or respawn.
5. Team progress moves: an island taken, a carrier damaged.
6. Earn toward the next craft.

Get a new player into combat within 30 seconds of spawning.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Jet dogfights | Chasing, locking, dodging | Flight feel, camera |
| Ship duels | Broadsides and boarding | Damage, crew jobs |
| Team sea war | Carriers, islands, roles | Objectives, vehicle balance |
| Block ships and planes | Building what you fight with | Editor, part limits |
| Submarine hunting | Patience and sound | Detection rules |

## Build order

1. One craft that is pleasant to steer (`roblox-vehicles`).
2. One weapon with server hits.
3. A counter: flares, turning, smoke or anti-air guns.
4. Two teams, spawns and one objective.
5. A second domain, so air and sea meet.
6. Saved unlocks (`roblox-player-data`).

## The key system

A guided missile with a counter. The server checks that the lock was held, flies the missile with a limited turn rate and lets flares break it. Craft are Models in `workspace.Craft` with a PrimaryPart and `OwnerId`, `Team` and `Health` attributes.

```luau
-- ServerScriptService/Missiles.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local LOCK_TIME, LOCK_RANGE, LOCK_DOT = 2, 1500, math.cos(math.rad(20))
local SPEED, TURN, LIFE, DAMAGE, COOLDOWN = 380, math.rad(55), 8, 60, 6

type Lock = { target: Model, since: number }
type Missile = { position: Vector3, heading: Vector3, target: Model?, born: number }

local craft = workspace:WaitForChild("Craft")
local remote = Instance.new("RemoteEvent")
remote.Name = "Missiles"
remote.Parent = ReplicatedStorage

local locks: { [Player]: Lock } = {}
local ready: { [Player]: number } = {}
local flares: { [Model]: number } = {}
local missiles: { Missile } = {}

local function ownCraft(player: Player): Model?
	for _, model in craft:GetChildren() do
		if model:IsA("Model") and model:GetAttribute("OwnerId") == player.UserId
			and (tonumber(model:GetAttribute("Health")) or 0) > 0 then
			return model
		end
	end
	return nil
end

local function inSight(from: Model, to: Model): boolean
	local origin = from:GetPivot()
	local offset = to:GetPivot().Position - origin.Position
	return offset.Magnitude > 1 and offset.Magnitude < LOCK_RANGE
		and origin.LookVector:Dot(offset.Unit) > LOCK_DOT
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	local own = ownCraft(player)
	if not own then
		return
	end
	local now = os.clock()
	if action == "Lock" and typeof(value) == "Instance" and value:IsA("Model") then
		if value.Parent == craft and value:GetAttribute("Team") ~= own:GetAttribute("Team")
			and inSight(own, value) then
			local current = locks[player]
			if not current or current.target ~= value then
				locks[player] = { target = value, since = now }
			end
		end
	elseif action == "Fire" then
		local lock = locks[player]
		if not lock or now - lock.since < LOCK_TIME or now < (ready[player] or 0) then
			return
		end
		locks[player] = nil
		if lock.target.Parent ~= craft or not inSight(own, lock.target) then
			return
		end
		ready[player] = now + COOLDOWN
		local pivot = own:GetPivot()
		table.insert(missiles, {
			position = pivot.Position + pivot.LookVector * 20,
			heading = pivot.LookVector,
			target = lock.target,
			born = now,
		})
	elseif action == "Flare" and now >= (flares[own] or 0) + 10 then
		flares[own] = now
		for _, missile in missiles do
			if missile.target == own then
				missile.target = nil
			end
		end
	end
end)

RunService.Heartbeat:Connect(function(dt: number)
	for player, lock in locks do
		local own = ownCraft(player)
		if not own or lock.target.Parent ~= craft or not inSight(own, lock.target) then
			locks[player] = nil
		end
	end
	for index = #missiles, 1, -1 do
		local missile = missiles[index]
		local target = missile.target
		local done = os.clock() - missile.born > LIFE
		if target and target.Parent == craft then
			local offset = target:GetPivot().Position - missile.position
			if offset.Magnitude < 18 + SPEED * dt then
				local health = tonumber(target:GetAttribute("Health")) or 0
				target:SetAttribute("Health", math.max(health - DAMAGE, 0))
				done = true
			elseif offset.Magnitude > 0 then
				local axis = missile.heading:Cross(offset)
				if axis.Magnitude > 1e-4 then
					local turn = math.min(missile.heading:Angle(offset), TURN * dt)
					missile.heading = CFrame.fromAxisAngle(axis.Unit, turn) * missile.heading
				end
			end
		end
		missile.position += missile.heading * SPEED * dt
		if done then
			table.remove(missiles, index)
		end
	end
	local drawn: { Vector3 } = {}
	for _, missile in missiles do
		table.insert(drawn, missile.position)
	end
	workspace:SetAttribute("MissileCount", #drawn)
	remote:FireAllClients("Draw", drawn)
end)

Players.PlayerRemoving:Connect(function(player)
	locks[player], ready[player] = nil, nil
end)

craft.ChildRemoved:Connect(function(model)
	if model:IsA("Model") then
		flares[model] = nil
	end
end)
```

This sends positions every frame for clarity. In a real game use `UnreliableRemoteEvent` at 20 Hz and smooth on the client. Also warn the target, loudly, while a lock is building.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Jet, warship speed | 180 and 30 studs/s |
| Lock time | 2 s |
| Flare recharge | 10 s |
| Plane, destroyer, carrier health | 100, 1500, 4000 |
| Respawn | 8 s for planes, 20 s for large ships |
| Match | 10 to 15 minutes |

## Map and interface

- Islands, cliffs and clouds give cover. Open water and empty sky get dull fast.
- Mark enemies with distance, show lead for guns and give a clear incoming warning.
- Keep a soft boundary that turns players back before it punishes.

## Money

These games sell craft unlocks, double coins or experience, extra heavy weapons and paint. See `references/games.md`. Do not lock an entire role behind Robux, and keep paid craft matched by an earnable counter.

## Common mistakes

- Realistic flight that new players cannot land or turn.
- A plane that can sink a carrier alone.
- Long sails with nothing to do. Spawn closer or add an escort job.
- Client-reported hits on fast targets.

## Test before launch

- Fire without a lock, lock a teammate and spam the remote.
- Fly out of the map, under water and into a carrier.
- Play the pilot role on a phone.

## Related skills

`roblox-vehicles`, `roblox-projectiles`, `roblox-camera`, `roblox-streaming`, `roblox-network-ownership`, `roblox-content-policy`

## Official docs

- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent)
