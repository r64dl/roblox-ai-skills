---
name: roblox-cross-platform
description: Make games work well on phone, tablet, PC, console and VR, covering controls, safe areas and performance targets. Use when adapting a PC-first game or before release.
license: MIT
metadata:
  category: ui
---

# Cross platform

A large share of Roblox players are on phones. Design the main loop for thumbs first, then add precision for mouse and gamepad.

## Detect input, not device

```luau
local UserInputService = game:GetService("UserInputService")

local function refresh()
	local input = UserInputService.PreferredInput
	local hint = if input == Enum.PreferredInput.Touch
		then "Tap to attack"
		elseif input == Enum.PreferredInput.Gamepad then "Press X to attack"
		else "Click to attack"
	print(hint)
end

UserInputService:GetPropertyChangedSignal("PreferredInput"):Connect(refresh)
refresh()
```

Players switch in the middle of a session: a phone with a controller, a laptop with touch. Do not use `TouchEnabled` alone to mean "phone".

## Touch

- Buttons at least 44 to 48 pixels, with 8 pixels between them.
- Keep the thumbstick (bottom left) and jump (bottom right) zones clear. Put action buttons in an arc around jump.
- No hover-only information, and no required right-click or keyboard.
- Two thumbs means at most two things at once. Add aim assist or auto-fire where precision matters.
- Test in landscape on a small phone.

## Gamepad and console

- Every menu must be usable with the D-pad. Set `GuiService.SelectedObject` when a menu opens, and clear it when it closes.
- B closes, A confirms. Show button icons with `UserInputService:GetImageForKeyCode`.
- The player sits about 3 meters away, so text should be larger, and stay inside the TV-safe area.
- Turn off the default chat window layout for console players, and complete the content questionnaire.

## Weak hardware

Test on an actual cheap phone. Studio's emulator does not reproduce its memory or speed. Use streaming, keep textures small, and limit particles.

## Release check

- [ ] The first five minutes played on touch only
- [ ] The same on gamepad only
- [ ] The smallest phone and a wide monitor
- [ ] Prompts change when the input changes

## Related skills

`roblox-input`, `roblox-ui-layout`, `roblox-performance`, `roblox-vr`

## Official docs

- [Cross-platform development](https://create.roblox.com/docs/projects/cross-platform)
- [Mobile input](https://create.roblox.com/docs/input/mobile)
- [Console development guidelines](https://create.roblox.com/docs/production/publishing/console-guidelines)
- [Adaptive design guidelines](https://create.roblox.com/docs/production/publishing/adaptive-design)
