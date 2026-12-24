---
name: roblox-localization
description: Translate a game with automatic translation, localization tables, text keys and layouts that survive longer words. Use when adding languages or when text shows untranslated.
license: MIT
metadata:
  category: publishing
---

# Localization

## Quick start

On Creator Hub, set the source language, turn on automatic text capture and automatic translation for the languages your players use (see demographics). Correct the important strings by hand: name, description, buttons, tutorial.

## In code

```luau
local LocalizationService = game:GetService("LocalizationService")
local Players = game:GetService("Players")

local translator: Translator?
task.spawn(function()
	local ok, result = pcall(function()
		return LocalizationService:GetTranslatorForPlayerAsync(Players.LocalPlayer)
	end)
	translator = if ok then result else nil
end)

local function text(key: string, fallback: string, arguments: { [string]: any }?): string
	if translator then
		local current = translator
		local ok, result = pcall(function()
			return current:FormatByKey(key, arguments)
		end)
		if ok then
			return result
		end
	end
	return fallback
end

print(text("Shop_Buy", "Buy for 50", { price = 50 }))
```

In the table: `Shop_Buy` with source `Buy for {price:int}`.

## Rules

- Whole sentences with named slots. `"You have " .. n .. " coins"` cannot be translated well, because word order differs.
- Give context for short words. "Play" can mean start or a piece of music.
- Leave 30 to 50% more room, and use wrapping or automatic size. German and Russian run long.
- Use a font that supports the script. Check Thai, Arabic, Japanese and Korean.
- No text in images. If you must, upload an image per language.
- Turn `AutoLocalize` off on labels with player names or numbers only.
- The server sends keys and values (`"BossDefeated", { name = "Golem" }`), and each client translates.
- Test in Studio with the player emulator, choosing another language and region.

## Related skills

`roblox-ui-layout`, `roblox-accessibility`

## Official docs

- [Localization](https://create.roblox.com/docs/production/localization)
- [Localize with scripting](https://create.roblox.com/docs/production/localization/localize-with-scripting)
- [Automatic translation](https://create.roblox.com/docs/production/localization/automatic-translations)
