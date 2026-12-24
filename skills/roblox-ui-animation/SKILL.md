---
name: roblox-ui-animation
description: Add tweens, springs, transitions, hover and press feedback, counters and reward pop-ups to UI and parts. Use when an interface feels stiff or a tween misbehaves.
license: MIT
metadata:
  category: ui
---

# Ui animation

## Timing

| Motion | Seconds | Easing |
| --- | --- | --- |
| Hover | 0.08 to 0.12 | Quad Out |
| Press | 0.05 in, 0.15 out | Back Out |
| Panel open | 0.2 to 0.3 | Back Out or Quint Out |
| Panel close | 0.12 to 0.18 | Quad In |
| Reward pop | 0.4 | Elastic or Back Out |

Closing is faster than opening. Anything a player sees 100 times a session should be near instant.

```luau
local TweenService = game:GetService("TweenService")

local function addFeedback(button: GuiButton)
	local scale = Instance.new("UIScale") -- scales without disturbing layouts
	scale.Parent = button
	local function to(value: number, seconds: number, style: Enum.EasingStyle)
		TweenService:Create(scale, TweenInfo.new(seconds, style, Enum.EasingDirection.Out), { Scale = value }):Play()
	end
	button.MouseEnter:Connect(function()
		to(1.05, 0.1, Enum.EasingStyle.Quad)
	end)
	button.MouseLeave:Connect(function()
		to(1, 0.1, Enum.EasingStyle.Quad)
	end)
	button.InputBegan:Connect(function(input)
		if input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch then
			to(0.94, 0.05, Enum.EasingStyle.Quad)
		end
	end)
	button.InputEnded:Connect(function()
		to(1, 0.15, Enum.EasingStyle.Back)
	end)
end

local function countTo(label: TextLabel, from: number, target: number, seconds: number)
	local value = Instance.new("NumberValue")
	value.Value = from
	local connection = value.Changed:Connect(function(current)
		label.Text = tostring(math.round(current))
	end)
	local tween = TweenService:Create(value, TweenInfo.new(seconds, Enum.EasingStyle.Quad), { Value = target })
	tween.Completed:Once(function()
		connection:Disconnect()
		label.Text = tostring(target)
		value:Destroy()
	end)
	tween:Play()
end

print(addFeedback, countTo)
```

## Facts

- Starting a tween cancels an earlier one on the same property. `Completed` still fires for the cancelled one, so check `PlaybackState`.
- Tween `UIScale`, not `Size`, inside a layout.
- Tween world objects on the client. Doing it on the server sends every step over the network and looks choppy.
- Do not hide the screen's main action behind an animation. Let players tap through reward sequences.
- When `GuiService.ReducedMotionEnabled` is true, use fades instead of movement and shaking.

## Related skills

`roblox-ui-design`, `roblox-vfx`, `roblox-accessibility`

## Official docs

- [UI animation/tweens](https://create.roblox.com/docs/ui/animation)
- [TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService)
