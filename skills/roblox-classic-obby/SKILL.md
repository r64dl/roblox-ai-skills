---
name: roblox-classic-obby
description: Build a long classic or mega obby with hundreds of stages in themed worlds, server-checked progress, stage select, streaming and a fair skip. Use for mega obbies, easy obbies or themed stage courses.
license: MIT
metadata:
  category: games-obby
---

# Classic and mega obbies

The promise is simple: one more stage. A mega obby works when every stage is readable at a glance, failing costs seconds and the number on screen keeps rising.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. World planning, stage data and controls are in `references/design.md`.

Basic checkpoint and obstacle rules are in `roblox-obby`. This skill covers what changes when there are hundreds of stages.

## Core loop

1. See the next platform and the next checkpoint.
2. Try, fall, respawn within two seconds.
3. Clear it, hear a sound, watch the stage number tick up.
4. Every ten or twenty stages, reach a new look or idea.
5. Leave at any point and return to exactly that stage.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Mega obby | Endless numbers | Save and stage variety |
| Easy themed course | Feeling good at it | Forgiving jumps, one strong theme |
| One-vehicle obby | A fresh feel | Vehicle handling |
| Calm obby | Sounds and views | Smooth rhythm, no tricks |
| Endless | Personal record | Generator fairness |

## Build order

1. Ten stages, saved progress, instant respawn.
2. Watch five new players and fix where they stall.
3. The progress code below, then world one of 40 stages.
4. A stage counter, percent and world badges (`roblox-badges`).
5. Stage select and a skip product (`roblox-developer-products`).
6. More worlds, turned into updates.

## The key system

With hundreds of checkpoints, one server loop checking each player against only their next stage is simple and hard to fool. It also records time, so impossible runs are refused.

```luau
-- ServerScriptService/Progress.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

-- workspace.Checkpoints holds persistent invisible parts named "1", "2", "3" ...
local checkpoints = workspace:WaitForChild("Checkpoints")
local select = Instance.new("RemoteEvent")
select.Name = "SelectStage"
select.Parent = ReplicatedStorage

local MIN_STAGE_SECONDS = 1.5
local reachedAt: { [Player]: number } = {}

local function checkpoint(stage: number): BasePart?
	local part = checkpoints:FindFirstChild(tostring(stage))
	return if part and part:IsA("BasePart") then part else nil
end

local function goTo(player: Player, stage: number)
	local character = player.Character
	local part = checkpoint(stage)
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if character and part and root and root:IsA("BasePart") then
		root.AssemblyLinearVelocity = Vector3.zero
		character:PivotTo(part.CFrame + Vector3.new(0, 4, 0))
		reachedAt[player] = os.clock()
	end
end

local function check(player: Player)
	-- "Stage" is loaded by your data service: the highest checkpoint reached
	local stage = player:GetAttribute("Stage")
	local character = player.Character
	if typeof(stage) ~= "number" or not character then
		return
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local nextPart = checkpoint(stage + 1)
	if not humanoid or humanoid.Health <= 0 or not nextPart then
		return
	end
	local offset = nextPart.CFrame:PointToObjectSpace(character:GetPivot().Position)
	local half = nextPart.Size / 2
	if math.abs(offset.X) > half.X or math.abs(offset.Z) > half.Z or offset.Y < 0 or offset.Y > 8 then
		return
	end
	local now = os.clock()
	if now - (reachedAt[player] or 0) < MIN_STAGE_SECONDS then
		return
	end
	reachedAt[player] = now
	player:SetAttribute("Stage", stage + 1)
	player:SetAttribute("Viewing", stage + 1)
end

select.OnServerEvent:Connect(function(player: Player, stage: unknown)
	local best = player:GetAttribute("Stage")
	if typeof(stage) ~= "number" or typeof(best) ~= "number" or stage % 1 ~= 0 then
		return
	end
	if stage < 0 or stage > best or os.clock() - (reachedAt[player] or 0) < 2 then
		return
	end
	player:SetAttribute("Viewing", stage)
	goTo(player, stage)
end)

local function watch(player: Player)
	player.CharacterAdded:Connect(function(character)
		character:WaitForChild("HumanoidRootPart")
		task.wait()
		local stage = player:GetAttribute("Viewing") or player:GetAttribute("Stage")
		if typeof(stage) == "number" then
			goTo(player, stage)
		end
	end)
end

Players.PlayerAdded:Connect(watch)
for _, player in Players:GetPlayers() do
	watch(player)
end
Players.PlayerRemoving:Connect(function(player)
	reachedAt[player] = nil
end)

while true do
	task.wait(0.1)
	for _, player in Players:GetPlayers() do
		check(player)
	end
end
```

Keep checkpoints deep enough that a running player cannot cross one between two checks, about 6 studs or more. Spawn a new player on stage 0 with a normal spawn location.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Stages at launch | 60 to 120 |
| Seconds per early stage | 5 to 15 |
| Gap in early jumps | 5 to 7 studs |
| New idea or theme | Every 10 to 20 stages |
| Breather | An easy stage after each hard one |
| Offer a skip | After 8 to 10 falls on one stage |
| Server size | 12 to 30 |

## Map and interface

- Spawn looking down stage 1, with the first jump in view.
- Winding or spiral layouts keep later worlds visible from earlier ones.
- Checkpoints share one bright look and a number.
- Show stage, total and percent. Add a stage select with world names.

## Money

Passes seen here: speed, gravity and jump coils, double jump, a flying carpet, trails and a portable checkpoint. A skip stage developer product is the usual consumable. Gear that changes movement should not feed timed leaderboards, so keep a separate clean board.

## Common mistakes

- Progress lost on leaving.
- Hard stages early. Most players meet only the first twenty.
- Invisible or misleading parts in a course sold as easy.
- Purchase prompts that appear while the player is jumping.
- The whole map loaded at once.

## Test before launch

- Teleport a test character to the last checkpoint and confirm no progress.
- Rejoin mid-world.
- Play every stage on touch.
- Run a world with coils and without.

## Related skills

`roblox-obby`, `roblox-player-data`, `roblox-level-design`, `roblox-streaming`, `roblox-developer-products`, `roblox-badges`

## Official docs

- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Developer products](https://create.roblox.com/docs/production/monetization/developer-products)
- [Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)
