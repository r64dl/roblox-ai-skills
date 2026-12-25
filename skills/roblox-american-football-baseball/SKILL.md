---
name: roblox-american-football-baseball
description: Build American football, baseball or ice hockey games with timed pitches and swings, passing and catching, downs, innings and positions. Use for bat and ball games, gridiron matches or rink sports.
license: MIT
metadata:
  category: games-sports
---

# American football, baseball and hockey

These sports are made of short, clear plays. Each pitch, snap or face off has a setup, one decisive moment and a result, which suits multiplayer play well if nobody stands idle.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Rules as data, football and hockey mechanics, and content are in `references/design.md`.

## Core loop

1. Call or choose: a pitch type, a play, a lane.
2. Execute on a timing or aiming test.
3. The other side reads and answers.
4. Ball or puck in play, everyone reacts.
5. Result, new situation, roles change.

A play should start within 5 to 8 seconds of the last one.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Baseball duels | Pitcher against batter | Pitch variety, swing feel |
| Team baseball | Fielding and base running | Simple fielding, camera |
| Full football | Positions and plays | Passing, catching, rules |
| Backyard or ragdoll football | Quick chaos | Tackles and instant restarts |
| Hockey | Momentum and passing | Skating and puck control |

Pick one sport. Sharing code between a menu and a lobby is fine, sharing rules is not.

## Build order

1. The single duel: pitch and swing, or throw and catch.
2. Server judgement and a clear result call.
3. The scoring structure: count and outs, or downs and yards.
4. Other positions, filled by bots.
5. Roles, rotation and matchmaking (`roblox-teleport-matchmaking`).
6. Cosmetics and saved records (`roblox-player-data`).

## The key system

A pitcher against batter duel. The server stamps the pitch with a release time, a travel time and a crossing point. The swing is judged on the server from when it arrives and where the batter aimed, with a small capped allowance for delay.

```luau
-- ServerScriptService/AtBat.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Pitch = { releasedAt: number, travel: number, x: number, y: number, swung: boolean }

local SPEEDS: { [string]: number } = { Fastball = 0.65, Curve = 0.9, Changeup = 1.05 }
local TIMING, MAX_LAG = 0.18, 0.2

local remote = Instance.new("RemoteEvent")
remote.Name = "AtBat"
remote.Parent = ReplicatedStorage

local pitcher: Player? = nil
local batter: Player? = nil
local pitch: Pitch? = nil
local balls, strikes, outs = 0, 0, 0

local function call(result: string)
	pitch = nil
	if result == "Strike" then
		strikes += 1
	elseif result == "Foul" then
		strikes = math.min(strikes + 1, 2)
	elseif result == "Ball" then
		balls += 1
	end
	if strikes >= 3 then
		result, outs = "Strikeout", outs + 1
		balls, strikes = 0, 0
	elseif balls >= 4 then
		result, balls, strikes = "Walk", 0, 0
	elseif result == "Hit" or result == "HomeRun" or result == "FlyOut" then
		if result == "FlyOut" then
			outs += 1
		end
		balls, strikes = 0, 0
	end
	if outs >= 3 then
		outs = 0
		pitcher, batter = batter, pitcher
	end
	remote:FireAllClients("Call", result, balls, strikes, outs)
end

local function throw(player: Player, kind: unknown, x: unknown, y: unknown)
	if player ~= pitcher or pitch or not batter then
		return
	end
	if typeof(kind) ~= "string" or typeof(x) ~= "number" or typeof(y) ~= "number" then
		return
	end
	local travel = SPEEDS[kind]
	if not travel or x ~= x or y ~= y then
		return
	end
	local thrown: Pitch = {
		releasedAt = workspace:GetServerTimeNow() + 0.5, -- wind up everyone can see
		travel = travel,
		x = math.clamp(x, -1.5, 1.5),
		y = math.clamp(y, -1.5, 1.5),
		swung = false,
	}
	pitch = thrown
	remote:FireAllClients("Pitch", kind, thrown.releasedAt, travel, thrown.x, thrown.y)
	task.delay(0.5 + travel + TIMING + MAX_LAG, function()
		if pitch == thrown and not thrown.swung then
			local inZone = math.abs(thrown.x) <= 1 and math.abs(thrown.y) <= 1
			call(if inZone then "Strike" else "Ball")
		end
	end)
end

local function swing(player: Player, aimX: unknown, aimY: unknown)
	local current = pitch
	if player ~= batter or not current or current.swung then
		return
	end
	if typeof(aimX) ~= "number" or typeof(aimY) ~= "number" or aimX ~= aimX or aimY ~= aimY then
		return
	end
	current.swung = true
	local lag = math.clamp(player:GetNetworkPing(), 0, MAX_LAG)
	local arrive = current.releasedAt + current.travel
	local timing = math.abs(workspace:GetServerTimeNow() - lag - arrive)
	local miss = Vector2.new(math.clamp(aimX, -1.5, 1.5) - current.x, math.clamp(aimY, -1.5, 1.5) - current.y).Magnitude
	if timing > TIMING or miss > 0.9 then
		call("Strike")
		return
	end
	local power = (1 - timing / TIMING) * (1 - miss / 0.9)
	if power > 0.75 then
		call("HomeRun")
	elseif power > 0.35 then
		call("Hit")
	elseif power > 0.15 then
		call("FlyOut")
	else
		call("Foul")
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, a: unknown, b: unknown, c: unknown)
	if action == "Pitch" then
		throw(player, a, b, c)
	elseif action == "Swing" then
		swing(player, a, b)
	elseif action == "Join" and player ~= pitcher and player ~= batter then
		if not pitcher then
			pitcher = player
		elseif not batter then
			batter = player
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	if player == pitcher or player == batter then
		pitcher, batter, pitch = nil, nil, nil
		balls, strikes, outs = 0, 0, 0
		remote:FireAllClients("Waiting")
	end
end)
```

`GetNetworkPing` is only an estimate, which is why the allowance is capped. The client draws the ball from the release time and travel time, so both players see the same pitch.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Pitch travel | 0.65 to 1.05 s |
| Swing window | 0.18 s either side |
| Innings | 3, with a mercy rule |
| Football game | 2 halves of 3 minutes, short field |
| Play clock | 10 s, then an automatic play |
| Hockey period | 3 minutes |

## Map and interface

- Show count, outs or down and distance in one fixed bar.
- A strike zone box for both players. A first down line on the grass.
- The camera follows the job: behind the batter, behind the quarterback, high for fielders.
- Explain the sport in one card per role. Many players will not know the rules.

## Money

These games mostly sell season passes, animation bundles, special moves, position priority, social and crew features, extra inventory and roll skips. `references/games.md` lists real prices. Position priority is popular, but give free players regular turns at the key role. League, team and player names belong to their owners, so create a league of your own (see [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)).

## Common mistakes

- Everyone wants one position and the rest wait.
- Full rulebook on day one, with penalties nobody understands.
- Plays that end with no explanation.
- Tackles that leave a player on the ground for many seconds.
- A fielder camera that loses the ball.

## Test before launch

- Swing before the pitch, twice, and as a spectator.
- The pitcher leaves during the wind up.
- Compare hit rates at low and high ping.
- Play a whole game with bots and one human.
- Ask someone who does not follow the sport to explain the score.

## Related skills

`roblox-round-system`, `roblox-server-authority`, `roblox-projectiles`, `roblox-ragdoll`, `roblox-teleport-matchmaking`, `roblox-onboarding`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Teams](https://create.roblox.com/docs/players/teams)
- [Server authority](https://create.roblox.com/docs/projects/server-authority)
