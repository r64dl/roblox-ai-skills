---
name: roblox-scale-twist-obby
description: Build a one-twist obby where you shrink, grow, speed up, ride something or lose a move, with server-set body stats and stages designed around them. Use for obby-but-you titles and step-by-step speed escapes.
license: MIT
metadata:
  category: games-obby
---

# One twist obbies

"An obby, but you shrink every stage." The title sells the game, and the twist has to keep paying off for hundreds of stages. The course exists to show what the twist does.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Twist ideas, speed gain and content tables are in `references/design.md`.

## Core loop

1. Clear a short stage.
2. The twist steps up: smaller, faster, heavier, one move fewer.
3. Feel the difference at once.
4. Meet an obstacle that only makes sense with the new state.
5. Save, look back at where you started, continue.

A stage should take 10 to 40 seconds.

## Pick a version

| Version | The change | Must be excellent |
| --- | --- | --- |
| Shrink or grow | Body size by stage | Stages built to each size |
| Speed gain | Every step adds speed | Numbers that stay controllable |
| Ride it | Bike, scooter, skates | Vehicle feel |
| Lose a move | No jump, no stop | Fresh obstacle vocabulary |
| Random effects | A surprise every while | Fair, short effects |

Pick one. Stacking two twists muddies the title.

## Build order

1. Twenty stages with the twist applied by script (`roblox-obby`).
2. Tune jumps at the smallest and largest states.
3. Saved stage, stage select and skip (`roblox-player-data`).
4. A progress display that shows the twist, such as height compared with a coin.
5. Sections with new art every 20 to 30 stages.
6. Boards, trails and a second world.

## The key system

The server owns the stage number and derives the body from it. Size, speed and jump are calculated, never stored, so rebalancing updates every player. Checkpoints count only in order.

Put checkpoint parts named `1`, `2`, `3` in `workspace.Checkpoints`.

```luau
-- ServerScriptService/Twist.server.luau
local Players = game:GetService("Players")

type Body = { scale: number, speed: number, jump: number }

local STEPS = 60 -- stages over which the body shrinks fully
local folder = workspace:WaitForChild("Checkpoints")
local lastReach: { [Player]: number } = {}

local function bodyFor(stage: number): Body
	local t = math.clamp((stage - 1) / STEPS, 0, 1)
	local scale = 0.2 ^ t -- every stage feels like the same percentage smaller
	return {
		scale = scale,
		speed = 16 * (0.45 + 0.55 * scale),
		jump = 7.2 * (0.45 + 0.55 * scale),
	}
end

local function apply(player: Player)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not character or not humanoid then
		return
	end
	local body = bodyFor(tonumber(player:GetAttribute("Stage")) or 1)
	character:ScaleTo(body.scale)
	humanoid.UseJumpPower = false
	humanoid.WalkSpeed = body.speed
	humanoid.JumpHeight = body.jump
end

local function respawn(player: Player, character: Model)
	local stage = tonumber(player:GetAttribute("Stage")) or 1
	local gate = folder:FindFirstChild(tostring(stage))
	local root = character:WaitForChild("HumanoidRootPart", 10)
	character:WaitForChild("Humanoid", 10)
	task.wait() -- let the default spawn finish
	if player.Character ~= character or not root then
		return
	end
	apply(player)
	if gate and gate:IsA("BasePart") then
		character:PivotTo(gate.CFrame + Vector3.new(0, 4, 0))
	end
end

local function reach(player: Player, number: number)
	local stage = tonumber(player:GetAttribute("Stage")) or 1
	local now = os.clock()
	if number ~= stage + 1 or now - (lastReach[player] or 0) < 1 then
		return
	end
	lastReach[player] = now
	player:SetAttribute("Stage", number)
	apply(player)
end

for _, gate in folder:GetChildren() do
	local number = tonumber(gate.Name)
	if number and gate:IsA("BasePart") then
		gate.Touched:Connect(function(hit)
			local character = hit.Parent
			local player = character and Players:GetPlayerFromCharacter(character :: Model)
			local humanoid = character and character:FindFirstChildOfClass("Humanoid")
			if player and humanoid and humanoid.Health > 0 then
				reach(player, number)
			end
		end)
	end
end

local function join(player: Player)
	player:SetAttribute("Stage", player:GetAttribute("Stage") or 1) -- load saved stage here
	player.CharacterAppearanceLoaded:Connect(function(character)
		respawn(player, character)
	end)
	if player.Character then
		task.spawn(respawn, player, player.Character)
	end
end

Players.PlayerAdded:Connect(join)
for _, player in Players:GetPlayers() do
	task.spawn(join, player)
end

Players.PlayerRemoving:Connect(function(player)
	lastReach[player] = nil
end)
```

Scaling after the appearance loads avoids accessories arriving at the wrong size. Test with your game's avatar settings, since a very small body can behave oddly with some accessories.

## Starting numbers

Starting points to test.

| Thing | Start with |
| --- | --- |
| Smallest scale | 0.2 of normal |
| Visible change | Every stage, clearly felt every 5 |
| Jump gap | About 60 to 80% of the longest possible at that size |
| Speed gain version | Cap near 80 to 100 studs/s on courses |
| Stages at launch | 60 |
| Camera zoom | Closer as the body shrinks |

## Map and interface

- Build each stage at the size it will be played, and test it at exactly that stage.
- Put familiar objects nearby, such as a book or a chair, so size reads.
- Show the current state as a number with a small picture.
- Make the next section visible from the current one.
- Mark recommended stats at the start of speed rooms.

## Money

This genre sells skips, coils, trails, extra jumps, pets or multipliers for the speed version and gift versions of skips. See `references/games.md`. A skip is a developer product that advances one stage (`roblox-developer-products`). Coils can break a shrink course, so decide per stage whether tools are allowed. Random pets or charms bought with Robux need shown odds (`roblox-paid-random-items`).

## Common mistakes

- The twist is only visual and the stages ignore it.
- Stats saved as numbers that cannot be rebalanced.
- Parts too small to see on a phone.
- Speed so high that players overshoot everything.
- The same section repeated with new colors.

## Test before launch

- Finish every stage at its real stats with no purchases.
- Reset mid-stage and rejoin. Size and speed must match.
- Touch a far checkpoint. Nothing should change.
- Try the smallest stage with a tall avatar.

## Related skills

`roblox-obby`, `roblox-characters`, `roblox-camera`, `roblox-difficulty-chart-obby`, `roblox-player-data`, `roblox-anti-cheat`

## Official docs

- [Model class](https://create.roblox.com/docs/reference/engine/classes/Model)
- [Humanoid class](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
