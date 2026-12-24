---
name: roblox-fps-viewmodel
description: Create first-person arms and weapon viewmodels with sway, bobbing, aiming and recoil. Use for first-person shooters or tools seen up close.
license: MIT
metadata:
  category: systems
---

# Fps viewmodel

A viewmodel is a separate local model of arms and weapon that follows the camera. Other players see a different, third-person weapon on the character.

```luau
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local camera = workspace.CurrentCamera

local HIP = CFrame.new(0.6, -0.7, -1.2)
local AIM = CFrame.new(0, -0.42, -0.8)
local viewmodel = (ReplicatedStorage.Viewmodels.Rifle :: Model):Clone()
for _, part in viewmodel:GetDescendants() do
	if part:IsA("BasePart") then
		part.CanCollide, part.CanQuery, part.CanTouch, part.CastShadow = false, false, false, false
	end
end
viewmodel.Parent = camera

local offset, sway, walk, recoil = HIP, Vector2.zero, 0, 0
local aiming = false

UserInputService.InputBegan:Connect(function(input, processed)
	if not processed and input.UserInputType == Enum.UserInputType.MouseButton2 then
		aiming = true
	end
end)
UserInputService.InputEnded:Connect(function(input)
	if input.UserInputType == Enum.UserInputType.MouseButton2 then
		aiming = false
	end
end)

local function kick(amount: number)
	recoil += amount
end

RunService:BindToRenderStep("Viewmodel", Enum.RenderPriority.Camera.Value + 1, function(dt)
	local ease = 1 - math.exp(-14 * dt)
	offset = offset:Lerp(if aiming then AIM else HIP, ease)
	camera.FieldOfView += ((if aiming then 55 else 70) - camera.FieldOfView) * ease

	local delta = UserInputService:GetMouseDelta()
	sway = sway:Lerp(Vector2.new(math.clamp(-delta.X, -20, 20), math.clamp(-delta.Y, -20, 20)) * 0.002, ease)

	local subject = camera.CameraSubject
	local speed = if subject and subject:IsA("Humanoid") then subject.MoveDirection.Magnitude else 0
	walk += dt * speed * 9
	local bobSize = if aiming then 0.01 else 0.05
	local bob = CFrame.new(math.cos(walk) * bobSize * speed, math.abs(math.sin(walk)) * bobSize * speed, 0)

	recoil *= math.exp(-12 * dt)
	viewmodel:PivotTo(camera.CFrame * offset * bob * CFrame.Angles(sway.Y + recoil, sway.X, 0) * CFrame.new(0, 0, recoil))
end)

print(kick)
```

- The model's `PrimaryPart` or pivot should sit where the eye would be, so offsets are easy to tune.
- Anchor only the root. Join the other parts with `Motor6D` so animations play through an `AnimationController` with an `Animator`.
- Cast bullets from the camera and draw tracers from the muzzle. Otherwise shots miss the crosshair.
- Clipping into walls: raycast forward and pull the weapon back when close.
- Remove it on death and on unequip, and reset FOV.

## Related skills

`roblox-guns-hitscan`, `roblox-procedural-animation`, `roblox-camera`, `roblox-hero-weapons`

## Official docs

- [Customize the camera](https://create.roblox.com/docs/workspace/camera)
- [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera)
