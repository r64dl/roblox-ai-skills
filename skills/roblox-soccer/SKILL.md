---
name: roblox-soccer
description: Build a soccer (association football) game with a server-owned ball, dribbling, charged kicks, passing, tackles, goals, keepers and teams. Use for pitch matches, street football, penalty duels, car soccer or career modes.
license: MIT
metadata:
  category: games-sports
---

# Soccer

Everything depends on the ball. If it sticks, lags or ignores a clean touch, no career mode or stadium will save the game.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Match rules, positions, keeper design and content are in `references/design.md`.

## Core loop

1. Join a side and a position.
2. Get the ball: move into space, intercept, tackle.
3. Decide: dribble, pass or shoot.
4. Score or save, celebrate briefly, restart.
5. Earn rating and coins, unlock style, queue again.

A public match of 4 to 6 minutes keeps turnover healthy. Kickoff should follow a goal within 6 seconds.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Team pitch game | Passing and positions | Ball feel, roles |
| Street 3v3 | Tricks, constant touches | Dribble moves, small court |
| Penalty and free kick duels | Aim and nerve | Curve input, keeper read |
| Car or ragdoll soccer | Chaos and laughs | Physics that stays fair |
| Career or manager | Growth story | Match flow and progression |

## Build order

1. A ball, a small walled court and two goals. Passing back and forth must feel good.
2. Possession, charged shots and tackles.
3. Server goal detection, score and kickoff.
4. Teams, bots or small modes so a lone player can start (`roblox-round-system`).
5. Goalkeeper controls.
6. Stats, cosmetics and ranked play (`roblox-player-data`).

## The key system

The server owns the ball. A player near it can claim it, carry it just ahead of their feet and kick it. The server checks range and cooldowns and decides goals by testing whether the ball crossed the line between samples.

```luau
-- ServerScriptService/Ball.server.luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local ball = workspace:WaitForChild("Ball") :: BasePart
local goals = workspace:WaitForChild("Goals") -- thin parts named Red and Blue in each mouth, CanCollide off

local remote = Instance.new("RemoteEvent")
remote.Name = "BallAction"
remote.Parent = ReplicatedStorage

local REACH, TACKLE_REACH, KEEP_AHEAD = 5, 6, 2.5
local owner: Player? = nil
local lastTouch: Player? = nil
local lockedUntil = 0
local previous = ball.Position
local live = true
local nextUse: { [Player]: number } = {}

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function release(velocity: Vector3)
	owner = nil
	ball.Anchored = false
	ball:SetNetworkOwner(nil)
	ball.AssemblyLinearVelocity = velocity
	lockedUntil = os.clock() + 0.3
end

local function claim(player: Player)
	owner, lastTouch = player, player
	ball.Anchored = true
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, aim: unknown, charge: unknown)
	local now = os.clock()
	local root = rootOf(player)
	if not live or not root or now < (nextUse[player] or 0) then
		return
	end
	local near = (root.Position - ball.Position).Magnitude
	if action == "Kick" and typeof(aim) == "Vector3" and typeof(charge) == "number" then
		if aim ~= aim or charge ~= charge or aim.Magnitude < 0.1 then
			return
		end
		if owner ~= player and (owner ~= nil or near > REACH) then
			return
		end
		local flat = Vector3.new(aim.Unit.X, math.clamp(aim.Unit.Y, -0.1, 0.6), aim.Unit.Z)
		nextUse[player] = now + 0.4
		lastTouch = player
		release(flat.Unit * (40 + 90 * math.clamp(charge, 0, 1)))
	elseif action == "Tackle" and owner ~= player and near <= TACKLE_REACH then
		nextUse[player] = now + 2
		lastTouch = player
		release(root.CFrame.LookVector * 25 + Vector3.new(0, 8, 0))
	end
end)

local function kickoff()
	release(Vector3.zero)
	ball.Position = Vector3.new(0, 3, 0)
	ball.AssemblyAngularVelocity = Vector3.zero
	previous = ball.Position
	live = true
end

local function crossed(goal: BasePart, from: Vector3, to: Vector3): boolean
	local a, b = goal.CFrame:PointToObjectSpace(from), goal.CFrame:PointToObjectSpace(to)
	if (a.Z > 0) == (b.Z > 0) then
		return false
	end
	local at = a:Lerp(b, a.Z / (a.Z - b.Z))
	return math.abs(at.X) < goal.Size.X / 2 and math.abs(at.Y) < goal.Size.Y / 2
end

release(Vector3.zero) -- the server owns the ball from the start

RunService.Heartbeat:Connect(function()
	local holder = owner
	if holder then
		local root = rootOf(holder)
		if root then
			ball.CFrame = CFrame.new(root.Position + root.CFrame.LookVector * KEEP_AHEAD - Vector3.new(0, 2, 0))
		else
			release(Vector3.zero)
		end
	elseif live and os.clock() > lockedUntil then
		for _, player in Players:GetPlayers() do
			local root = rootOf(player)
			local human = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
			if root and human and human.Health > 0 and (root.Position - ball.Position).Magnitude < REACH then
				claim(player)
				break
			end
		end
	end
	for _, goal in goals:GetChildren() do
		if live and goal:IsA("BasePart") and crossed(goal, previous, ball.Position) then
			live = false
			local scorer = lastTouch
			remote:FireAllClients("Goal", goal.Name, if scorer then scorer.DisplayName else "")
			task.delay(5, kickoff)
		end
	end
	previous = ball.Position
end)

Players.PlayerRemoving:Connect(function(player)
	nextUse[player] = nil
	if owner == player then
		release(Vector3.zero)
	end
	if lastTouch == player then
		lastTouch = nil
	end
end)
```

A carried ball that reaches the goal mouth also counts, which lets players dribble in. Server ownership adds input delay. Play a kick animation and sound on the client at once, and see `roblox-server-authority` if you need prediction.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Pitch for 3v3 | About 120 by 80 studs |
| Kick speed | 40 to 130 studs per second by charge |
| Full charge time | 0.8 s |
| Tackle cooldown | 2 s, longer after a miss |
| Match | 2 halves of 2.5 minutes |
| Sprint | Stamina for about 4 s |

## Map and interface

- High contrast ball, with a marker on the ground under it when airborne.
- Team color on kit and on an outline or shape above heads.
- Score and time at the top, charge meter near the player, nothing covering the ball.
- An off-screen arrow that points to the ball.
- A practice area with a keeper dummy while the queue fills.

## Money

Soccer games mostly sell celebrations and goal effects, auras, kits with names and numbers, hair and accessories, boots, private servers, position priority, double experience and spins for styles. `references/games.md` lists real prices. Keep ball control and speed equal in ranked play. If styles are random and paid, follow `roblox-paid-random-items`. Real players, clubs, leagues and competition names need a license, so invent yours (see [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)).

## Common mistakes

- Ten players chasing one ball with nothing else to do.
- A ball anyone can steal by standing near it for one frame.
- Keepers that are either walls or useless.
- Long goal replays that nobody can skip.
- Open chat insults with no mute or report path.

## Test before launch

- Two players tackle and kick on the same frame.
- Carrier resets, dies or leaves.
- Ball goes over the walls and under the floor.
- Fire kick from across the pitch with a huge charge.
- Play one match on a phone with 200 ms delay.

## Related skills

`roblox-network-ownership`, `roblox-server-authority`, `roblox-round-system`, `roblox-secure-remotes`, `roblox-leaderboards`, `roblox-animation`

## Official docs

- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Teams](https://create.roblox.com/docs/players/teams)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
