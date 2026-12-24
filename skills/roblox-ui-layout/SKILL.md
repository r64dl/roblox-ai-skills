---
name: roblox-ui-layout
description: Build Roblox menus, HUDs and screens that fit every device, with scale sizing, layouts and constraints. Use when creating any ScreenGui or when UI looks wrong on phones or TVs.
license: MIT
metadata:
  category: ui
---

# Ui layout

## Sizing rules

- `UDim2.new(xScale, xOffset, yScale, yOffset)`. Scale is a share of the parent. Offset is pixels.
- Panels: scale, with a `UISizeConstraint` for minimum and maximum, and `UIAspectRatioConstraint` for anything with a fixed shape.
- Padding, strokes and corners: offset.
- Set `AnchorPoint` to the corner you are positioning from. Centered means `AnchorPoint` (0.5, 0.5) with `Position` (0.5, 0, 0.5, 0).
- Let `UIListLayout`, `UIGridLayout` and `UIPadding` place children. Do not hand-place lists.
- Use `AutomaticSize` for text and lists of unknown length, and `UIFlexItem` for a child that should fill the rest.

```luau
-- LocalScript: a centered panel with a scrolling list
local Players = game:GetService("Players")
local playerGui = Players.LocalPlayer:WaitForChild("PlayerGui")

local gui = Instance.new("ScreenGui")
gui.Name = "Shop"
gui.ResetOnSpawn = false
gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling

local panel = Instance.new("Frame")
panel.AnchorPoint = Vector2.new(0.5, 0.5)
panel.Position = UDim2.fromScale(0.5, 0.5)
panel.Size = UDim2.fromScale(0.8, 0.7)
panel.BackgroundColor3 = Color3.fromRGB(28, 30, 38)
panel.Parent = gui

local limit = Instance.new("UISizeConstraint")
limit.MaxSize = Vector2.new(720, 520)
limit.Parent = panel

local corner = Instance.new("UICorner")
corner.CornerRadius = UDim.new(0, 12)
corner.Parent = panel

local list = Instance.new("ScrollingFrame")
list.Size = UDim2.fromScale(1, 1)
list.BackgroundTransparency = 1
list.CanvasSize = UDim2.new()
list.AutomaticCanvasSize = Enum.AutomaticSize.Y
list.ScrollBarThickness = 6
list.Parent = panel

local layout = Instance.new("UIListLayout")
layout.Padding = UDim.new(0, 8)
layout.SortOrder = Enum.SortOrder.LayoutOrder
layout.Parent = list

for index = 1, 12 do
	local row = Instance.new("TextButton")
	row.LayoutOrder = index
	row.Size = UDim2.new(1, -12, 0, 56)
	row.Text = `Item {index}`
	row.TextSize = 20
	row.Font = Enum.Font.GothamMedium
	row.Parent = list
end

gui.Parent = playerGui
```

## Screen edges

- Leave the top bar and notch clear. Keep `ScreenInsets` at its safe default, and use fullscreen insets only for backgrounds.
- On phones the bottom left is the thumbstick and the bottom right is jump. Put buttons along the sides or the top.

## Behavior

- Use `button.Activated`. It works for mouse, touch and gamepad. `MouseButton1Click` does not cover everything.
- Set `ResetOnSpawn = false` for menus, or they rebuild and lose state on each death.
- UI displays state and asks for actions. It never decides prices or ownership.
- Fade a whole panel with `CanvasGroup.GroupTransparency`.
- Only one large menu open at a time, with an obvious close button.

## Related skills

`roblox-ui-design`, `roblox-cross-platform`, `roblox-ui-styling`, `roblox-ui-animation`

## Official docs

- [User interface](https://create.roblox.com/docs/ui)
- [Position and size UI objects](https://create.roblox.com/docs/ui/position-and-size)
- [List and flex layouts](https://create.roblox.com/docs/ui/list-flex-layouts)
- [On-screen UI containers](https://create.roblox.com/docs/ui/on-screen-containers)
- [Size modifiers and constraints](https://create.roblox.com/docs/ui/size-modifiers)
