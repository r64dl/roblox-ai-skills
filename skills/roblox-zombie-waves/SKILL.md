---
name: roblox-zombie-waves
description: Build a co-op wave shooter with a server wave director, spawn budgets, validated shots, downed teammates and between-wave upgrades. Use for zombie survival, horde arenas or base defense shooting.
license: MIT
metadata:
  category: games-shooter
---

# Zombie and wave shooters

A wave game is a rhythm of pressure and relief. The horde grows until the team is nearly beaten, then a short break lets them spend, repair and argue about what to buy.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Enemy data, economy and controls are in `references/design.md`.

## Core loop

1. A countdown shows the next wave and where enemies will come from.
2. Enemies arrive in groups. The team shoots, repairs and covers each other.
3. The last enemy falls and everyone is paid.
4. A break of 15 to 30 seconds to buy guns, ammo, walls or a door to a new area.
5. Every fifth wave adds a boss or a new enemy type.
6. The run ends when all players are down. Show the wave reached and what it earned.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Arena survival | Huge numbers falling | Performance, hit feedback |
| Base defense | Building the trap that works | Placement, enemy paths |
| Map unlock survival | Opening doors, finding secrets | Level layout, spending choices |
| Moving defense | Protecting a train or truck | Pacing between stops |
| Infection | Players turning on each other | Fair roles, short rounds |

## Build order

1. A flat room, one enemy that walks at you, one gun. Is shooting it satisfying?
2. The wave director with a spawn budget and an alive limit.
3. Downed state and revive, so co-op matters.
4. Money and a buy station between waves.
5. Three enemy roles, then bosses (`roblox-enemy-ai`).
6. Saved unlocks and best wave (`roblox-player-data`).

## The key system

The server owns the wave. It spends a budget on enemy types, keeps only a limited number alive, and pays damage only for shots that pass its own checks. Put an R6 or R15 model named after each enemy in ServerStorage, and spawn parts in a folder.

