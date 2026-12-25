---
name: roblox-racing
description: Build races with checkpoints, laps, positions, timers, drafting, catch-up and ghosts. Use for car, kart, boat or running races.
license: MIT
metadata:
  category: genres
---

# Racing

## Laps and positions on the server

```luau
--!strict
type Racer = { player: Player, lap: number, nextGate: number, lastGateAt: number, finishedAt: number? }

local function passGate(racer: Racer, gate: number, gateCount: number, laps: number, now: number, minimumSeconds: number): boolean
	if racer.finishedAt or gate ~= racer.nextGate then
		return false -- gates must be passed in order
	end
	if now - racer.lastGateAt < minimumSeconds then
		return false -- faster than is physically possible
	end
	racer.lastGateAt = now
	racer.nextGate = gate % gateCount + 1
	if gate == gateCount then
		racer.lap += 1
		if racer.lap > laps then
			racer.finishedAt = now
		end
	end
	return true
end

local function standings(racers: { Racer }, gatePositions: { Vector3 }): { Racer }
	local function progress(racer: Racer): number
		local character = racer.player.Character
		local distance = if character then (character:GetPivot().Position - gatePositions[racer.nextGate]).Magnitude else 1e4
		return racer.lap * 1e6 + racer.nextGate * 1e4 - math.min(distance, 9999)
	end
	local sorted = table.clone(racers)
	table.sort(sorted, function(a, b)
		if a.finishedAt and b.finishedAt then
			return a.finishedAt < b.finishedAt
		elseif a.finishedAt or b.finishedAt then
			return a.finishedAt ~= nil
		end
		return progress(a) > progress(b)
	end)
	return sorted
end

print(passGate, standings)
```

Detect gates by checking on the server whether the vehicle crossed the gate plane between two steps. `Touched` misses fast cars.

## Start

Freeze vehicles, send the start time from `workspace:GetServerTimeNow()`, and let each client count down to it. Reward a well-timed throttle.

## Track design

- Width at least 3 cars. Show corners early, with signs and color.
- Alternate flowing sections and one hard corner. Give a risky shortcut.
- A lap of 40 to 75 seconds, 3 laps.
- Resetting to the last gate takes under 2 seconds.

## Fun over realism

Forgiving drift that charges a boost, slipstream behind others, mild catch-up for those far behind (up to about 8%), items that help rather than stop. Save the best lap as a ghost: position samples 10 times per second in a buffer.

## Go deeper

Forty real games with numbers and links are in `references/games.md`. For one exact style, open: `roblox-circuit-racing`, `roblox-drift`, `roblox-motorcycle-offroad`, `roblox-ride-games`, `roblox-driving-world`.

## Related skills

`roblox-vehicles`, `roblox-server-authority`, `roblox-round-system`

## Official docs

- [Server authority model](https://create.roblox.com/docs/projects/server-authority)
- [Rewarded Video Playbook: Sports](https://create.roblox.com/docs/production/promotion/rewarded-video-playbooks/sports)
