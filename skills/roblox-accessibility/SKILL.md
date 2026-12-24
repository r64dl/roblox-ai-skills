---
name: roblox-accessibility
description: Make games usable for more players, covering contrast, color blindness, text size, motion, captions and controls. Use when designing UI, effects, audio cues or a settings menu.
license: MIT
metadata:
  category: ui
---

# Accessibility

## Respect system settings

```luau
local GuiService = game:GetService("GuiService")

local function applyPreferences()
	local reduceMotion = GuiService.ReducedMotionEnabled
	local transparency = GuiService.PreferredTransparency -- multiply panel transparency by this
	local textSize = GuiService.PreferredTextSize
	print(reduceMotion, transparency, textSize)
end

for _, name in { "ReducedMotionEnabled", "PreferredTransparency", "PreferredTextSize" } do
	GuiService:GetPropertyChangedSignal(name):Connect(applyPreferences)
end
applyPreferences()
```

## Checklist

- **Color is never the only signal.** Add an icon, shape or word. Team colors: blue and orange work better than red and green.
- **Contrast**: about 4.5 to 1 for body text, 3 to 1 for large text.
- **Text**: at least 16 pixels on phones, and containers that grow with larger text settings.
- **Sound cues have a visual pair**, such as a direction indicator for footsteps. Caption spoken dialogue.
- **Flashing**: never more than three flashes per second. Offer a setting that removes flashes and camera shake.
- **Holding**: offer toggle instead of hold for sprint, aim and crouch.
- **Rapid tapping**: allow holding the button instead.
- **Timing**: let players extend or turn off time limits outside competitive modes.
- **Remapping**: Input Action System bindings can be changed at runtime.
- **Reading**: short sentences and simple words. Many players are young or not reading in their first language.

Most of these help everyone: captions in a noisy room, high contrast in sunlight, large targets on a bus.

## Related skills

`roblox-ui-design`, `roblox-settings-menu`, `roblox-localization`

## Official docs

- [Accessibility guidelines](https://create.roblox.com/docs/production/publishing/accessibility)
