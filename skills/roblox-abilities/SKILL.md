---
name: roblox-abilities
description: Build a data-driven ability and status effect system with cooldowns, mana, buffs, stacking and combos. Use for magic, powers, classes, devil fruits or hero games.
license: MIT
metadata:
  category: systems
---

# Abilities

Each ability is one module with data and server and client functions. One controller handles checks for all of them, so adding a power means adding one file.

```luau
-- ServerScriptService/AbilityService
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local cast = ReplicatedStorage.Remotes.Cast :: RemoteEvent
local castEffect = ReplicatedStorage.Remotes.CastEffect :: RemoteEvent

type Ability = {
	cooldown: number,
	mana: number,
	maxRange: number,
	run: (player: Player, character: Model, aim: Vector3) -> (),
}

local abilities: { [string]: Ability } = {
	Blink = {
		cooldown = 6,
		mana = 20,
		maxRange = 40,
		run = function(_, character, aim)
			local pivot = character:GetPivot()
			local flat = (aim - pivot.Position) * Vector3.new(1, 0, 1)
			if flat.Magnitude > 1 then
				character:PivotTo(CFrame.lookAt(pivot.Position + flat, pivot.Position + flat * 2))
			end
		end,
	},
}
local cooldowns: { [Player]: { [string]: number } } = {}

cast.OnServerEvent:Connect(function(player, name: unknown, aim: unknown)
	if typeof(name) ~= "string" or typeof(aim) ~= "Vector3" or aim ~= aim then
		return
	end
	local ability = abilities[name]
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not ability or not character or not humanoid or humanoid.Health <= 0 then
		return
	end
	-- also check here that the player owns this ability
	local now = workspace:GetServerTimeNow()
	local mine = cooldowns[player] or {}
	cooldowns[player] = mine
	local mana = player:GetAttribute("Mana")
	if now < (mine[name] or 0) or typeof(mana) ~= "number" or mana < ability.mana then
		return
	end
	local origin = character:GetPivot().Position
	local offset = aim - origin
	if offset.Magnitude > ability.maxRange then
		aim = origin + offset.Unit * ability.maxRange
	end
	mine[name] = now + ability.cooldown
	player:SetAttribute("Mana", mana - ability.mana)
	player:SetAttribute(`Cooldown_{name}`, mine[name]) -- the client draws the timer from this
	ability.run(player, character, aim)
	castEffect:FireAllClients(name, character, aim)
end)

Players.PlayerRemoving:Connect(function(player)
	cooldowns[player] = nil
end)
```

For Blink, also raycast toward the target, so players cannot pass through walls.

## Status effects

Store per character: `effects[id] = { endsAt, stacks, source }`. One loop ticks them all. Decide a stacking rule for each effect: refresh the time, add stacks up to a limit, or keep the strongest.

Compute stats from a base plus modifiers every time something changes: `(base + flat) * (1 + percent)`. Never do `WalkSpeed *= 1.5` and later divide. It drifts and breaks when two effects overlap.

## Design

- Each ability should have a clear counter: dodge, block, range or interrupt.
- Give a kit different jobs: poke, move, control, finish.
- Show cooldowns with a radial wipe and a ready flash. Allow input 0.15 seconds early.

## Related skills

`roblox-melee-combat`, `roblox-vfx`, `roblox-secure-remotes`, `roblox-oop-patterns`

## Official docs

- [Properties and attributes](https://create.roblox.com/docs/scripting/attributes)
- [Reuse code](https://create.roblox.com/docs/scripting/module)
