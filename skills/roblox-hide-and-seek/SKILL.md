---
name: roblox-hide-and-seek
description: Build hide and seek or prop hunt with server-run disguises, fair seeker tags, hiding maps, taunts and role rotation. Use for classic seek, object morphs, paint-to-blend games or monster hunts.
license: MIT
metadata:
  category: games-party
---

# Hide and seek and prop hunt

Everyone already knows the rules, so the game lives in the spaces. A great round has one hider laughing in plain sight while a seeker walks past twice.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Map design, paint disguises and controls are in `references/design.md`.

## Core loop

1. Roles are drawn. The seeker waits in a closed room.
2. Hiders get 20 to 45 seconds to find a spot.
3. The seeker searches. Hiders sit tight, move or tease.
4. Found players join the seekers or spectate.
5. Reveal everyone's spots, pay rewards, swap roles.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Classic | Clever real spots | Maps full of nooks |
| Prop hunt | Being a teapot | Prop variety and fit |
| Paint to blend | Craft and pride | Paint tool and surfaces |
| Shrink or creature | New places to fit | Scale and climbing |
| Monster hunt | Fear | Sound and sight |

## Build order

1. One room, one seeker, tags by distance. Play with friends.
2. Phases and role rotation (`roblox-round-system`).
3. Disguises or the paint tool.
4. Taunts, spectating and the end reveal.
5. Coins and cosmetics (`roblox-player-data`).
6. More maps, which matter more than more features.

## The key system

The server owns roles, disguises and tags. A hider may only copy props you placed in a list. A seeker's click is checked for distance and walls, and wrong guesses cost time, so clicking everything does not work.

Put models with a PrimaryPart in `ReplicatedStorage.Props`. Your round script sets each player's `Role` attribute to `Hider` or `Seeker`.

```luau
-- ServerScriptService/Disguise.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local props = ReplicatedStorage:WaitForChild("Props")
local remote = Instance.new("RemoteEvent")
remote.Name = "HideAndSeek"
remote.Parent = ReplicatedStorage

local lastAction: { [Player]: number } = {}
local lockedUntil: { [Player]: number } = {}

local function disguise(character: Model, root: BasePart, name: string)
	local template = props:FindFirstChild(name)
	if not template or not template:IsA("Model") or not template.PrimaryPart then
		return
	end
	local old = character:FindFirstChild("Disguise")
	if old then
		old:Destroy()
	end
	local prop = template:Clone()
	prop.Name = "Disguise"
	local primary = prop.PrimaryPart
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not primary or not humanoid then
		return
	end
	for _, item in character:GetDescendants() do
		if item:IsA("BasePart") then
			item.Transparency = 1
		elseif item:IsA("Decal") then
			item.Transparency = 1
		end
	end
	local _, size = prop:GetBoundingBox()
	local drop = root.Size.Y / 2 + humanoid.HipHeight - size.Y / 2
	prop:PivotTo(root.CFrame * CFrame.new(0, -drop, 0))
	for _, item in prop:GetDescendants() do
		if item:IsA("BasePart") then
			item.Anchored = false
			item.CanCollide = false
			item.Massless = true
			local weld = Instance.new("WeldConstraint")
			weld.Part0 = root
			weld.Part1 = item
			weld.Parent = item
		end
	end
	humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
	prop.Parent = character
end

local function seek(player: Player, root: BasePart, target: Instance)
	local model = target:FindFirstAncestorOfClass("Model")
	while model and not Players:GetPlayerFromCharacter(model) do
		model = model:FindFirstAncestorOfClass("Model")
	end
	local victim = model and Players:GetPlayerFromCharacter(model)
	local part = if target:IsA("BasePart") then target else nil
	if not part or (part.Position - root.Position).Magnitude > 14 then
		return
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { root.Parent :: Instance }
	local hit = workspace:Raycast(root.Position, part.Position - root.Position, params)
	if hit and hit.Instance ~= part and not (model and hit.Instance:IsDescendantOf(model)) then
		return -- something is in the way
	end
	if victim and victim:GetAttribute("Role") == "Hider" then
		victim:SetAttribute("Role", "Seeker")
		local disguiseModel = (model :: Model):FindFirstChild("Disguise")
		if disguiseModel then
			disguiseModel:Destroy()
		end
		victim:LoadCharacterAsync() -- returns a visible body
		player:SetAttribute("Found", (tonumber(player:GetAttribute("Found")) or 0) + 1)
	else
		lockedUntil[player] = os.clock() + 3 -- wrong guess
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	local now = os.clock()
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not character or not root or not root:IsA("BasePart") or now - (lastAction[player] or 0) < 0.5 then
		return
	end
	lastAction[player] = now
	local role = player:GetAttribute("Role")
	if action == "Disguise" and role == "Hider" and typeof(value) == "string" then
		disguise(character, root, value)
	elseif action == "Tag" and role == "Seeker" and typeof(value) == "Instance" then
		if now >= (lockedUntil[player] or 0) and value:IsDescendantOf(workspace) then
			seek(player, root, value)
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	lastAction[player], lockedUntil[player] = nil, nil
end)
```

Disguise parts need `CanQuery` left on so seekers can click them. A cheating client can still read where hiders stand, because positions replicate. Keep rewards small and check streaks.

## Starting numbers

Starting points to test.

| Thing | Start with |
| --- | --- |
| Hide time | 30 s |
| Seek time | 120 to 180 s |
| Seekers | 1 per 6 to 8 players |
| Tag range | 14 studs |
| Wrong guess penalty | 3 s |
| Forced taunt | Every 30 s in the last minute |

## Map and interface

- Fill rooms with many copies of each prop, or a disguise stands out.
- Offer high, low, inside and in-plain-sight spots.
- Show time, hiders left and your role. No map dots.
- End with a camera tour of the best spots.

## Money

Sales here are mostly seeker chance, taunts, skins, pets, prop or paint extras and votes. See `references/games.md`. Selling a higher seeker chance takes the role from others, so keep it modest. Gadgets that reveal hiders or make hiders invisible spoil the core game.

## Common mistakes

- Props that float or clip and give themselves away.
- One perfect spot that always wins.
- Found players with nothing to do.
- Name tags above hiders.
- A seeker who waits alone for three minutes.

## Test before launch

- Have the seeker click through walls and from far away.
- Become every prop on stairs and in corners.
- Leave as the only seeker mid-round. Choose a new one.
- Join mid-round and spectate.

## Related skills

`roblox-round-system`, `roblox-raycasting`, `roblox-collision-groups`, `roblox-level-design`, `roblox-secure-remotes`, `roblox-player-data`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
