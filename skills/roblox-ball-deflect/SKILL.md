---
name: roblox-ball-deflect
description: Build a deflect-the-ball arena where a homing ball picks a target, speeds up after every parry and knocks out whoever misses. Use for parry ball elimination games, timing duels and catch or dodge arenas.
license: MIT
metadata:
  category: games-action
---

# Deflect the ball

One ball, one target at a time, one button. Each good parry sends it to someone else, faster. The whole server watches the same object, so every second has a clear subject and the last two players create their own drama.

`references/games.md` shows real games of this kind. `references/design.md` covers abilities, modes, fairness under delay, controls and updates.

## Core loop

1. Stand in the arena when a round starts.
2. The ball marks a target.
3. The target parries as it arrives, aiming with the camera.
4. It flies to a new target, faster.
5. A miss knocks you out until the next round.
6. The last player wins, and a new round starts within seconds.

A round should take 30 to 90 seconds so knocked-out players never wait long.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Classic elimination | Pure timing | Ball readability |
| Ability parry | Choosing a trick | Counters and balance |
| Teams | Saving a partner | Team colors on the ball |
| Catch and dodge | Throwing with aim | Catch window |
| Run while deflecting | Crossing a field under fire | Movement |

## Build order

1. A sphere that homes on one test player and a parry button.
2. Speed increase and retargeting toward where the player looks.
3. Rounds, elimination and a spectator view (`roblox-round-system`).
4. Sound and color cues that rise with speed.
5. Blade skins and finishers.
6. One ability, only after the plain game holds attention.

## The key system

The server owns the ball as numbers: position, velocity and target. Clients draw it. A parry is valid for a short time after the press, and the server checks which happens first, the parry or the hit.

```luau
-- ServerScriptService/Ball.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local START_SPEED, GROWTH, TOP_SPEED = 45, 1.12, 260
local PARRY_TIME, PARRY_LOCK, HIT_RADIUS, TURN = 0.45, 1.1, 4, 6

local remote = Instance.new("RemoteEvent")
remote.Name = "Deflect"
remote.Parent = ReplicatedStorage
local ball = Instance.new("Part")
ball.Name = "DeflectBall"
ball.Shape = Enum.PartType.Ball
ball.Size = Vector3.one * 4
ball.Anchored = true
ball.CanCollide = false
ball.Parent = workspace

local parryUntil: { [Player]: number } = {}
local lockedUntil: { [Player]: number } = {}
local aim: { [Player]: Vector3 } = {}
local target: Player? = nil
local velocity = Vector3.zero
local speed = START_SPEED

local function rootOf(player: Player): (BasePart?, Humanoid?)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if player:GetAttribute("InRound") == true and root and root:IsA("BasePart") and humanoid and humanoid.Health > 0 then
		return root, humanoid
	end
	return nil, nil
end

local function choose(from: Player?, direction: Vector3): Player?
	local best: Player? = nil
	local score = -math.huge
	for _, player in Players:GetPlayers() do
		local root = rootOf(player)
		if root and player ~= from then
			local value = direction:Dot((root.Position - ball.Position).Unit)
			if value > score then
				best, score = player, value
			end
		end
	end
	return best
end

local function contenders(): number
	local count = 0
	for _, player in Players:GetPlayers() do
		if rootOf(player) then
			count += 1
		end
	end
	return count
end

local function aimAt(player: Player?)
	target = player
	ball:SetAttribute("Target", if player then player.UserId else 0)
end

remote.OnServerEvent:Connect(function(player: Player, look: unknown)
	local now = os.clock()
	if typeof(look) ~= "Vector3" or look ~= look or math.abs(look.Magnitude - 1) > 0.05 then
		return
	end
	if now < (lockedUntil[player] or 0) or not rootOf(player) then
		return
	end
	aim[player] = look
	parryUntil[player] = now + PARRY_TIME
	lockedUntil[player] = now + PARRY_LOCK
end)

RunService.Heartbeat:Connect(function(dt: number)
	local current = target
	local root: BasePart?, humanoid: Humanoid? = nil, nil
	if current then
		root, humanoid = rootOf(current)
	end
	if not current or not root or not humanoid or contenders() < 2 then
		ball.Position = Vector3.new(0, 12, 0)
		speed = START_SPEED
		local nextTarget = choose(nil, Vector3.zAxis)
		if nextTarget and contenders() > 1 then
			velocity = Vector3.yAxis * speed
			aimAt(nextTarget)
		end
		return
	end
	local offset = root.Position - ball.Position
	local step = math.min(dt, 0.05)
	local wanted = offset.Unit * speed
	velocity = velocity:Lerp(wanted, math.min(1, TURN * step * speed / 60))
	ball.Position += velocity * step
	if (root.Position - ball.Position).Magnitude > HIT_RADIUS then
		return
	end
	local now = os.clock()
	if now <= (parryUntil[current] or 0) then
		parryUntil[current], lockedUntil[current] = 0, now + 0.15
		speed = math.min(TOP_SPEED, speed * GROWTH)
		local look = aim[current]
		velocity = look * speed
		aimAt(choose(current, look))
		remote:FireAllClients("Parry", current, speed)
	else
		humanoid.Health = 0
		remote:FireAllClients("Out", current)
		aimAt(nil)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	parryUntil[player], lockedUntil[player], aim[player] = nil, nil, nil
	if target == player then
		aimAt(nil)
	end
end)
```

Your round script sets `InRound` and clears it on death. Set it for at least two players to start. At high speed the ball can cross the hit sphere between frames, so test the top speed, and either keep it low enough or check the segment the ball traveled.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Opening speed | 45 studs per second |
| Growth per parry | 12% |
| Top speed | 260, then tune with real delay |
| Parry window | 0.45 s after the press |
| Missed press lockout | 1.1 s, so spamming fails |
| Arena | About 120 studs across, flat |

## Map and interface

- Use a plain floor and a plain sky so the ball stands out.
- Outline the target and tint the screen edge for the target only.
- Play a sound whose pitch follows speed.
- Show a ring on your parry button that drains during the lockout.
- Give knocked-out players a free camera and a vote on the next map.

## Money

Games here commonly sell blade skins, finisher effects, spin skips, doubled coins, VIP and a sign or booth for trading. Abilities sold for Robux must not decide duels. If crates or spins cost money or bought currency, follow `roblox-paid-random-items` and show odds.

## Common mistakes

- Physics-driven balls, which jitter and can be pushed by exploiters.
- No lockout, so holding the button wins.
- Effects that hide the ball.
- A ball that can turn so sharply that it cannot be read.
- Judging with the client's word that they parried.

## Test before launch

- Press constantly. You should lose.
- Leave while targeted, and die by other means while targeted.
- Play at 200 ms delay. Widen the window or draw the ball ahead if parries feel late.
- Two players only, at top speed, for several minutes.

## Related skills

`roblox-round-system`, `roblox-projectiles`, `roblox-network-optimization`, `roblox-secure-remotes`, `roblox-vfx`, `roblox-paid-random-items`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Accessibility](https://create.roblox.com/docs/production/publishing/accessibility)
