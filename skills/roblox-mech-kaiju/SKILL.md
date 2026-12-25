---
name: roblox-mech-kaiju
description: Build a giant battle game with piloted mechs, titans or monsters, breakable armor parts, heat management, weighty movement and collapsing scenery. Use for mech arenas, mech against kaiju and giant hunting games.
license: MIT
metadata:
  category: games-action
---

# Mechs, titans and giant monsters

Size is the feature. Slow, heavy steps, a horizon that drops and buildings at knee height tell the player they are huge, or tiny beside something huge. Every system should protect that feeling.

`references/games.md` lists real games with links, prices and thumbnail notes. `references/design.md` covers loadouts, monster design, cameras, destruction and controls.

Design your own machines and creatures. Famous film monsters, robot franchises and anime giants belong to their owners. See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Core loop

1. Choose or assemble a machine or creature.
2. Enter a destructible arena.
3. Fight by targeting parts, managing heat or stamina.
4. Break armor, expose the core, finish.
5. Collect scrap or growth.
6. Change parts and return.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Mech arena | Building a loadout | Part damage and balance |
| Mechs against monsters | Team versus boss | Weak points and roles |
| Giant hunting | Small and agile against huge | Movement to the weak spot |
| Creature growth | Starting tiny and getting vast | Survival and stages |
| One pilot, many survivors | Asymmetric chase | Hiding and sight lines |

## Build order

1. One big rig that walks and turns with weight on a gray city block.
2. One weapon and a second rig with health.
3. Part damage and a part that falls off.
4. Heat.
5. Breakable scenery, done on clients.
6. A monster or a second chassis, then saved parts.

## The key system

A giant is not one health bar. It is a set of parts with their own armor. Losing an arm removes its weapon. Weapons add heat, and overheating locks them.

```luau
-- ServerScriptService/Mechs.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Weapon = { arm: string, damage: number, heat: number, cooldown: number, range: number }
type Mech = { model: Model, parts: { [string]: number }, heat: number, lockedUntil: number, readyAt: { [string]: number } }

local WEAPONS: { [string]: Weapon } = {
	Cannon = { arm = "RightArm", damage = 40, heat = 30, cooldown = 1.5, range = 250 },
	Fist = { arm = "LeftArm", damage = 60, heat = 12, cooldown = 2, range = 18 },
}
local MAX_HEAT, COOL_RATE, LOCK_TIME = 100, 14, 4

local remote = Instance.new("RemoteEvent")
remote.Name = "Mech"
remote.Parent = ReplicatedStorage
local mechs: { [Player]: Mech } = {}

local function publish(mech: Mech)
	mech.model:SetAttribute("Heat", math.floor(mech.heat))
	for name, health in mech.parts do
		mech.model:SetAttribute(name, health)
	end
end

local function damage(victim: Player, name: string, amount: number)
	local mech = mechs[victim]
	local health = mech and mech.parts[name]
	if not mech or not health or health <= 0 then
		return
	end
	mech.parts[name] = math.max(0, health - amount)
	publish(mech)
	if mech.parts[name] == 0 then
		remote:FireAllClients("Broke", mech.model, name)
		if name == "Core" then
			mechs[victim] = nil
			remote:FireAllClients("Destroyed", mech.model)
		end
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, weaponName: unknown, aim: unknown)
	local mech = mechs[player]
	if action ~= "Fire" or not mech or typeof(weaponName) ~= "string" then
		return
	end
	if typeof(aim) ~= "Vector3" or aim ~= aim then
		return
	end
	local weapon = WEAPONS[weaponName]
	local now = os.clock()
	if not weapon or mech.parts[weapon.arm] <= 0 or now < mech.lockedUntil then
		return
	end
	if now < (mech.readyAt[weaponName] or 0) then
		return
	end
	local muzzle = mech.model:FindFirstChild(weapon.arm)
	if not muzzle or not muzzle:IsA("BasePart") then
		return
	end
	local offset = aim - muzzle.Position
	if offset.Magnitude < 0.1 then
		return
	end
	mech.readyAt[weaponName] = now + weapon.cooldown
	mech.heat += weapon.heat
	if mech.heat >= MAX_HEAT then
		mech.heat = MAX_HEAT
		mech.lockedUntil = now + LOCK_TIME
	end
	publish(mech)

	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	local ignore: { Instance } = { mech.model }
	if player.Character then
		table.insert(ignore, player.Character)
	end
	params.FilterDescendantsInstances = ignore
	local result = workspace:Raycast(muzzle.Position, offset.Unit * weapon.range, params)
	remote:FireAllClients("Shot", muzzle, if result then result.Position else muzzle.Position + offset.Unit * weapon.range)
	if not result then
		return
	end
	for victim, other in mechs do
		if victim ~= player and result.Instance:IsDescendantOf(other.model) then
			damage(victim, result.Instance.Name, weapon.damage)
			break
		end
	end
end)

local register = Instance.new("BindableEvent")
register.Name = "RegisterMech"
register.Parent = game:GetService("ServerStorage")
register.Event:Connect(function(player: Player, model: Model)
	local mech: Mech = {
		model = model,
		parts = { Core = 300, LeftArm = 150, RightArm = 150, Legs = 200 },
		heat = 0,
		lockedUntil = 0,
		readyAt = {},
	}
	mechs[player] = mech
	publish(mech)
end)

task.spawn(function()
	while true do
		local step = task.wait(0.2)
		for _, mech in mechs do
			if mech.heat > 0 then
				mech.heat = math.max(0, mech.heat - COOL_RATE * step)
				mech.model:SetAttribute("Heat", math.floor(mech.heat))
			end
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	local mech = mechs[player]
	mechs[player] = nil
	if mech then
		mech.model:Destroy()
	end
end)
```

Each hittable piece of the model must be a part named `Core`, `LeftArm`, `RightArm` or `Legs`. Your spawning script builds the rig and fires `RegisterMech`. Broken legs should slow the walk, and the Fist's short range means the ray only reaches a target at arm's length.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Height | 35 to 60 studs against a 5 stud pedestrian |
| Walk speed | 20 to 28, with slow turning |
| Fight length | 60 to 120 s |
| Overheat lock | 4 s |
| Core health | Twice an arm |
| Server size | 8 to 16 |

## Map and interface

- Keep small objects around: cars, lamps, doors. Without them nothing looks big.
- Draw a simple body diagram showing each part's state.
- Put heat beside the crosshair, since that is where eyes are.
- Leave wide lanes. Giants snag on clutter.

## Money

Games checked here sell special mechs, weapon or ability mastery, scrap and reward multipliers, cosmetics, early access and building destruction in roleplay. A stronger paid chassis ends competitive play, so sell skins, paint, sounds and alternate parts that trade strengths.

## Common mistakes

- Fast, weightless movement that makes a giant feel like a normal character scaled up.
- Server-simulated rubble.
- A camera stuck inside the model.
- Huge rigs made of hundreds of moving parts.
- One weak point strategy that always wins.

## Test before launch

- Fire with a broken arm, while overheated and after destruction.
- Leave mid fight. The rig must disappear.
- Fill a server and watch frame time on a phone.
- Get stuck between buildings on purpose.

## Related skills

`roblox-projectiles`, `roblox-procedural-animation`, `roblox-camera`, `roblox-performance`, `roblox-physics-constraints`, `roblox-cinematic-vfx`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