```luau
-- ServerScriptService/Waves.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")

type Kind = { name: string, cost: number, health: number, reward: number, fromWave: number }

local KINDS: { Kind } = {
	{ name = "Walker", cost = 1, health = 60, reward = 10, fromWave = 1 },
	{ name = "Runner", cost = 2, health = 40, reward = 18, fromWave = 3 },
	{ name = "Brute", cost = 6, health = 350, reward = 60, fromWave = 6 },
}
local ALIVE_CAP, FIRE_GAP, DAMAGE, RANGE = 40, 0.18, 22, 300

local spawns = workspace:WaitForChild("EnemySpawns"):GetChildren()
local enemies = Instance.new("Folder")
enemies.Name = "Enemies"
enemies.Parent = workspace

local shoot = Instance.new("RemoteEvent")
shoot.Name = "Shoot"
shoot.Parent = ReplicatedStorage

local rewardOf: { [Model]: number } = {}
local lastShot: { [Player]: number } = {}
local rng = Random.new()

local function award(player: Player, amount: number)
	player:SetAttribute("Cash", (tonumber(player:GetAttribute("Cash")) or 0) + amount)
end

local function spawnOne(kind: Kind, healthScale: number)
	local template = ServerStorage:FindFirstChild(kind.name)
	local point = spawns[rng:NextInteger(1, #spawns)]
	if not (template and template:IsA("Model") and point:IsA("BasePart")) then
		return
	end
	local model = template:Clone()
	local humanoid = model:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		model:Destroy()
		return
	end
	humanoid.MaxHealth = kind.health * healthScale
	humanoid.Health = humanoid.MaxHealth
	model:PivotTo(point.CFrame + Vector3.yAxis * 3)
	rewardOf[model] = kind.reward
	model.Parent = enemies
	model.Destroying:Connect(function()
		rewardOf[model] = nil
	end)
	humanoid.Died:Once(function()
		task.delay(2, model.Destroy, model)
		model.Parent = workspace -- out of the alive count at once
	end)
end

local function runWave(wave: number)
	local players = #Players:GetPlayers()
	local budget = math.floor((8 + wave * 4) * (0.6 + 0.4 * players))
	local healthScale = 1 + 0.08 * (wave - 1)
	while budget > 0 and #Players:GetPlayers() > 0 do
		if #enemies:GetChildren() < ALIVE_CAP then
			local choices: { Kind } = {}
			for _, kind in KINDS do
				if wave >= kind.fromWave and kind.cost <= budget then
					table.insert(choices, kind)
				end
			end
			local kind = choices[rng:NextInteger(1, #choices)]
			budget -= kind.cost
			spawnOne(kind, healthScale)
		end
		task.wait(0.4)
	end
	while #enemies:GetChildren() > 0 do
		task.wait(1)
	end
end

shoot.OnServerEvent:Connect(function(player: Player, direction: unknown)
	if typeof(direction) ~= "Vector3" or direction ~= direction or math.abs(direction.Magnitude - 1) > 0.01 then
		return
	end
	local character = player.Character
	local head = character and character:FindFirstChild("Head")
	local own = character and character:FindFirstChildOfClass("Humanoid")
	local now = os.clock()
	if not (character and head and head:IsA("BasePart") and own and own.Health > 0) then
		return
	end
	if now - (lastShot[player] or 0) < FIRE_GAP * 0.9 then
		return
	end
	lastShot[player] = now
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { character }
	local hit = workspace:Raycast(head.Position, direction * RANGE, params)
	local model = hit and hit.Instance:FindFirstAncestorOfClass("Model")
	if not model or model.Parent ~= enemies then
		return
	end
	local humanoid = model:FindFirstChildOfClass("Humanoid")
	if humanoid and humanoid.Health > 0 then
		humanoid:TakeDamage(DAMAGE)
		if humanoid.Health <= 0 and rewardOf[model] then
			award(player, rewardOf[model])
			rewardOf[model] = nil
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	lastShot[player] = nil
end)

local wave = 0
while true do
	if #Players:GetPlayers() == 0 then
		wave = 0
		enemies:ClearAllChildren()
		task.wait(1)
		continue
	end
	task.wait(15)
	wave += 1
	workspace:SetAttribute("Wave", wave)
	runWave(wave)
end
```

The sample leaves enemy movement to you. Add ammo and reload on the server too, then follow `roblox-guns-hitscan` for spread and lag.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Wave 1 | 12 to 18 enemies, over in under 60 s |
| Break between waves | 20 s, with a button to skip together |
| Alive at once | 30 to 50 on a mixed server |
| Extra health per wave | 6 to 10 percent |
| Walker speed | 8 to 10 studs/s, below the player's 16 |
| Runner speed | 17 to 19, so it must be shot |
| Bleed-out when down | 30 s, revive takes 4 s |
| First new gun | Affordable after wave 3 |

## Map and interface

- Two or three ways in, and always a way to fall back. One doorway makes waves trivial.
- Light and color the spawn doors so players know where to look.
- Show wave, enemies left, ammo, cash and teammates who are down. Nothing else.
- Mark the last three enemies, so nobody hunts a stuck walker for a minute.

## Money

Games of this type sell starting cash, faster reload, bigger magazines, double experience or money, special weapons, classes and cosmetics. `references/games.md` shows real prices. Power purchases change the team balance, so scale their effect modestly and keep every map beatable without them. Loot crates with chances fall under `roblox-paid-random-items`.

## Common mistakes

- Making later waves only spongier. Add new roles that force movement.
- Spawning enemies in sight, or behind a player with no warning.
- Letting the client report damage.
- Dead players watching for ten minutes. Bring them back at the next break.

## Test before launch

- Run a wave alone and with a full server. Both should feel winnable and tense.
- Leave mid-wave and join mid-wave.
- Push an enemy off the map and check the wave still ends.
- Measure frame rate on a low-end phone at the alive limit.

## Related skills

`roblox-guns-hitscan`, `roblox-enemy-ai`, `roblox-npc-pathfinding`, `roblox-round-system`, `roblox-content-policy`, `roblox-tower-defense`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Performance optimization](https://create.roblox.com/docs/performance-optimization)
