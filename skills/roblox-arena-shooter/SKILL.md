---
name: roblox-arena-shooter
description: Build a fast arena or duel first person shooter with safe spawn picking, spawn protection, kill and assist credit, movement, small maps, ranks and fair weapons. Use for free for all, team deathmatch or 1v1 duels.
license: MIT
metadata:
  category: games-shooter
---

# Arena and duel shooters

An arena shooter is judged in the first ten seconds: does moving feel good, does a hit feel solid and did that death feel fair? Matches are short, rematches are instant and skill shows.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Weapons, maps and matchmaking are in `references/design.md`. Hit detection is in `roblox-guns-hitscan` and the view model in `roblox-fps-viewmodel`.

## Core loop

1. Queue or drop into a match.
2. Spawn already armed, facing action.
3. Move, aim, trade shots.
4. Die and return within 3 seconds, or wait for the duel round.
5. See score, streak and what beat you.
6. Earn level, skins and rank.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Free for all | Constant fights | Spawns |
| Team deathmatch | Low pressure | Team color, balance |
| Duels, 1v1 to 5v5 | Proof of skill | Fairness, rematch |
| Single weapon arena | Easy to learn | That weapon's feel |
| Movement shooter | Speed and style | Slide, wall run, maps |

## Build order

1. Gray box map, one weapon, two testers. Is strafing and hitting fun?
2. Server hit checks (`roblox-guns-hitscan`, `roblox-server-authority`).
3. Spawning, score and round end (`roblox-round-system`).
4. Feedback: hit marker, sound, kill line.
5. A second weapon with a different range.
6. Ranks and skins (`roblox-leaderboards`, `roblox-player-data`).

## The key system

Good spawning prevents most complaints. Score every spawn point by distance to enemies and whether any enemy can see it, pick among the best, protect the new arrival briefly and credit damage for kills and assists. Your weapon code calls `Damage`.

```luau
-- ServerScriptService/ArenaLife.server.luau
local Players = game:GetService("Players")
local ServerStorage = game:GetService("ServerStorage")

type Hit = { amount: number, at: number }

local PROTECT, ASSIST_WINDOW = 2, 6

local spawns = workspace:WaitForChild("ArenaSpawns")
local hits: { [Player]: { [Player]: Hit } } = {}
local rng = Random.new()

local function enemies(of: Player): { BasePart }
	local list: { BasePart } = {}
	for _, other in Players:GetPlayers() do
		local character = other.Character
		local head = character and character:FindFirstChild("Head")
		if other ~= of and (of.Neutral or other.Team ~= of.Team) and head and head:IsA("BasePart") then
			table.insert(list, head)
		end
	end
	return list
end

local function rate(point: BasePart, threats: { BasePart }): number
	local eye = point.Position + Vector3.new(0, 5, 0)
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = { workspace:WaitForChild("ArenaWalls") }
	local nearest, seen = 200, false
	for _, head in threats do
		local toward = head.Position - eye
		nearest = math.min(nearest, toward.Magnitude)
		if not workspace:Raycast(eye, toward, params) then
			seen = true
		end
	end
	return nearest - (if seen then 150 else 0) + rng:NextNumber(0, 15)
end

local function place(player: Player, character: Model)
	local threats = enemies(player)
	local best: BasePart? = nil
	local bestScore = -math.huge
	for _, point in spawns:GetChildren() do
		if point:IsA("BasePart") then
			local value = rate(point, threats)
			if value > bestScore then
				best, bestScore = point, value
			end
		end
	end
	if best then
		character:PivotTo(best.CFrame + Vector3.new(0, 4, 0))
	end
	local shield = Instance.new("ForceField")
	shield.Parent = character
	task.delay(PROTECT, function()
		shield:Destroy()
	end)
end

local function damage(attacker: Player, victim: Player, amount: number)
	local character = victim.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not character or not humanoid or humanoid.Health <= 0 or amount ~= amount or amount <= 0 then
		return
	end
	if character:FindFirstChildOfClass("ForceField") then
		return
	end
	local record: { [Player]: Hit } = hits[victim] or {}
	hits[victim] = record
	local entry: Hit = record[attacker] or { amount = 0, at = 0 }
	entry.amount += math.min(amount, humanoid.Health)
	entry.at = os.clock()
	record[attacker] = entry
	humanoid:TakeDamage(amount)
	if humanoid.Health > 0 then
		return
	end
	for helper, info in record do
		local fresh = os.clock() - info.at <= ASSIST_WINDOW
		if helper.Parent == Players and fresh and (helper == attacker or info.amount >= 30) then
			local key = if helper == attacker then "Kills" else "Assists"
			helper:SetAttribute(key, (tonumber(helper:GetAttribute(key)) or 0) + 1)
		end
	end
	hits[victim] = nil
end

local api = Instance.new("BindableEvent")
api.Name = "Damage"
api.Parent = ServerStorage
api.Event:Connect(damage)

local function watch(player: Player)
	player.CharacterAdded:Connect(function(character)
		hits[player] = nil
		task.defer(place, player, character)
	end)
end
Players.PlayerAdded:Connect(watch)
for _, player in Players:GetPlayers() do
	watch(player)
end

Players.PlayerRemoving:Connect(function(player)
	hits[player] = nil
	for _, record in hits do
		record[player] = nil
	end
end)
```

End protection early when the protected player fires. Friendly fire checks belong in the weapon code before it calls `Damage`.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Health | 100 |
| Time to defeat | 0.4 to 1 second of accurate fire |
| Respawn | 2 to 3 seconds |
| Spawn points | At least twice the player count |
| Duel | First to 5 rounds |
| Match | 5 to 8 minutes |

## Map and interface

- Three lanes with side links, and no spot that sees every spawn.
- Keep walls plain and bright so players stand out.
- Show health, ammo, score and a kill line. Nothing covers the crosshair.

## Money

Listed games sell weapon and skin bundles, extra experience and money, map vote weight, loadout slots and VIP. Skins are the safe choice. Selling stronger guns or health in ranked play drives players away. Random skin crates must follow `roblox-paid-random-items`.

## Common mistakes

- Spawning in an enemy's sights.
- Trusting the client to report damage.
- Twenty weapons that play alike.
- Aim settings missing on touch.

## Test before launch

- Fire remotes faster than the weapon allows, and through walls.
- Play at 200 ms delay.
- Leave mid fight and check scores.
- Give a new player five minutes against veterans. Did they land anything?

## Related skills

`roblox-guns-hitscan`, `roblox-fps-viewmodel`, `roblox-movement-abilities`, `roblox-round-system`, `roblox-anti-cheat`, `roblox-teleport-matchmaking`, `roblox-content-policy`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Matchmaking](https://create.roblox.com/docs/matchmaking)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
