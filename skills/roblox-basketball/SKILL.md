---
name: roblox-basketball
description: Build a basketball game with a timed shot meter, contests, dunks, steals, rebounds, half court or full court matches and player builds. Use for pickup parks, ranked teams, arcade hoops or career modes.
license: MIT
metadata:
  category: games-sports
---

# Basketball

Basketball is a quick argument between a shooter and a defender, repeated many times a minute. Each shot should feel earned, and a miss should teach something.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Moves, rebounding, builds and parks are in `references/design.md`.

## Core loop

1. Get on a court in a few seconds.
2. Create space with a dribble move or a screen.
3. Shoot with a timed release, drive, or pass.
4. Rebound, switch to defense, contest.
5. Game to a target score, then stay or rotate.

A half court game to 11 takes about 3 minutes, which suits players waiting on the side.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Park pickup | Meeting players, showing a style | Fast court joining, cosmetics |
| Ranked 5v5 | Team play | Fairness, spacing, netcode |
| 1v1 duels | Reading one opponent | Moves and counters |
| Arcade or ragdoll | Big dunks and laughs | Silly physics that still scores |
| Manager or career | Growing a team or player | Clear progress between games |

## Build order

1. One hoop, one ball, a shot meter. Shoot 50 times. Still want one more?
2. A defender who changes the odds.
3. Dribble, one crossover, one steal.
4. Rebounds, possession rules, score to target.
5. Court queue with next-up spots (`roblox-round-system`).
6. Builds, cosmetics and saved record (`roblox-player-data`).

## The key system

The server measures how long the shot button was held, checks who is contesting and rolls the result. It then flies the ball along an arc that agrees with that result, so what players see matches the score.

```luau
-- ServerScriptService/Shooting.server.luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local ball = workspace:WaitForChild("Ball") :: BasePart
local hoop = workspace:WaitForChild("Hoop") :: BasePart -- small invisible part at the rim center

local remote = Instance.new("RemoteEvent")
remote.Name = "Shot"
remote.Parent = ReplicatedStorage

local IDEAL, PERFECT, WORST = 0.6, 0.04, 0.3
local holder: Player? = nil
local charging: { [Player]: number } = {}
local inFlight = false
local rng = Random.new()

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function contest(shooter: Player, from: Vector3): number
	local pressure = 0
	local toHoop = (hoop.Position - from).Unit
	for _, other in Players:GetPlayers() do
		local root = rootOf(other)
		if other ~= shooter and root and other.Team ~= shooter.Team then
			local offset = root.Position - from
			if offset.Magnitude < 7 and offset.Magnitude > 0.1 and offset.Unit:Dot(toHoop) > 0.3 then
				pressure = math.max(pressure, 1 - offset.Magnitude / 7)
			end
		end
	end
	return pressure
end

local function chance(held: number, distance: number, pressure: number): number
	local err = math.abs(held - IDEAL)
	local timing = math.clamp(1 - math.max(err - PERFECT, 0) / (WORST - PERFECT), 0, 1)
	local range = math.clamp(1 - (distance - 10) / 60, 0.15, 1)
	return math.clamp(timing * range * (1 - 0.6 * pressure), 0, 0.97)
end

local function fly(from: Vector3, to: Vector3, seconds: number, done: () -> ())
	inFlight = true
	ball.Anchored = true
	local height = math.max(from.Y, to.Y) + 8 - (from.Y + to.Y) / 2
	local elapsed = 0
	local connection: RBXScriptConnection
	connection = RunService.Heartbeat:Connect(function(dt)
		elapsed += dt
		local t = math.min(elapsed / seconds, 1)
		ball.Position = from:Lerp(to, t) + Vector3.new(0, 4 * height * t * (1 - t), 0)
		if t >= 1 then
			connection:Disconnect()
			inFlight = false
			done()
		end
	end)
end

-- Your dribbling or inbound code fires this to hand a player the ball.
local give = Instance.new("BindableEvent")
give.Name = "GiveBall"
give.Parent = script
give.Event:Connect(function(player: Player)
	if not inFlight then
		holder = player
		ball.Anchored = true
	end
end)

remote.OnServerEvent:Connect(function(player: Player, action: unknown)
	local root = rootOf(player)
	if not root or holder ~= player or inFlight then
		return
	end
	if action == "Start" then
		charging[player] = os.clock()
	elseif action == "Release" then
		local began = charging[player]
		charging[player] = nil
		if not began then
			return
		end
		local held = os.clock() - began
		local from = root.Position + Vector3.new(0, 3, 0)
		local distance = ((hoop.Position - from) * Vector3.new(1, 0, 1)).Magnitude
		local made = rng:NextNumber() < chance(held, distance, contest(player, from))
		local target = hoop.Position
		if not made then
			local side = rng:NextNumber(1.2, 2.5) * (if rng:NextInteger(0, 1) == 0 then -1 else 1)
			target += Vector3.new(side, 0.3, rng:NextNumber(-1.5, 1.5))
		end
		holder = nil
		local points = if distance > 24 then 3 else 2
		fly(from, target, 0.5 + distance / 60, function()
			ball.Anchored = false
			ball:SetNetworkOwner(nil)
			if made then
				ball.AssemblyLinearVelocity = Vector3.new(0, -10, 0)
				remote:FireAllClients("Scored", player.DisplayName, points)
			else
				local back = (from - hoop.Position).Unit
				ball.AssemblyLinearVelocity = back * rng:NextNumber(10, 25) + Vector3.new(0, 15, 0)
				remote:FireAllClients("Missed")
			end
		end)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	charging[player] = nil
	if holder == player then
		holder = nil
		ball.Anchored = false
	end
end)
```

Timing is measured on the server, so it includes the change in network delay between press and release. Keep the perfect window wide enough, or show the meter from a shared clock with `GetServerTimeNow` and accept a client time only within a small allowed difference.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Shot meter | Peak at 0.6 s, perfect within 0.04 s |
| Contest range | 7 studs, in front only |
| Open close shot | Above 90 percent with good timing |
| Open long shot | 50 to 70 percent with good timing |
| Steal cooldown | 2.5 s, with a short stumble on a miss |
| Possession clock | 12 to 24 s |

## Map and interface

- Lines that show the two and three point areas clearly.
- Meter beside the shooter, not at the screen edge, with a word after release: early, good, late.
- Score, clock and possession arrow at the top.
- A marker under your own player and the ball handler.
- Courts in view of each other with a next-game queue.

## Money

Basketball games mostly sell celebrations and goal effects, mascots and jerseys, emote packs, extra build or character slots, private gyms or servers, dunk and move packs, skip spins and double currency. `references/games.md` lists real prices. Moves that change outcomes should be earnable free, or ranked players will leave. Disclose odds for paid spins (`roblox-paid-random-items`). Do not use real league, team or player names without a license (see [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)).

## Common mistakes

- A meter so strict that delay decides every shot.
- Steals that can be spammed.
- One player holding the ball for the whole game.
- Dunks from anywhere, which kills shooting.
- A lone newcomer with no court to join.

## Test before launch

- Release without starting, start twice, release after losing the ball.
- The shooter leaves while the ball is in the air.
- Compare make rates at 30 ms and 200 ms delay.
- Play defense on a phone. Can you contest at all?
- Count shots per player per game in a 5v5.

## Related skills

`roblox-network-ownership`, `roblox-server-authority`, `roblox-animation`, `roblox-round-system`, `roblox-secure-remotes`, `roblox-abilities`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Server authority](https://create.roblox.com/docs/projects/server-authority)
