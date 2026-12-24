---
name: roblox-input
description: Handle keyboard, mouse, touch and gamepad with the Input Action System, UserInputService or ContextActionService. Use when binding controls, adding mobile buttons, or fixing input that fires while typing.
license: MIT
metadata:
  category: input
---

# Input

Prefer the **Input Action System** for new work. An `InputContext` groups actions, an `InputAction` is something like "Sprint", and `InputBinding` objects map hardware to it. One action then works on every device, and bindings can be shown and remapped.

```luau
-- Client: build one action with three bindings
local Players = game:GetService("Players")
local player = Players.LocalPlayer

local context = Instance.new("InputContext")
context.Name = "PlayContext"
context.Priority = 2000

local sprint = Instance.new("InputAction")
sprint.Name = "Sprint"
sprint.Type = Enum.InputActionType.Bool
sprint.Parent = context

for _, keyCode in { Enum.KeyCode.LeftShift, Enum.KeyCode.ButtonL3 } do
	local binding = Instance.new("InputBinding")
	binding.KeyCode = keyCode
	binding.Parent = sprint
end

local function addTouchButton(button: GuiButton)
	local binding = Instance.new("InputBinding")
	binding.UIButton = button
	binding.Parent = sprint
end

local function setSpeed(speed: number)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.WalkSpeed = speed
	end
end

sprint.Pressed:Connect(function()
	setSpeed(24)
end)
sprint.Released:Connect(function()
	setSpeed(16)
end)

context.Parent = player
print(addTouchButton)
```

## Action types

`Bool` (jump, fire), `Direction1D` (throttle), `Direction2D` (move, look), `Direction3D` (flight), `ViewportPosition` (pointer). For held analog input, poll `action:GetState()` each frame, because `StateChanged` fires only on change.

## Contexts

Switch by toggling `Enabled`: driving, menu, building. A context with `Sink` on and a higher `Priority` blocks the same keys in lower ones, which stops a menu's E key from also opening a door.

## Older APIs

- `UserInputService.InputBegan`: always return when `gameProcessedEvent` is true, or keys fire while the player types in chat.
- `ContextActionService:BindAction` can create a mobile button. Unbind it when finished.
- Avoid `Player:GetMouse()` in new code.

## Aim at the world from the screen

```luau
local UserInputService = game:GetService("UserInputService")

local function pointerHit(params: RaycastParams): RaycastResult?
	local camera = workspace.CurrentCamera
	local position = UserInputService:GetMouseLocation()
	local ray = camera:ViewportPointToRay(position.X, position.Y)
	return workspace:Raycast(ray.Origin, ray.Direction * 1000, params)
end

print(pointerHit)
```

Raw input never leaves the client. Send the resulting action, and let the server judge it.

## Related skills

`roblox-cross-platform`, `roblox-camera`, `roblox-server-authority`

## Official docs

- [Input](https://create.roblox.com/docs/input)
- [Input Action System](https://create.roblox.com/docs/input/input-action-system)
- [Gamepad input](https://create.roblox.com/docs/input/gamepad)
- [Mobile input](https://create.roblox.com/docs/input/mobile)
