---
name: roblox-volleyball
description: Build a volleyball game with serves, bumps, sets, spikes, blocks, three-touch rallies and timed hits. Use for court or beach volleyball, 2D volleyball, sepak takraw or slap ball games.
license: MIT
metadata:
  category: games-sports
---

# Volleyball

A rally is a shared rhythm: receive, set, attack. The joy is the moment a teammate puts the ball exactly where you are about to jump.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Serving, blocking, roles and content are in `references/design.md`.

## Core loop

1. Serve or get ready to receive.
2. Read the landing marker and move under it.
3. Bump, set, spike, with timing on each.
4. Block or dig their reply.
5. Point, quick rotation, serve again.

Keep the gap between rallies under 4 seconds. Sets to 11 or 15 fit a public lobby.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Team 6v6 | Positions and combos | Rotation, communication |
| Beach 2v2 | Every touch is yours | Movement and placement |
| 2D side view | Readable timing duels | Arcs and hit boxes |
| Takraw or kick ball | Flying kicks | Animation and jump timing |
| Ability styles | Signature spikes | Counters for each power |

## Build order

1. A ball on a computed arc and a marker where it lands.
2. One hit button that bumps upward. Can two players keep it up 20 times?
3. Net, court lines, scoring and touch limit.
4. Set and spike chosen by height and position.
5. Serve, block, rotation and bots to fill teams.
6. Styles, cosmetics, ranked (`roblox-abilities`, `roblox-leaderboards`).

## The key system

The ball is not simulated by physics. The server stores a start point, a velocity and a start time, so every device can compute the same path. A hit is allowed when the player is near the ball at the server's time, and each team gets three touches.

```luau
-- ServerScriptService/Rally.server.luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local GRAVITY = Vector3.new(0, -45, 0)
local REACH, FLOOR, NET_TOP = 7, 1, 10
local COURT_X, COURT_Z = 20, 40 -- half sizes, the net lies along z = 0

local remote = Instance.new("RemoteEvent")
remote.Name = "Rally"
remote.Parent = ReplicatedStorage

local origin, velocity, started = Vector3.new(0, 8, -30), Vector3.zero, 0
local alive = false
local side, touches = -1, 0
local lastHitter: Player? = nil
local score: { [number]: number } = { [-1] = 0, [1] = 0 }

local function positionAt(t: number): Vector3
	return origin + velocity * t + GRAVITY * (0.5 * t * t)
end

local function launch(from: Vector3, target: Vector3, airTime: number)
	origin = from
	velocity = (target - from - GRAVITY * (0.5 * airTime * airTime)) / airTime
	started = workspace:GetServerTimeNow()
	alive = true
	remote:FireAllClients("Path", origin, velocity, started)
end

local function teamSide(player: Player): number
	local value = player:GetAttribute("Side")
	return if value == 1 then 1 else -1
end

local function point(winner: number, reason: string)
	alive = false
	score[winner] += 1
	remote:FireAllClients("Point", winner, reason, score[-1], score[1])
	task.delay(3, function()
		side, touches, lastHitter = winner, 0, nil
		local serveFrom = Vector3.new(0, 8, winner * 35)
		launch(serveFrom, Vector3.new(0, FLOOR, -winner * 25), 1.8)
	end)
end

remote.OnServerEvent:Connect(function(player: Player, kind: unknown, aimX: unknown)
	if not alive or typeof(kind) ~= "string" or typeof(aimX) ~= "number" or aimX ~= aimX then
		return
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return
	end
	local ball = positionAt(workspace:GetServerTimeNow() - started)
	local mine = teamSide(player)
	if (root.Position - ball).Magnitude > REACH or ball.Z * mine < 0 then
		return
	end
	if side ~= mine then
		side, touches = mine, 0
	end
	if lastHitter == player then
		return
	end
	if touches >= 3 then
		point(-mine, "Four touches")
		return
	end
	local x = math.clamp(aimX, -1, 1) * (COURT_X - 2)
	if kind == "Bump" then
		launch(ball, Vector3.new(x * 0.5, FLOOR + 4, mine * 14), 1.4)
	elseif kind == "Set" then
		launch(ball, Vector3.new(x, NET_TOP + 1, mine * 5), 1.2)
	elseif kind == "Spike" and ball.Y > NET_TOP then
		launch(ball, Vector3.new(x, FLOOR, -mine * 20), 0.7)
	else
		return
	end
	touches += 1
	lastHitter = player
end)

RunService.Heartbeat:Connect(function()
	if not alive then
		return
	end
	local t = workspace:GetServerTimeNow() - started
	local now, before = positionAt(t), positionAt(math.max(t - 0.05, 0))
	if now.Z * before.Z < 0 and now.Y < NET_TOP then
		point(if before.Z > 0 then -1 else 1, "Net")
	elseif now.Y <= FLOOR then
		local inside = math.abs(now.X) <= COURT_X and math.abs(now.Z) <= COURT_Z
		local landed = if now.Z > 0 then 1 else -1
		local hitter = if lastHitter then teamSide(lastHitter) else side
		point(if inside then -landed else -hitter, if inside then "Landed" else "Out")
	end
end)

Players.PlayerRemoving:Connect(function(player)
	if lastHitter == player then
		lastHitter = nil
	end
end)

task.delay(5, function()
	launch(Vector3.new(0, 8, -35), Vector3.new(0, FLOOR, 25), 1.8)
end)
```

Clients draw the ball from the same three values using `workspace:GetServerTimeNow`, so it moves smoothly without position updates. A player who joins mid rally needs the current path sent to them.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Hit reach | 7 studs, a little more for digs |
| Bump, set, spike air time | 1.4 s, 1.2 s, 0.7 s |
| Net height | About twice a character's height |
| Block window | 0.3 s around the spike |
| Set length | To 11, win by 2 |
| Team size for launch | 3, with bots |

## Map and interface

- A landing circle that shrinks as the ball falls.
- A shadow under the ball at all times.
- Touches left shown above your team's court.
- Camera behind and above your end line, with the whole court visible.
- Beach and gym themes change mood without changing rules.

## Money

Volleyball games mostly sell spin skips and extra spins, emote and chat bubble slots, private servers, double experience and coins, celebration packs and VIP. `references/games.md` lists real prices. When styles come from random spins, show odds and give a free path to every style (`roblox-paid-random-items`). Copying a sports anime's characters or team uniforms puts your game at risk, so design your own (see [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)).

## Common mistakes

- A physics ball that jitters and lands where nobody expected.
- No marker, so only veterans can receive.
- One strong player taking all three touches.
- Unreturnable spikes.
- Waiting for a full team before anything starts.

## Test before launch

- Two players press hit on the same frame.
- Spam hit with no ball near.
- A server joiner during a rally.
- Rallies with 200 ms delay on one side.
- A lone player against bots for one full set.

## Related skills

`roblox-round-system`, `roblox-projectiles`, `roblox-abilities`, `roblox-animation`, `roblox-secure-remotes`, `roblox-paid-random-items`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Teams](https://create.roblox.com/docs/players/teams)
- [Server authority](https://create.roblox.com/docs/projects/server-authority)
