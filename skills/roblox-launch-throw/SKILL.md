---
name: roblox-launch-throw
description: Build a throw, launch or distance game with a power meter, server-computed arcs, landing zones, prizes and range upgrades. Use for throw-for-pets, cannon launch, long-drive or fling games.
license: MIT
metadata:
  category: games-simulator
---

# Throw, launch and distance games

The whole game is one question: how far did it go this time? Everything else exists to make that arc exciting to watch and to make the next one a little longer.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. Charge: hold or tap to stop a moving power meter.
2. Release: the object leaves along a lane or into the sky.
3. Watch: the camera follows, the distance counter climbs, bands of color pass by.
4. Land: the zone reached decides which prizes are possible.
5. Claim: keep, place or sell the prize for income.
6. Train or buy: raise strength, a better projectile, or both, to reach the next zone.

Aim for 5 to 12 seconds per throw. A flight longer than that needs something to do in the air.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Throw for creatures | A pen that fills with rarer finds | The reveal at the landing spot |
| Launch yourself | Speed and height | Camera, wind sound, mid-air steering |
| Obstacle breaker | Smashing through walls on the way | Readable impacts and a clear stop point |
| Skill range | Hitting a chosen target | Aiming, fair wind, replays |
| Fling sandbox | Chaos with friends | Physics feel, consent and anti-grief rules |

The first two are distance ladders. The last one is a toy box with no lane, so read `roblox-physics-playground` for it.

## Build order

1. A flat lane with a marker every 50 studs, a meter and a ball. Is one more throw tempting?
2. Server computes the landing, clients draw the arc.
3. Five zones with different ground colors and prize tables (`roblox-loot-tables`).
4. A place to keep prizes and a slow income from them.
5. Two upgrade tracks: strength by training, projectiles by buying (`roblox-shop`).
6. Saving (`roblox-player-data`), then rebirth once players reach the last zone.

## The key system

Do not throw a real physics part and read where it stops. Network ownership lets a cheater move it, and collisions make results random. The server computes the distance with arithmetic and tells every client the same arc to draw.

The meter is a function of server time, so both sides can evaluate it. The client sends when it pressed stop, and the server only accepts a moment from the recent past.

```luau
-- ServerScriptService/Launch.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local SWEEP = 1.1 -- seconds for the meter to rise from 0 to 1
local MAX_LAG = 0.4 -- oldest release time the server believes
local ZONES = { 0, 80, 200, 420, 800 } -- distance where each zone starts

local remote = Instance.new("RemoteEvent")
remote.Name = "Launch"
remote.Parent = ReplicatedStorage

type State = { chargeStart: number?, flying: boolean }
local states: { [Player]: State } = {}
local rng = Random.new()

local function meterAt(elapsed: number): number
	local phase = (elapsed / SWEEP) % 2
	return if phase <= 1 then phase else 2 - phase
end

local function zoneFor(distance: number): number
	local zone = 1
	for index, start in ZONES do
		if distance >= start then
			zone = index
		end
	end
	return zone
end

local function throwDistance(strength: number, power: number, wind: number): number
	local quality = 0.35 + 0.65 * power * power
	if power >= 0.94 then
		quality *= 1.15 -- perfect release
	end
	return math.max(5, (40 + 6 * math.sqrt(strength)) * quality * (1 + wind))
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, stamp: unknown)
	local state = states[player]
	if not state then
		state = { chargeStart = nil, flying = false }
		states[player] = state
	end
	if state.flying then
		return
	end
	local now = workspace:GetServerTimeNow()
	if action == "Charge" then
		state.chargeStart = now
		remote:FireClient(player, "Charging", now, SWEEP)
	elseif action == "Release" and typeof(stamp) == "number" and stamp == stamp then
		local started = state.chargeStart
		if not started then
			return
		end
		state.chargeStart = nil
		local released = math.clamp(stamp, math.max(started, now - MAX_LAG), now)
		local strength = math.max(0, tonumber(player:GetAttribute("Strength")) or 0)
		local wind = rng:NextNumber(-0.05, 0.05)
		local distance = throwDistance(strength, meterAt(released - started), wind)
		local flight = math.clamp(1.2 + distance / 250, 1.2, 6)
		state.flying = true
		remote:FireAllClients("Flight", player, distance, flight, now)
		task.delay(flight, function()
			if states[player] ~= state then
				return -- the thrower left
			end
			state.flying = false
			local best = tonumber(player:GetAttribute("Best")) or 0
			player:SetAttribute("Best", math.max(best, distance))
			remote:FireClient(player, "Landed", distance, zoneFor(distance))
		end)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	states[player] = nil
end)
```

Grant the prize inside that delayed function, from the zone the server computed. Clients draw the arc as a parabola from 0 to `distance` over `flight` seconds. A script can always pick the best stamp inside the lag window, so balance as if some players release perfectly, and keep the perfect bonus small.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Meter sweep | 1.1 s up and 1.1 s down |
| Perfect window | Top 6% of the meter, 15% farther |
| Flight time | 1.2 s for a short throw, 6 s at most |
| Zone starts | Each about 2 times the one before |
| First new zone | Within 2 minutes |
| Weak release | Still travels 35% as far as a full one |
| Training | One tap or rep a second adds 1 strength at the start |

The square root in the formula means 4 times the strength gives only twice the bonus. That keeps late zones meaningful when numbers get large.

## Map and interface

- Make zones readable from the spawn: a color, a tall landmark and a distance sign each.
- Put each player's lane side by side so they can compare throws without blocking each other.
- Show the meter near the thumb that controls it, with the perfect zone marked by a shape as well as a color.
- During flight, show only the distance counter and the zone name.
- Offer a skip button after the first few throws, so long flights never feel like a queue.

## Money

The passes seen in these games are mostly double cash, double training, triple or automatic throws, luck multipliers, faster throws and trails. `references/games.md` has the prices. Sell speed and style first. If a purchase changes what a random prize can be, show the exact odds and read `roblox-paid-random-items`. A paid multiplier must not be the only way into any zone.

## Common mistakes

- Letting the client report the distance or the zone.
- A real physics projectile that snags on scenery.
- A meter so fast that lag decides the result.
- Training that is one button with nothing to watch or choose.
- Zones that change only the number on the sign.

## Test before launch

- Fire `Release` without `Charge`, twice in a row, and with a huge or NaN stamp.
- Leave while your object is in the air. No errors, no prize saved twice.
- Throw on a phone with 250 ms of delay and see whether the meter still feels honest.
- Watch a full server throw at once and check frame rate and camera confusion.
- Time how long a new player takes to reach zone two.

## Related skills

`roblox-loot-tables`, `roblox-shop`, `roblox-pets`, `roblox-economy-balance`, `roblox-secure-remotes`, `roblox-strength-training`, `roblox-camera`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Server-side validation](https://create.roblox.com/docs/scripting/security/security-tactics)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
