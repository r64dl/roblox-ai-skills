---
name: roblox-settings-menu
description: Build a settings menu for music, effects, graphics, controls and privacy that saves and applies instantly. Use when adding player options.
license: MIT
metadata:
  category: systems
---

# Settings menu

```luau
-- Shared definition: the server validates with it, the client draws from it
--!strict
type Setting = { kind: "Toggle" | "Slider" | "Choice", default: any, min: number?, max: number?, choices: { string }? }
local Settings: { [string]: Setting } = {
	Music = { kind = "Slider", default = 0.5, min = 0, max = 1 },
	Effects = { kind = "Slider", default = 1, min = 0, max = 1 },
	CameraShake = { kind = "Toggle", default = true },
	OtherPets = { kind = "Choice", default = "All", choices = { "All", "Friends", "None" } },
}

local function validate(name: unknown, value: unknown): boolean
	if typeof(name) ~= "string" then
		return false
	end
	local setting = Settings[name]
	if not setting then
		return false
	end
	if setting.kind == "Toggle" then
		return typeof(value) == "boolean"
	elseif setting.kind == "Slider" then
		return typeof(value) == "number" and value >= (setting.min or 0) and value <= (setting.max or 1)
	end
	return typeof(value) == "string" and table.find(setting.choices or {}, value) ~= nil
end

return { Settings = Settings, validate = validate }
```

- Apply on the client immediately. Send to the server only when the player releases the slider or closes the menu.
- Load defaults first, then saved values, so new settings work for old players.
- Worth including: music, effects, camera shake, flashing effects, other players' effects or pets, sprint toggle or hold, trade requests, and text size.
- Do not add a graphics quality switch that fights the engine's automatic scaling. A "reduce effects" toggle for your own particles is fine.
- Include "Reset to defaults". Group items under Audio, Gameplay, Interface and Social.

## Related skills

`roblox-accessibility`, `roblox-player-data`, `roblox-audio`, `roblox-ui-layout`

## Official docs

- [UI drag detectors](https://create.roblox.com/docs/ui/ui-drag-detectors)
- [Accessibility guidelines](https://create.roblox.com/docs/production/publishing/accessibility)
