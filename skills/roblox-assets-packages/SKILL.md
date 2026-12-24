---
name: roblox-assets-packages
description: Manage images, audio, meshes, animations and packages, including uploads, permissions and team reuse. Use when assets do not load, are used in many places, or belong to the wrong owner.
license: MIT
metadata:
  category: tools
---

# Assets packages

## Content strings

`rbxassetid://123` for an uploaded asset. Thumbnails: `rbxthumb://type=Avatar&id=USER_ID&w=150&h=150`. An image has a different id from the decal made from it. If a decal id shows nothing in code, use the image id from the Properties window.

## Permissions

- Upload to the owner of the game. For a group game, that is the group.
- Audio, animations, meshes and others may be private. If Output says an asset is not authorized, share it with the game on Creator Hub, or upload it to the right owner.
- New uploads wait for moderation and can show blank for a while.

## Packages

Convert repeated models (lamps, doors, UI components) into Packages. Edit one, publish, and update the copies. Turn on automatic updates for safe ones. Use configurable attributes for differences rather than changing copies. Keep important ones manual, and test first.

## Loading

```luau
local ContentProvider = game:GetService("ContentProvider")

local function preload(items: { Instance }): number
	local failed = 0
	ContentProvider:PreloadAsync(items, function(_, status)
		if status ~= Enum.AssetFetchStatus.Success then
			failed += 1
		end
	end)
	return failed
end

print(preload({}))
```

Preload only what appears in the first seconds: menu images, the main sounds, first animations.

## Order

- Names such as `Icon_Sword`, `SFX_Hit_Heavy`, `Tex_Brick_Normal`.
- One shared module holds asset ids. Never spread bare numbers through scripts.
- Keep the source files (`.blend`, `.psd`) outside Roblox, in version control or cloud storage.
- Record the source and license of each thing you did not make.
- Creator Store models: read all scripts before use, and delete those you do not need.

## Related skills

`roblox-building`, `roblox-materials-textures`, `roblox-blender-pipeline`, `roblox-prop-kits`

## Official docs

- [Assets](https://create.roblox.com/docs/projects/assets)
- [Packages](https://create.roblox.com/docs/projects/assets/packages)
- [Asset privacy](https://create.roblox.com/docs/projects/assets/privacy)
- [Toolbox](https://create.roblox.com/docs/projects/assets/toolbox)
