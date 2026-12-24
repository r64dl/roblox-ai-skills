---
name: roblox-guns-hitscan
description: Build guns with server-checked hits, ammo, reloading, spread, recoil and fair lag handling. Use for FPS or TPS weapons that hit instantly.
license: MIT
metadata:
  category: systems
---

# Guns hitscan

Decide first: for a serious competitive shooter, consider the server authority model. Otherwise use the pattern here.

## Split of work

- **Client**: input, recoil, muzzle flash and tracer at once, plus its own raycast. It sends origin, direction and what it thinks it hit.
- **Server**: owns ammo, fire rate and damage. It checks that the claim is possible.

```luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local fire = ReplicatedStorage.Remotes.Fire :: RemoteEvent
local showShot = ReplicatedStorage.Remotes.ShowShot :: UnreliableRemoteEvent

local GUN = { damage = 22, headshot = 1.8, interval = 0.1, range = 400, magazine = 30 }
type Weapon = { ammo: number, nextShot: number }
local weapons: { [Player]: Weapon } = {}

local function finite(vector: Vector3): boolean
	local sum = vector.X + vector.Y + vector.Z
	return sum == sum and math.abs(sum) < math.huge
end

fire.OnServerEvent:Connect(function(player, origin: unknown, direction: unknown, claimed: unknown)
	if typeof(origin) ~= "Vector3" or typeof(direction) ~= "Vector3" then
		return
	end
	if not finite(origin) or not finite(direction) or direction.Magnitude < 0.01 then
		return
	end
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local weapon = weapons[player]
	if not character or not humanoid or humanoid.Health <= 0 or not weapon or weapon.ammo <= 0 then
		return
	end
	local now = os.clock()
	if now < weapon.nextShot - 0.03 then -- small allowance for jitter
		return
	end
	weapon.nextShot = math.max(weapon.nextShot, now - 0.03) + GUN.interval
	weapon.ammo -= 1

	local head = character:FindFirstChild("Head") :: BasePart?
	if not head or (origin - head.Position).Magnitude > 10 then
		return -- shooting from somewhere else
	end

	local unit = direction.Unit
	showShot:FireAllClients(player, origin, unit)
	if typeof(claimed) ~= "Instance" or not claimed:IsA("BasePart") then
		return
	end
	local model = claimed:FindFirstAncestorOfClass("Model")
	local target = model and model:FindFirstChildOfClass("Humanoid")
	if not model or not target or model == character then
		return
	end
	local toTarget = claimed.Position - origin
	if toTarget.Magnitude > GUN.range then
		return
	end
	-- how far from the shot line is the target on the server? Allow for latency.
	local offLine = (toTarget - unit * toTarget:Dot(unit)).Magnitude
	if toTarget:Dot(unit) < 0 or offLine > 6 then
		return
	end
	-- walls: only the map blocks the shot
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = { workspace.Map }
	if workspace:Raycast(origin, toTarget, params) then
		return
	end
	local isHead = claimed.Name == "Head"
	target:TakeDamage(GUN.damage * (if isHead then GUN.headshot else 1))
end)

Players.PlayerAdded:Connect(function(player)
	weapons[player] = { ammo = GUN.magazine, nextShot = 0 }
end)
Players.PlayerRemoving:Connect(function(player)
	weapons[player] = nil
end)
```

## Reload

The client asks, and the server waits the reload time and then sets ammo. Block firing with a `reloading` flag on the server, and cancel it when the weapon changes or the player dies.

## Spread and recoil

Generate spread from a seed the server also knows, or let the server cap it. Recoil is a camera kick on the client only, following a pattern players can learn.

## Balance

Time to kill is the number to tune: 0.3 to 0.5 seconds is tactical, 0.8 to 1.5 is arcade. Players need a hit marker, a direction indicator for damage, and spawn protection.

## Related skills

`roblox-fps-viewmodel`, `roblox-projectiles`, `roblox-secure-remotes`, `roblox-server-authority`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Security and cheat mitigation tactics](https://create.roblox.com/docs/scripting/security/security-tactics)
- [Server authority model](https://create.roblox.com/docs/projects/server-authority)
