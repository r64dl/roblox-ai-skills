---
name: roblox-enemy-ai
description: Build enemies and NPC behavior with states, target selection, telegraphed attacks and support for large crowds. Use for zombies, guards, bosses, pets that fight, or waves.
license: MIT
metadata:
  category: characters
---

# Enemy ai

## Loop

One server script steps every enemy about 5 to 10 times per second: sense, decide, act. Keep the numbers in data.

```luau
local Players = game:GetService("Players")

type Kind = { sight: number, lose: number, range: number, damage: number, windup: number, cooldown: number }
type Enemy = { model: Model, humanoid: Humanoid, kind: Kind, home: Vector3, state: string, target: Player?, readyAt: number }
local enemies: { [Model]: Enemy } = {}

local function distanceTo(enemy: Enemy, player: Player): number
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not character or not humanoid or humanoid.Health <= 0 then
		return math.huge
	end
	return (character:GetPivot().Position - enemy.model:GetPivot().Position).Magnitude
end

local function nearest(enemy: Enemy): Player?
	local best, bestDistance = nil, enemy.kind.sight
	for _, player in Players:GetPlayers() do
		local distance = distanceTo(enemy, player)
		if distance < bestDistance then
			best, bestDistance = player, distance
		end
	end
	return best
end

local function attack(enemy: Enemy, target: Player)
	enemy.state = "Attack"
	enemy.model:SetAttribute("Telegraph", true) -- clients show the warning
	task.delay(enemy.kind.windup, function()
		enemy.model:SetAttribute("Telegraph", false)
		-- check again: the player may have dodged
		if enemy.humanoid.Health > 0 and distanceTo(enemy, target) <= enemy.kind.range * 1.2 then
			local humanoid = target.Character and target.Character:FindFirstChildOfClass("Humanoid")
			if humanoid then
				humanoid:TakeDamage(enemy.kind.damage)
			end
		end
		enemy.readyAt = os.clock() + enemy.kind.cooldown
		enemy.state = "Chase"
	end)
end

local function step(enemy: Enemy)
	if enemy.state == "Attack" then
		return
	end
	local target = enemy.target
	if target and distanceTo(enemy, target) > enemy.kind.lose then
		target = nil
	end
	target = target or nearest(enemy)
	enemy.target = target
	if not target then
		enemy.state = "Idle"
		enemy.humanoid:MoveTo(enemy.home)
	elseif distanceTo(enemy, target) <= enemy.kind.range then
		if os.clock() >= enemy.readyAt then
			attack(enemy, target)
		end
	else
		enemy.state = "Chase"
		enemy.humanoid:MoveTo((target.Character :: Model):GetPivot().Position)
	end
end

task.spawn(function()
	while true do
		for model, enemy in enemies do
			if enemy.humanoid.Health <= 0 or not model.Parent then
				enemies[model] = nil
			else
				step(enemy)
			end
		end
		task.wait(0.15)
	end
end)
```

Swap `MoveTo` for pathfinding when the map has walls.

## Fair and fun

- Every strong attack needs a warning of 0.4 to 1 second, visible and audible.
- `lose` must be larger than `sight`, or enemies flicker between states.
- Leash enemies to a home area, and heal them when they return.
- A boss needs 3 to 5 distinct attacks, a rest window, and a change at half health.

## Many enemies

Humanoids are heavy. Past roughly 50 to 100, use simple anchored models driven by data on the server, with clients drawing and animating them. Turn off unused Humanoid states, and update distant enemies less often.

## Related skills

`roblox-npc-pathfinding`, `roblox-oop-patterns`, `roblox-melee-combat`, `roblox-performance`, `roblox-creature-design`

## Official docs

- [Pathfinding](https://create.roblox.com/docs/characters/pathfinding)
- [Start learning with tutorials](https://create.roblox.com/docs/tutorials)
