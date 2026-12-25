---
name: roblox-sniper
description: Build a sniper game with scoped aiming, server-simulated bullets with travel time and drop, breath control, headshots, counterplay, contracts and duels. Use for sniper arenas, sniper versus runners or find the target games.
license: MIT
metadata:
  category: games-shooter
---

# Sniper games

A sniper game is about one shot and the patience before it. The thrill is reading distance and movement, and the fairness comes from the target having something to do about it.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Scopes, maps and contract modes are in `references/design.md`.

## Core loop

1. Find a position.
2. Scan and pick a target.
3. Steady, lead and fire.
4. See the result: tracer, hit mark or near miss.
5. Reload and move before someone answers.
6. Earn coins or rank and change rifle looks.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Scoped duels | Reflex and nerve | Aim feel, instant rematch |
| One sniper, many runners | Asymmetry | Cover spacing, role swap |
| Find the target | Observation | Crowd behavior, clues |
| Long range collecting | Distance as progress | Upgrades, targets |
| Movement sniping | Trick shots | Grapple or slide feel |

## Build order

1. A range with targets at three distances. Is one hit satisfying?
2. Server bullets with travel time.
3. A two player duel map with cover.
4. Glint, tracers and hit sounds.
5. Rifles with trade-offs (`roblox-inventory`).
6. Ranks and saves (`roblox-leaderboards`, `roblox-player-data`).

## The key system

The client sends only a direction. The server chooses the origin, limits fire rate and flies the bullet in short raycast steps with gravity, so travel time and drop are the same for everyone and nobody can report a hit.

```luau
-- ServerScriptService/Ballistics.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Players = game:GetService("Players")

type Bullet = { owner: Player, position: Vector3, velocity: Vector3, age: number, params: RaycastParams }

local SPEED, DROP, LIFE, COOLDOWN = 900, 60, 2, 1.4
local BODY, HEAD = 70, 150

local remote = Instance.new("RemoteEvent")
remote.Name = "SniperShot"
remote.Parent = ReplicatedStorage

local bullets: { Bullet } = {}
local lastShot: { [Player]: number } = {}

remote.OnServerEvent:Connect(function(player: Player, direction: unknown)
	if typeof(direction) ~= "Vector3" or direction ~= direction then
		return
	end
	if direction.Magnitude < 0.9 or direction.Magnitude > 1.1 then
		return
	end
	local now = os.clock()
	if now - (lastShot[player] or -10) < COOLDOWN then
		return
	end
	local character = player.Character
	local head = character and character:FindFirstChild("Head")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not character or not head or not head:IsA("BasePart") or not humanoid or humanoid.Health <= 0 then
		return
	end
	lastShot[player] = now
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { character }
	local velocity = direction.Unit * SPEED
	table.insert(bullets, { owner = player, position = head.Position, velocity = velocity, age = 0, params = params })
	remote:FireAllClients(player, head.Position, velocity)
end)

local function hit(bullet: Bullet, part: BasePart)
	local model = part:FindFirstAncestorOfClass("Model")
	local humanoid = model and model:FindFirstChildOfClass("Humanoid")
	if not model or not humanoid or humanoid.Health <= 0 or model:FindFirstChildOfClass("ForceField") then
		return
	end
	local victim = Players:GetPlayerFromCharacter(model)
	if victim and not bullet.owner.Neutral and victim.Team == bullet.owner.Team then
		return
	end
	local damage = if part.Name == "Head" then HEAD else BODY
	humanoid:TakeDamage(damage)
	remote:FireClient(bullet.owner, "Hit", part.Name == "Head")
end

RunService.Heartbeat:Connect(function(delta)
	for index = #bullets, 1, -1 do
		local bullet = bullets[index]
		local velocity = bullet.velocity - Vector3.new(0, DROP * delta, 0)
		local step = (bullet.velocity + velocity) / 2 * delta
		local result = workspace:Raycast(bullet.position, step, bullet.params)
		bullet.position += step
		bullet.velocity = velocity
		bullet.age += delta
		if result and result.Instance:IsA("BasePart") then
			hit(bullet, result.Instance)
		end
		if result or bullet.age > LIFE then
			table.remove(bullets, index)
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	lastShot[player] = nil
end)
```

The remote carries both shot effects and hit notices, so branch on the first value. Clients draw the tracer with the same speed and drop. The head position lags on the server, so test with delay and keep targets readable. Hats can block a ray, so put accessories in the filter or set their `CanQuery` off.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Muzzle speed | 900 studs per second |
| Drop | 60 studs per second squared, gentle |
| Shot cooldown | 1.4 s |
| Body and head | 70 and 150 of 100 health |
| Scope in | 0.25 to 0.4 s |
| Longest sightline | 250 to 350 studs |

## Map and interface

- Give every high perch two routes up and at least one angle that sees it.
- Break long lanes with moving or partial cover.
- A scope shows a clean reticle with drop marks, and nothing else.

## Money

Listed games sell VIP, named rifle unlocks, double coins, luck and range boosts. Rifle skins suit this type because the gun fills the screen. In ranked play, sell looks only.

## Common mistakes

- No warning for the target. Add glint, a tracer and a loud report.
- One hit anywhere from any distance with no reload.
- Spawns visible from perches.
- A scope that is impossible on touch.

## Test before launch

- Send a zero vector, a huge vector and 50 shots a second.
- Shoot through thin walls and around corners.
- Die with a bullet in flight and leave with one in flight.
- Aim for two minutes on a phone.

## Related skills

`roblox-projectiles`, `roblox-guns-hitscan`, `roblox-fps-viewmodel`, `roblox-arena-shooter`, `roblox-anti-cheat`, `roblox-content-policy`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Input](https://create.roblox.com/docs/input)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
