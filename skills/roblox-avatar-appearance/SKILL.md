---
name: roblox-avatar-appearance
description: Change outfits, accessories, scales and body colors with HumanoidDescription, and build avatar shops or NPC looks. Use for morphs, uniforms, outfit previews or loading a user's avatar.
license: MIT
metadata:
  category: characters
---

# Avatar appearance

Everything about a look lives in a `HumanoidDescription`. Get one, change it, apply it on the server.

```luau
local Players = game:GetService("Players")

local function wear(player: Player, change: (HumanoidDescription) -> ())
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	local ok, err = pcall(function()
		local description = humanoid:GetAppliedDescription()
		change(description)
		humanoid:ApplyDescriptionAsync(description)
	end)
	if not ok then
		warn("could not change outfit:", err)
	end
end

local function makeNpcFrom(userId: number, at: CFrame): Model?
	local ok, model = pcall(function()
		local description = Players:GetHumanoidDescriptionFromUserIdAsync(userId)
		return Players:CreateHumanoidModelFromDescriptionAsync(description, Enum.HumanoidRigType.R15)
	end)
	if not ok then
		return nil
	end
	model:PivotTo(at)
	model.Parent = workspace
	return model
end

Players.PlayerAdded:Connect(function(player)
	player.CharacterAppearanceLoaded:Connect(function()
		wear(player, function(description)
			description.HeightScale = 1.05
		end)
	end)
end)
print(makeNpcFrom)
```

- Apply after `CharacterAppearanceLoaded`, or the player's own avatar overwrites the change.
- For permanent uniforms, use `player:LoadCharacterWithHumanoidDescriptionAsync(description)` when spawning.
- **Morphs into a non-human**: set a custom model as `player.Character`, with a `Humanoid`, a `HumanoidRootPart` as `PrimaryPart`, and an `Animate` script.
- **Letting players buy what they try on**: use `MarketplaceService:PromptPurchase`, or `PromptBulkPurchase` for several items.
- Offer a "use my avatar" option. Players care about their looks.
- Preview outfits on a rig in a `ViewportFrame` on the client rather than changing the real character on every click.

## Related skills

`roblox-characters`, `roblox-ugc-accessories`

## Official docs

- [Character appearance](https://create.roblox.com/docs/characters/appearance)
- [Avatar Editor Service](https://create.roblox.com/docs/players/avatar-editor)
- [Avatar Inspect Menu](https://create.roblox.com/docs/players/avatar-inspect-menu)
