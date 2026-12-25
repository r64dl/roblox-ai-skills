---
name: roblox-battle-royale
description: Build a battle royale with a lobby, drop, floor loot, a server-run shrinking zone, spectating, squads and placements. Use for last one standing shooters, building royales or small arena royales.
license: MIT
metadata:
  category: games-shooter
---

# Battle royale

Everyone starts with nothing on a big map that keeps getting smaller. Each match tells its own story: where you landed, what you found and how long you lasted.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Loot, squads and matchmaking are in `references/design.md`.

## Core loop

1. Wait briefly in a warm up area.
2. Drop and choose where to land.
3. Loot weapons and healing.
4. Move inside the next circle and fight.
5. Win or spectate.
6. Get a placement reward and queue again.

On Roblox, aim for matches of 6 to 12 minutes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Classic drop | Tension and survival | Loot spread, zone pacing |
| Build and shoot | Outplaying with structures | Fast, lag tolerant building |
| Small quick royale | Constant action | Short matches, instant requeue |
| Respawns until late | Forgiveness | A clear final cutoff |
| Movement royale | Speed | Traversal |

## Build order

1. A small island, one gun, eight testers and a circle. Is the last minute tense?
2. Floor loot (`roblox-loot-tables`) and healing.
3. Match states and spectating (`roblox-round-system`).
4. The drop.
5. Squads and reserved servers (`roblox-teleport-matchmaking`).
6. Stats and cosmetics (`roblox-player-data`).

## The key system

The zone is a circle that waits, then shrinks to a smaller circle that lies fully inside it. The server computes it from time, publishes it as attributes and damages anyone outside. Height is ignored.

```luau
-- ServerScriptService/Zone.server.luau
local Players = game:GetService("Players")

type Phase = { wait: number, shrink: number, radius: number, damage: number }

local PHASES: { Phase } = {
	{ wait = 60, shrink = 45, radius = 450, damage = 2 },
	{ wait = 45, shrink = 35, radius = 250, damage = 4 },
	{ wait = 40, shrink = 30, radius = 110, damage = 7 },
	{ wait = 30, shrink = 25, radius = 30, damage = 10 },
	{ wait = 20, shrink = 30, radius = 0, damage = 15 },
}

local rng = Random.new()
local match = 0

local function publish(center: Vector3, radius: number, nextCenter: Vector3, nextRadius: number)
	workspace:SetAttribute("ZoneCenter", center)
	workspace:SetAttribute("ZoneRadius", radius)
	workspace:SetAttribute("NextCenter", nextCenter)
	workspace:SetAttribute("NextRadius", nextRadius)
end

local function inside(center: Vector3, radius: number, nextRadius: number): Vector3
	local angle = rng:NextNumber(0, math.pi * 2)
	local reach = math.sqrt(rng:NextNumber()) * math.max(radius - nextRadius, 0)
	return center + Vector3.new(math.cos(angle) * reach, 0, math.sin(angle) * reach)
end

local function hurt(center: Vector3, radius: number, amount: number)
	for _, player in Players:GetPlayers() do
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if not player:GetAttribute("InMatch") or not root or not root:IsA("BasePart") or not humanoid then
			continue
		end
		local offset = root.Position - center
		if Vector2.new(offset.X, offset.Z).Magnitude > radius and humanoid.Health > 0 then
			humanoid:TakeDamage(amount)
		end
	end
end

local function run(id: number, startCenter: Vector3, startRadius: number)
	local center, radius = startCenter, startRadius
	for _, phase in PHASES do
		local target = inside(center, radius, phase.radius)
		publish(center, radius, target, phase.radius)
		local elapsed = 0
		while elapsed < phase.wait + phase.shrink do
			elapsed += task.wait(1)
			if id ~= match then
				return
			end
			local alpha = math.clamp((elapsed - phase.wait) / phase.shrink, 0, 1)
			local nowCenter = center:Lerp(target, alpha)
			local nowRadius = radius + (phase.radius - radius) * alpha
			publish(nowCenter, nowRadius, target, phase.radius)
			hurt(nowCenter, nowRadius, phase.damage)
		end
		center, radius = target, phase.radius
	end
	while id == match do
		task.wait(1)
		hurt(center, radius, PHASES[#PHASES].damage)
	end
end

workspace:GetAttributeChangedSignal("MatchRunning"):Connect(function()
	match += 1
	if workspace:GetAttribute("MatchRunning") then
		task.spawn(run, match, Vector3.zero, 700)
	end
end)
```

`TakeDamage` respects force fields, so remove spawn protection before the match starts. Clients tween the wall between updates. The `match` number stops an old zone from running into the next round.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Players | 16 to 40 before you try more |
| Map | Crossable in 60 to 90 seconds |
| First weapon | Within 10 seconds of landing |
| Whole zone | About 6 minutes |
| Warm up | 20 to 45 seconds |

## Map and interface

- Name places with landmarks visible from the drop.
- Show circle, next circle, timer and players left.
- Add an arrow to safety when outside, with a sound.

## Money

Listed games sell gliders, outfits, loadout slots, VIP, experience boosts and, in some, health, jumps or strong weapons. The last group breaks a match that should be fair. Sell looks. Crates must follow `roblox-paid-random-items`.

## Common mistakes

- A giant map with a small server, so nobody meets.
- Long waits after early defeat.
- Loot luck that decides the winner.
- Damage that ignores force fields or heals by accident.

## Test before launch

- Run a match with 1 and 2 players and confirm it ends.
- Leave during the drop and at the end.
- Start a new match during an old one.
- Check memory after ten matches.

## Related skills

`roblox-round-system`, `roblox-loot-tables`, `roblox-inventory`, `roblox-guns-hitscan`, `roblox-teleport-matchmaking`, `roblox-streaming`, `roblox-content-policy`

## Official docs

- [Streaming](https://create.roblox.com/docs/workspace/streaming)
- [Matchmaking](https://create.roblox.com/docs/matchmaking)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
