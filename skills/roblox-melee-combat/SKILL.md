---
name: roblox-melee-combat
description: Build sword and fist combat with combos, hitboxes, blocking, parry, stun and knockback, judged by the server. Use for battlegrounds, RPG melee or anime fighting games.
license: MIT
metadata:
  category: systems
---

# Melee combat

## Flow

1. Client: on press, play the swing at once for responsiveness, and fire `Attack` with no arguments.
2. Server: check alive, not stunned, cooldown and combo step. Then, at the hit moment, query a hitbox in front of the attacker's own character.
3. Server: apply damage, stun and knockback, then tell clients to show effects.

```luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local attackRemote = ReplicatedStorage.Remotes.Attack :: RemoteEvent
local hitEffect = ReplicatedStorage.Remotes.HitEffect :: RemoteEvent

local COMBO = {
	{ damage = 5, windup = 0.15, recovery = 0.35, push = 8 },
	{ damage = 5, windup = 0.15, recovery = 0.35, push = 8 },
	{ damage = 7, windup = 0.18, recovery = 0.4, push = 12 },
	{ damage = 12, windup = 0.25, recovery = 1.1, push = 55 },
}
local COMBO_RESET = 1.2
local HITBOX = Vector3.new(6, 6, 6)
type State = { step: number, readyAt: number, last: number }
local states: { [Player]: State } = {}

local function targetsInFront(character: Model): { Humanoid }
	local params = OverlapParams.new()
	params.FilterDescendantsInstances = { character }
	local seen, list = {} :: { [Humanoid]: boolean }, {}
	local box = character:GetPivot() * CFrame.new(0, 0, -4)
	for _, part in workspace:GetPartBoundsInBox(box, HITBOX, params) do
		local model = part:FindFirstAncestorOfClass("Model")
		local humanoid = model and model:FindFirstChildOfClass("Humanoid")
		if humanoid and humanoid.Health > 0 and not seen[humanoid] then
			seen[humanoid] = true
			table.insert(list, humanoid)
		end
	end
	return list
end

attackRemote.OnServerEvent:Connect(function(player)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not character or not humanoid or humanoid.Health <= 0 or character:GetAttribute("Stunned") then
		return
	end
	local now = os.clock()
	local state = states[player] or { step = 0, readyAt = 0, last = 0 }
	states[player] = state
	if now < state.readyAt then
		return
	end
	state.step = if now - state.last > COMBO_RESET then 1 else state.step % #COMBO + 1
	local move = COMBO[state.step]
	state.last, state.readyAt = now, now + move.recovery

	task.wait(move.windup)
	if humanoid.Health <= 0 or character:GetAttribute("Stunned") then
		return -- interrupted
	end
	for _, target in targetsInFront(character) do
		local model = target.Parent :: Model
		if model:GetAttribute("Blocking") then
			hitEffect:FireAllClients(model, "Block")
			continue
		end
		target:TakeDamage(move.damage)
		model:SetAttribute("Stunned", true)
		task.delay(0.3, function()
			model:SetAttribute("Stunned", nil)
		end)
		local push = character:GetPivot().LookVector * move.push
		hitEffect:FireAllClients(model, "Hit", push) -- the victim's own client applies the push
	end
end)

Players.PlayerRemoving:Connect(function(player)
	states[player] = nil
end)
```

Overlapping stuns need an end time rather than a true or false value, so a new stun is not cleared by the old timer.

## Feel

- **Hit stop**: slow both animations for 0.05 to 0.1 seconds on contact.
- Hit flash, sound, small camera shake and a spark within one frame of contact.
- The last combo hit launches or knocks down, then gives the victim time to escape.
- Combos need an exit. After 4 or 5 hits, grant brief immunity, so nobody is stuck forever.

## Fairness

- Block should face the attacker (use a dot product), and break after enough hits.
- Parry: only the first 0.15 to 0.25 seconds of a block, and it stuns the attacker.
- With 150 ms ping, players see the past. Make hitboxes slightly generous for the attacker, and windups long enough to react to.
- Teams, safe zones and spawn protection are checked on the server.

## Related skills

`roblox-animation`, `roblox-raycasting`, `roblox-abilities`, `roblox-vfx`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Animation events](https://create.roblox.com/docs/animation/events)
- [Defensive design tactics](https://create.roblox.com/docs/scripting/security/defensive-design)
