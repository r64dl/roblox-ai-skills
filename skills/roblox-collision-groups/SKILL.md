---
name: roblox-collision-groups
description: Decide what collides with what using collision groups, CanCollide, CanTouch and CanQuery. Use for player pass-through, team doors, one-way barriers, or touch events that misfire.
license: MIT
metadata:
  category: physics
---

# Collision groups

| Property | Effect when false |
| --- | --- |
| `CanCollide` | Things pass through |
| `CanTouch` | No `Touched` events, and cheaper |
| `CanQuery` | Raycasts and overlaps ignore it (needs `CanCollide` false) |

## Players pass through each other

```luau
local PhysicsService = game:GetService("PhysicsService")
local Players = game:GetService("Players")

PhysicsService:RegisterCollisionGroup("Characters")
PhysicsService:CollisionGroupSetCollidable("Characters", "Characters", false)

local function assign(item: Instance)
	if item:IsA("BasePart") then
		item.CollisionGroup = "Characters"
	end
end

local function onCharacter(character: Model)
	character.DescendantAdded:Connect(assign)
	for _, item in character:GetDescendants() do
		assign(item)
	end
end

Players.PlayerAdded:Connect(function(player)
	player.CharacterAdded:Connect(onCharacter)
	if player.Character then
		onCharacter(player.Character)
	end
end)
```

- There is a maximum of 32 groups, including `Default`. Groups describe kinds of things, not single players.
- **VIP or team door**: put allowed characters in a group that ignores the door group. For per-player doors, set `CanCollide` on that client only, and remember that exploiters can do the same. Check access on the server for anything valuable.
- **Two specific parts**: use `NoCollisionConstraint`.
- `Touched` needs at least one part that is not anchored, or a character walking into it. For "who is standing in this zone", query with `GetPartBoundsInBox` every 0.2 seconds. It is more reliable than pairing `Touched` with `TouchEnded`.

## Related skills

`roblox-raycasting`, `roblox-physics-constraints`

## Official docs

- [Collisions](https://create.roblox.com/docs/workspace/collisions)
