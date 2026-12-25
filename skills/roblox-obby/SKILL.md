---
name: roblox-obby
description: Build obstacle courses with checkpoints, saved stages, kill bricks, skips and a good difficulty curve. Use for obbies, towers or parkour maps.
license: MIT
metadata:
  category: genres
---

# Obby

## Checkpoints

Put checkpoint parts in `workspace.Checkpoints`, named by number, with a `Stage` attribute. Only the next stage in order counts.

```luau
local Players = game:GetService("Players")
local checkpoints = workspace:WaitForChild("Checkpoints")
local byStage: { [number]: BasePart } = {}

local function register(part: Instance)
	local stage = part:GetAttribute("Stage")
	if not part:IsA("BasePart") or typeof(stage) ~= "number" then
		return
	end
	byStage[stage] = part
	part.Touched:Connect(function(hit)
		local player = hit.Parent and Players:GetPlayerFromCharacter(hit.Parent)
		local character = player and player.Character
		if not player or not character then
			return
		end
		if stage ~= (player:GetAttribute("Stage") or 0) + 1 then
			return -- in order only, which stops teleporting to the end
		end
		if (character:GetPivot().Position - part.Position).Magnitude > part.Size.Magnitude / 2 + 12 then
			return
		end
		player:SetAttribute("Stage", stage) -- the data service saves this
	end)
end

for _, part in checkpoints:GetChildren() do
	register(part)
end

local function onCharacter(player: Player, character: Model)
	character:WaitForChild("HumanoidRootPart")
	task.wait() -- let the default spawn finish first
	local spot = byStage[player:GetAttribute("Stage") or 0]
	if spot then
		character:PivotTo(spot.CFrame + Vector3.new(0, 4, 0))
	end
end

Players.PlayerAdded:Connect(function(player)
	player.CharacterAdded:Connect(function(character)
		onCharacter(player, character)
	end)
end)
```

Wait for saved data before the first spawn, or players start at stage 0.

## Obstacle rules

- Default jump: 7.2 studs high, and a gap of about 10 studs is comfortable. 12 or more is hard. Measure in play.
- Teach alone and safely, then repeat, then combine.
- Raise difficulty in waves, with an easy stage after each hard one.
- Kill parts share one look everywhere. Never disguise them.
- A stage should take 10 to 30 seconds, and respawning should cost under 2.
- Moving parts run on a fixed cycle that the player can watch first. Move them on the client using server time, so they look smooth and match for all.

## Retention and money

Stage counter and percent on the HUD, a badge every 10 to 25 stages, a skip-stage product offered after repeated deaths, a rebirth with cosmetics, daily or weekly courses, and time trials with ghosts.

## Go deeper

Forty real games with numbers and links are in `references/games.md`. For one exact style, open: `roblox-classic-obby`, `roblox-tower-obby`, `roblox-difficulty-chart-obby`, `roblox-teamwork-obby`, `roblox-troll-tower`, `roblox-escape-obby`, `roblox-parkour`, `roblox-auto-runner`.

## Related skills

`roblox-attributes-tags`, `roblox-player-data`, `roblox-level-design`, `roblox-developer-products`

## Official docs

- [Design games on Roblox](https://create.roblox.com/docs/production/game-design)
- [Rewarded Video Playbook: Obbies](https://create.roblox.com/docs/production/promotion/rewarded-video-playbooks/obby)
