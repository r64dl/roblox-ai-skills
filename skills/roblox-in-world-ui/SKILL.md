---
name: roblox-in-world-ui
description: Create proximity prompts, billboard and surface GUIs, name tags, health bars, damage numbers and 3D item previews. Use when UI should live in the game world.
license: MIT
metadata:
  category: ui
---

# In world ui

| Need | Use |
| --- | --- |
| "Press E to open" | `ProximityPrompt` (works on every input type) |
| Label above something | `BillboardGui` |
| Screen on a wall | `SurfaceGui` |
| 3D item inside a menu | `ViewportFrame` |
| Outline on an object | `Highlight` |

## Prompt handled on the server

```luau
local ServerStorage = game:GetService("ServerStorage")
local prompt = script.Parent :: ProximityPrompt
prompt.ActionText = "Open"
prompt.ObjectText = "Chest"
prompt.HoldDuration = 0.4
prompt.MaxActivationDistance = 10

prompt.Triggered:Connect(function(player)
	local character = player.Character
	local holder = prompt.Parent :: BasePart
	if not character or (character:GetPivot().Position - holder.Position).Magnitude > 16 then
		return -- exploiters can trigger prompts from anywhere
	end
	print(player.Name, "opened the chest", ServerStorage)
end)
```

## Damage numbers (client)

```luau
local TweenService = game:GetService("TweenService")
local Debris = game:GetService("Debris")

local function showDamage(at: Vector3, amount: number)
	local anchor = Instance.new("Attachment")
	anchor.WorldPosition = at
	anchor.Parent = workspace.Terrain
	local gui = Instance.new("BillboardGui")
	gui.Size = UDim2.fromOffset(80, 40)
	gui.AlwaysOnTop = true
	gui.StudsOffsetWorldSpace = Vector3.new(math.random() * 2 - 1, 1, 0)
	local label = Instance.new("TextLabel")
	label.Size = UDim2.fromScale(1, 1)
	label.BackgroundTransparency = 1
	label.TextScaled = true
	label.TextColor3 = Color3.fromRGB(255, 220, 80)
	label.TextStrokeTransparency = 0.3
	label.Text = tostring(math.round(amount))
	label.Parent = gui
	gui.Parent = anchor
	local info = TweenInfo.new(0.7, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)
	TweenService:Create(gui, info, { StudsOffsetWorldSpace = gui.StudsOffsetWorldSpace + Vector3.new(0, 3, 0) }):Play()
	TweenService:Create(label, info, { TextTransparency = 1, TextStrokeTransparency = 1 }):Play()
	Debris:AddItem(anchor, 0.8)
end

print(showDamage)
```

## Notes

- Set `BillboardGui.MaxDistance`, and size in scale to shrink with distance or in offset to stay constant.
- For buttons on a `SurfaceGui`, keep it in `PlayerGui` and set `Adornee`, or the client's clicks may not register.
- A `ViewportFrame` needs its own `Camera` set in `CurrentCamera`. It has limited lighting. Do not put dozens in one scrolling list.
- At most 255 `Highlight` objects show at once, disabled ones count too, and each costs rendering time. Use them for the focused item, not for everything.
- Hide the default name display with `Humanoid.DisplayDistanceType` when drawing custom tags.

## Related skills

`roblox-ui-layout`, `roblox-secure-remotes`, `roblox-performance`

## Official docs

- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
- [In-game UI containers](https://create.roblox.com/docs/ui/in-experience-containers)
- [Viewport frames](https://create.roblox.com/docs/ui/viewport-frames)
