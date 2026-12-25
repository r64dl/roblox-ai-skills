---
name: roblox-tower-defense
description: Build tower defense with paths, waves, targeting, upgrades and hundreds of enemies without lag. Use for tower defense or lane defense games.
license: MIT
metadata:
  category: genres
---

# Tower defense

## Enemies are numbers

Do not give enemies Humanoids or physics. The server stores distance travelled and health. Each client computes positions along the same path and moves the models.

```luau
--!strict
type Path = { points: { Vector3 }, lengths: { number }, total: number }
type Enemy = { id: number, distance: number, speed: number, health: number }

local function buildPath(points: { Vector3 }): Path
	local lengths, total = {}, 0
	for index = 1, #points - 1 do
		local length = (points[index + 1] - points[index]).Magnitude
		table.insert(lengths, length)
		total += length
	end
	return { points = points, lengths = lengths, total = total }
end

local function positionAt(path: Path, distance: number): Vector3
	local remaining = math.clamp(distance, 0, path.total)
	for index, length in path.lengths do
		if remaining <= length then
			return path.points[index]:Lerp(path.points[index + 1], if length > 0 then remaining / length else 0)
		end
		remaining -= length
	end
	return path.points[#path.points]
end

type Tower = { position: Vector3, range: number, damage: number, interval: number, nextShot: number, mode: string }

local function pickTarget(tower: Tower, enemies: { Enemy }, path: Path): Enemy?
	local best: Enemy?, bestScore = nil, -math.huge
	for _, enemy in enemies do
		local offset = positionAt(path, enemy.distance) - tower.position
		if Vector3.new(offset.X, 0, offset.Z).Magnitude <= tower.range then
			local score = if tower.mode == "Strong"
				then enemy.health
				elseif tower.mode == "Last" then -enemy.distance
				else enemy.distance -- "First" is closest to the exit
			if score > bestScore then
				best, bestScore = enemy, score
			end
		end
	end
	return best
end

print(buildPath, pickTarget)
```

- Step the server 10 to 20 times per second. Send spawns, deaths, speed changes and a correction every second or so. Never send positions every frame.
- Use a shared start time (`workspace:GetServerTimeNow()`) and speed, so clients can compute exact positions.
- Health bars only for damaged enemies near the camera.

## Waves as data

`{ enemy = "Runner", count = 12, gap = 0.6, delay = 4 }`. Budget each wave: total health should grow slightly faster than the damage a sensible player can afford.

## Towers need jobs

Single target, splash, slow, support, income, anti-air. Each needs a weakness. Three to five upgrade levels, with a choice at the end. Sell for 60 to 75%.

## Match

10 to 20 minutes, 2× speed, auto-skip, difficulty modes, rewards even after defeat, and shared or per-player cash decided up front. Place towers through the server checks in `roblox-placement-system`, and block building on the path.

## Go deeper

Forty real games with numbers and links are in `references/games.md`. For one exact style, open: `roblox-unit-tower-defense`, `roblox-reverse-attack-defense`, `roblox-rts-base-building`, `roblox-zombie-waves`.

## Related skills

`roblox-placement-system`, `roblox-enemy-ai`, `roblox-economy-balance`, `roblox-performance`

## Official docs

- [CFrames](https://create.roblox.com/docs/workspace/cframes)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
