---
name: roblox-dont-touch-horror-obby
description: Build a do-not-do-that horror obby where one rule, such as no splashing or no noise, wakes a monster. Covers noise meters, fair hazards, co-op rescue and mild scares. Use for stay-quiet, stay-dry or keep-moving games.
license: MIT
metadata:
  category: games-obby
---

# Do not make a mistake horror obbies

The title is the rule: do not splash, do not speak, do not stop. The player understands the game before joining, and every mistake is followed by something awful and a bit funny. Tension comes from knowing exactly what not to do.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Variants, content and accessibility are in `references/design.md`.

## Core loop

1. Learn the rule in a safe first room.
2. Cross a space that tempts you to break it.
3. See the meter climb and hear the monster react.
4. Recover by waiting, hiding or throwing a distraction.
5. Reach a door, save, and face the next room.

## Pick a version

| Version | The rule | Must be excellent |
| --- | --- | --- |
| Stay dry | Never touch water | Jump feel over narrow ledges |
| Stay quiet | Do not make noise | A meter players trust |
| Keep moving | Never stop or slow | Steering and route choices |
| Do not be seen | Move only while unwatched | Clear gaze signals |
| Do not touch | Avoid marked objects | Readable markings |

One rule is the whole game. Add new ways to be tempted, not new rules. Make your own monster and do not copy creatures from other games, films or web series ([IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)).

## Build order

1. The rule, the meter and a block that rushes you. Is breaking it tense?
2. Ten rooms with checkpoints (`roblox-obby`).
3. Monster model, approach sounds and a short catch.
4. Co-op: rescue and distraction items.
5. Saved progress and badges (`roblox-player-data`).
6. A second area with a new temptation.

## The key system

The server measures noise from what it can see of the character: speed, landing and water. The client is never asked how loud it was. A full meter sends the monster to that player, who has a moment to reach dry, still safety.

Add invisible non-colliding parts to `workspace.Water`, and solid safe platforms to `workspace.Safe`.

```luau
-- ServerScriptService/Noise.server.luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

type State = { noise: number, falling: boolean, alarmAt: number?, graceUntil: number, checkpoint: CFrame }

local QUIET_SPEED, WARNING_TIME = 9, 2
local states: { [Player]: State } = {}

local params = OverlapParams.new()
params.FilterType = Enum.RaycastFilterType.Include
params.FilterDescendantsInstances = { workspace:WaitForChild("Water") }

local ray = RaycastParams.new()
ray.FilterType = Enum.RaycastFilterType.Include
ray.FilterDescendantsInstances = { workspace:WaitForChild("Safe") }

local function inWater(root: BasePart): boolean
	return #workspace:GetPartBoundsInBox(root.CFrame - Vector3.new(0, 2, 0), Vector3.new(2, 3, 2), params) > 0
end

local function onSafe(root: BasePart): boolean
	return workspace:Raycast(root.Position, Vector3.new(0, -6, 0), ray) ~= nil
end

local function caught(player: Player, state: State, root: BasePart)
	root.AssemblyLinearVelocity = Vector3.zero
	root.CFrame = state.checkpoint
	state.noise, state.alarmAt, state.graceUntil = 0, nil, os.clock() + 3
	player:SetAttribute("Caught", (tonumber(player:GetAttribute("Caught")) or 0) + 1)
end

local function step(player: Player, dt: number)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not root or not root:IsA("BasePart") or not humanoid or humanoid.Health <= 0 then
		return
	end
	local now = os.clock()
	local state = states[player]
	if not state then
		state = { noise = 0, falling = false, graceUntil = now + 4, checkpoint = root.CFrame }
		states[player] = state
	end
	if now < state.graceUntil then
		return
	end
	local velocity = root.AssemblyLinearVelocity
	local speed = Vector3.new(velocity.X, 0, velocity.Z).Magnitude
	local landed = state.falling and math.abs(velocity.Y) < 2
	state.falling = velocity.Y < -20 or (state.falling and not landed)
	local wet = inWater(root)

	local change = if speed > QUIET_SPEED then (speed - QUIET_SPEED) * 3 else -18
	change *= dt
	if landed then
		change += 30
	end
	if wet then
		change += 80 * dt
	end
	state.noise = math.clamp(state.noise + change, 0, 100)
	player:SetAttribute("Noise", math.floor(state.noise))

	local alarmAt = state.alarmAt
	if not alarmAt then
		if state.noise >= 100 then
			state.alarmAt = now + WARNING_TIME
			player:SetAttribute("Hunted", true)
		end
	elseif now >= alarmAt then
		player:SetAttribute("Hunted", false)
		if wet or speed > QUIET_SPEED or not onSafe(root) then
			caught(player, state, root)
		else
			state.noise, state.alarmAt, state.graceUntil = 40, nil, now + 1
		end
	end
end

for _, gate in workspace:WaitForChild("Checkpoints"):GetChildren() do
	if gate:IsA("BasePart") then
		gate.Touched:Connect(function(hit)
			local player = Players:GetPlayerFromCharacter(hit.Parent :: Model)
			local state = player and states[player]
			if state then
				state.checkpoint = gate.CFrame + Vector3.new(0, 4, 0)
			end
		end)
	end
end

RunService.Heartbeat:Connect(function(dt)
	for _, player in Players:GetPlayers() do
		step(player, dt)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	states[player] = nil
end)
```

Movement is client-owned, so a cheater can fake being still. That only spoils their own scares. Protect badges and boards with gate order and minimum times (`roblox-anti-cheat`).

## Starting numbers

Starting points to test.

| Thing | Start with |
| --- | --- |
| Safe walking speed | 9 studs/s or less |
| Sprint to full meter | About 3 s |
| Warning before a catch | 2 s |
| Meter drain while still | 100 in about 6 s |
| Rooms at launch | 20 to 30 |
| Scare frequency | One strong moment per 2 to 3 minutes |

## Map and interface

- One meter, large and near the character, that shakes near full.
- Draw the monster's approach in the world: ripples, lights going out.
- Safe platforms share one material and color.
- Offer a shortcut that is faster and louder, so risk is a choice.
- Keep it dim but readable on a phone in daylight.

## Money

Common sales are extra tool slots, ropes and distraction items, double rewards, revives and monster roles. Some listings in `references/games.md` sell far stronger things. Prefer upgrades that add options and never skip the rule. A revive is a developer product (`roblox-developer-products`). Random rewards need shown odds (`roblox-paid-random-items`).

## Common mistakes

- A meter that fills for reasons the player cannot see.
- Instant death with no warning.
- Noise from one player punishing everyone with no way to respond.
- Constant loud audio, which removes tension.
- Gore or cruelty. Fear works without it (`roblox-content-policy`).

## Test before launch

- Stand still in every safe spot for two minutes.
- Sprint, jump and fall in water. Each should move the meter as expected.
- Test with 250 ms delay: warnings must arrive in time.
- Play muted, then with no meter color.
- Have two friends try to rescue and to sabotage.

## Related skills

`roblox-horror`, `roblox-obby`, `roblox-audio`, `roblox-lighting`, `roblox-content-policy`, `roblox-teamwork-obby`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
