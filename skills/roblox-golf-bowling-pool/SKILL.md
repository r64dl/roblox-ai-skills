---
name: roblox-golf-bowling-pool
description: Build golf, mini golf, bowling, pool, darts or other take-turns aiming games with aim and power input, physics balls, turns, scoring and spin. Use for precision target sports and casual table games.
license: MIT
metadata:
  category: games-sports
---

# Golf, bowling, pool and target sports

One player, one aim, one release, then everyone watches. The pleasure is in planning a shot and seeing the ball do something believable with it.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Scoring, spin, course design and content are in `references/design.md`.

## Core loop

1. Look at the situation and pick a target.
2. Set direction, then power, sometimes spin.
3. Watch the result play out.
4. Score it, pass the turn or move to the next hole.
5. Earn coins, a new ball or cue, a harder venue.

Nobody should wait more than 20 seconds for their turn. Cap aim time.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Mini golf | Silly obstacles with friends | Hole variety, quick turns |
| Realistic golf | Club choice and wind | Aim tools, distance feel |
| Pool and snooker | Position and planning | Ball physics, rules referee |
| Bowling | Ritual and banter | Pin action, lane feel |
| Ability twist | Breaking the usual rules | Clear powers and counters |

For real time distance games, where one launch feeds upgrades, look at `roblox-simulator` too.

## Build order

1. One ball, one hole or table, drag to aim and release.
2. Ball comes to rest reliably, every time.
3. Turns, a timer and scoring.
4. Three courses or a full rule set.
5. Matchmaking, practice and bots.
6. Cosmetics, ranked and clubs (`roblox-player-data`).

## The key system

A mini golf turn manager. The server owns every ball, applies the stroke, waits for the ball to rest and passes the turn. A stroke limit and a time limit stop one player from stalling.

```luau
-- ServerScriptService/Golf.server.luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Golfer = { player: Player, ball: BasePart, strokes: number, lastSafe: Vector3, done: boolean }

local cup = workspace:WaitForChild("Cup") :: BasePart
local template = ReplicatedStorage:WaitForChild("Ball") :: BasePart -- unanchored
local tee = workspace:WaitForChild("Tee") :: BasePart

local remote = Instance.new("RemoteEvent")
remote.Name = "Golf"
remote.Parent = ReplicatedStorage

local MAX_SPEED, MAX_STROKES, AIM_TIME, ROLL_LIMIT = 90, 8, 20, 12
local golfers: { Golfer } = {}
local turn, turnStarted, rolling, stillFor = 1, 0, false, 0

local function announce()
	local golfer = golfers[turn]
	turnStarted, rolling, stillFor = os.clock(), false, 0
	if golfer then
		remote:FireAllClients("Turn", golfer.player, golfer.strokes)
	end
end

local function advance()
	for offset = 1, #golfers do
		local i = (turn - 1 + offset) % #golfers + 1
		if not golfers[i].done then
			turn = i
			announce()
			return
		end
	end
	rolling = false
	remote:FireAllClients("HoleOver")
end

local function join(player: Player)
	for _, golfer in golfers do
		if golfer.player == player then
			return
		end
	end
	local ball = template:Clone()
	ball.Position = tee.Position + Vector3.new(0, 1, 0)
	ball.Parent = workspace
	ball:SetNetworkOwner(nil)
	table.insert(golfers, { player = player, ball = ball, strokes = 0, lastSafe = ball.Position, done = false })
	if #golfers == 1 then
		turn = 1
		announce()
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, direction: unknown, power: unknown)
	if action == "Join" then
		join(player)
		return
	end
	local golfer = golfers[turn]
	if action ~= "Stroke" or not golfer or golfer.player ~= player or golfer.done or rolling then
		return
	end
	if typeof(direction) ~= "Vector3" or typeof(power) ~= "number" or direction ~= direction or power ~= power then
		return
	end
	local flat = Vector3.new(direction.X, 0, direction.Z)
	if flat.Magnitude < 0.1 then
		return
	end
	golfer.lastSafe = golfer.ball.Position
	golfer.strokes += 1
	rolling, turnStarted = true, os.clock()
	golfer.ball.AssemblyLinearVelocity = flat.Unit * MAX_SPEED * math.clamp(power, 0.05, 1)
end)

RunService.Heartbeat:Connect(function(dt)
	local golfer = golfers[turn]
	if not golfer or golfer.done then
		return
	end
	local ball = golfer.ball
	local elapsed = os.clock() - turnStarted
	if not rolling then
		if elapsed > AIM_TIME then
			advance()
		end
		return
	end
	local speed = ball.AssemblyLinearVelocity.Magnitude
	if (ball.Position - cup.Position).Magnitude < 1.5 and speed < 30 then
		golfer.done = true
		ball.Anchored = true
		remote:FireAllClients("Sunk", golfer.player, golfer.strokes)
		advance()
		return
	end
	if ball.Position.Y < tee.Position.Y - 20 then
		ball.AssemblyLinearVelocity = Vector3.zero
		ball.Position = golfer.lastSafe
		golfer.strokes += 1
		advance()
		return
	end
	stillFor = if speed < 0.5 then stillFor + dt else 0
	if stillFor > 0.5 or elapsed > ROLL_LIMIT then
		ball.AssemblyLinearVelocity = Vector3.zero
		ball.AssemblyAngularVelocity = Vector3.zero
		if golfer.strokes >= MAX_STROKES then
			golfer.done = true
		end
		advance()
	end
end)

Players.PlayerRemoving:Connect(function(player)
	for i, golfer in golfers do
		if golfer.player == player then
			golfer.ball:Destroy()
			table.remove(golfers, i)
			if i < turn then
				turn -= 1
			elseif i == turn and #golfers > 0 then
				turn = (i - 2) % #golfers + 1
				advance()
			end
			break
		end
	end
end)
```

Because strokes are events and the ball is server owned, there is little for a cheater to fake beyond perfect aim.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Aim time | 20 s, then skip |
| Stroke limit | 8 per hole |
| Round | 6 to 9 holes, one pool frame or 10 bowling frames |
| Players per group | 2 to 6 |
| First holes | Sinkable in 2 strokes |
| Ball stop rule | Below 0.5 studs per second for half a second |

## Map and interface

- Show a short aim line, not the whole path.
- Power as a bar near the ball, filling with drag distance.
- Camera follows the ball and offers an overhead view.
- Scorecard one tap away, current turn always named.
- Mute-friendly reactions such as clap or wow.

## Money

These games mostly sell VIP, extra ability or item slots, world passes, ball, cue and trail cosmetics, and coin boosts. `references/games.md` lists real prices. Coin entry wagers with real value are not acceptable, so keep stakes to earned currency with no way to buy them as bets, and read `roblox-content-policy`.

## Common mistakes

- Balls that creep forever on a slope.
- Long holes with no checkpoint after a fall.
- Waiting for five slow opponents.
- Aim controls that fight the camera.
- Ball tunneling through thin walls at full power.

## Test before launch

- Stroke out of turn, twice, and with huge numbers.
- The current player leaves mid roll.
- Full power into every wall.
- Aim on a small phone screen.
- Play a whole course with four players and time the waiting.

## Related skills

`roblox-physics-constraints`, `roblox-round-system`, `roblox-camera`, `roblox-input`, `roblox-level-design`, `roblox-secure-remotes`

## Official docs

- [Physics](https://create.roblox.com/docs/physics)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Collisions](https://create.roblox.com/docs/workspace/collisions)
