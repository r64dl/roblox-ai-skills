---
name: roblox-speed-incremental
description: Build a plus one per step incremental where moving raises speed, jump or size, which opens longer courses, wins and rebirths. Use for speed simulators, keyboard escape courses, plus one evolution or train to get further games.
license: MIT
metadata:
  category: games-simulator
---

# Plus one incremental games

The character is the progress bar. Every step adds a little, and soon the player crosses ground that was impossible a minute ago.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Worlds, variants and controls are in `references/design.md`.

## Core loop

1. Move, or stand on a treadmill, and watch a +1 appear with each step.
2. Feel the character get faster.
3. Run a course that needs that speed or jump.
4. Reach the end for wins.
5. Spend wins on pets, trails or better treadmills.
6. Rebirth for a multiplier and climb again.

The player should feel a difference within 20 seconds and finish the first course within 2 minutes.

## Pick a version

| Version | What grows | Must be excellent |
| --- | --- | --- |
| Speed escape | Walk speed | Course length and jumps |
| Jump tower | Jump height | Vertical landmarks |
| Size or shrink | Body scale | Gaps that need the size |
| Stretch or throw | Launch distance | The release moment |
| Evolution | Form and power | New forms that look new |

## Build order

1. A flat track, a counter and speed that rises as you walk.
2. A course with three gates that need more speed.
3. Wins at the end and a return to the start.
4. Treadmills and saved stats (`roblox-player-data`).
5. Rebirth.
6. A second world with a new hazard.

## The key system

The server measures movement itself. It never accepts a step count from a client, ignores jumps in position that are too large and applies the speed it calculated.

```luau
-- ServerScriptService/Steps.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Stats = { steps: number, rebirths: number, last: Vector3?, carried: number }

local STRIDE, TICK = 4, 0.2
local BASE_SPEED, MAX_SPEED = 16, 250
local stats: { [Player]: Stats } = {}

local rebirthRemote = Instance.new("RemoteEvent")
rebirthRemote.Name = "Rebirth"
rebirthRemote.Parent = ReplicatedStorage

local function speedFor(steps: number): number
	return math.min(BASE_SPEED + 2 * math.sqrt(steps), MAX_SPEED)
end

local function rebirthCost(rebirths: number): number
	return math.floor(2000 * 2.2 ^ rebirths)
end

local function apply(player: Player, data: Stats)
	player:SetAttribute("Steps", data.steps)
	player:SetAttribute("Rebirths", data.rebirths)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.WalkSpeed = speedFor(data.steps)
	end
end

local function measure(player: Player, data: Stats)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not (root and root:IsA("BasePart") and humanoid and humanoid.Health > 0) then
		data.last = nil
		return
	end
	local last = data.last
	data.last = root.Position
	if not last or humanoid.MoveDirection.Magnitude < 0.1 then
		return
	end
	local moved = ((root.Position - last) * Vector3.new(1, 0, 1)).Magnitude
	local allowed = humanoid.WalkSpeed * TICK * 1.5 + 4
	if moved > allowed then
		return -- teleport, fling or speed cheat: earns nothing
	end
	data.carried += moved
	local gained = math.floor(data.carried / STRIDE)
	if gained > 0 then
		data.carried -= gained * STRIDE
		data.steps += gained * (1 + data.rebirths)
		apply(player, data)
	end
end

local function watch(player: Player)
	-- load saved values here
	local data: Stats = { steps = 0, rebirths = 0, carried = 0 }
	stats[player] = data
	player.CharacterAdded:Connect(function(character)
		data.last = nil
		character:WaitForChild("Humanoid")
		apply(player, data)
	end)
	apply(player, data)
end

rebirthRemote.OnServerEvent:Connect(function(player: Player)
	local data = stats[player]
	if data and data.steps >= rebirthCost(data.rebirths) then
		data.steps = 0
		data.rebirths += 1
		data.last = nil
		apply(player, data)
	end
end)

Players.PlayerAdded:Connect(watch)
for _, player in Players:GetPlayers() do
	task.spawn(watch, player)
end

Players.PlayerRemoving:Connect(function(player)
	stats[player] = nil
end)

while true do
	task.wait(TICK)
	for player, data in stats do
		measure(player, data)
	end
end
```

Set `data.last = nil` whenever your own code teleports a player. Treadmills add on the server while the player stands on them. The speed check here only protects earnings, so also read `roblox-anti-cheat`.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Speed curve | 16 plus 2 times the root of steps |
| Top speed | 200 to 300, then add other stats |
| First course | 30 to 45 s at starter speed plus some training |
| Win reward | 1, then 3, 10, 30 by world |
| First rebirth | 10 to 15 minutes |
| Treadmill | 3 to 5 times walking income |

## Map and interface

- One straight line of sight from spawn to the first finish.
- Put the needed speed on each gate in large text.
- Show steps, speed, wins and rebirth progress only.
- Make the track widen and checkpoints arrive as speed rises, or players overshoot.

## Money

These games sell speed or step multipliers, better treadmills, extra jumps, auto rebirth, lucky hatches, trails and cheap starter packs. Prices are in `references/games.md`. Keep every course possible without payment. Random pets from eggs bought with Robux follow `roblox-paid-random-items`.

## Common mistakes

- Speed so high that physics breaks and players fly off.
- Numbers rising while the character feels the same.
- One course forever.
- Copying a famous mascot. Make your own creature.

## Test before launch

- Walk into a wall, spin in place and ride a moving part. Earnings should stay sensible.
- Run the last world at top speed on a phone with delay.
- Reset and rejoin during a course.

## Related skills

`roblox-obby`, `roblox-simulator`, `roblox-movement-abilities`, `roblox-pets`, `roblox-economy-balance`, `roblox-anti-cheat`

## Official docs

- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
- [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
