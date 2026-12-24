---
name: roblox-characters
description: Work with player characters, Humanoids, respawning, death, health and spawn logic. Use when changing speed or health, custom spawning, reacting to death, or when character scripts break after respawn.
license: MIT
metadata:
  category: characters
---

# Characters

## Lifecycle

`PlayerAdded`, then `CharacterAdded` (parts may still be loading), then `CharacterAppearanceLoaded`, then `Humanoid.Died`, then after `Players.RespawnTime` a **new** character. Every reference to the old character, humanoid or root part is now dead. Get them again on each `CharacterAdded`.

```luau
local Players = game:GetService("Players")

local function onCharacter(player: Player, character: Model)
	local humanoid = character:WaitForChild("Humanoid", 10) :: Humanoid?
	if not humanoid then
		return
	end
	humanoid.MaxHealth = 150
	humanoid.Health = 150
	humanoid.WalkSpeed = 18

	humanoid.Died:Once(function()
		local tag = humanoid:FindFirstChild("creator") :: ObjectValue?
		local killer = tag and tag.Value
		print(player.Name, "was defeated by", killer and killer.Name or "the world")
	end)
end

local function onPlayer(player: Player)
	player.CharacterAdded:Connect(function(character)
		onCharacter(player, character)
	end)
	if player.Character then
		onCharacter(player, player.Character)
	end
end

Players.PlayerAdded:Connect(onPlayer)
for _, player in Players:GetPlayers() do
	task.spawn(onPlayer, player)
end
```

## Know these

- `humanoid:TakeDamage(n)` respects `ForceField`. Setting `Health` directly does not.
- Change health on the server. A client's change to its own `WalkSpeed` does take effect for its own movement, so check speed on the server.
- To control spawning, turn off `Players.CharacterAutoLoads` and call `player:LoadCharacterAsync()` when ready.
- Move with `character:PivotTo(cf)`. Setting `Head` or `Torso` position kills or breaks the rig.
- Use `humanoid:GetState()` and `ChangeState`. Disable unused states with `SetStateEnabled` on NPCs to save time.
- `HipHeight` controls the distance from the ground. Wrong values make custom rigs float or sink.
- Prefer R15. Check `humanoid.RigType` if both rigs are allowed, because part names differ.
- Use an attribute or a table of modifiers for speed, and compute the final value in one place. Two buffs that each set `WalkSpeed` will overwrite one another.

## Related skills

`roblox-movement-abilities`, `roblox-events-cleanup`, `roblox-avatar-appearance`

## Official docs

- [Characters](https://create.roblox.com/docs/characters)
- [Character appearance](https://create.roblox.com/docs/characters/appearance)
- [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
