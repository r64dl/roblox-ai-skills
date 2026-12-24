---
name: roblox-camera
description: Script custom cameras, including over-the-shoulder, top-down, side-scroller, cutscenes, shake and FOV effects. Use when replacing or adjusting the default camera.
license: MIT
metadata:
  category: input
---

# Camera

Cameras are client only. Set `CameraType` to `Scriptable`, and update after the character has moved.

```luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local player = Players.LocalPlayer
local camera = workspace.CurrentCamera
local STEP = "TopDownCamera"
local OFFSET = Vector3.new(0, 40, 22)
local focus = Vector3.zero

local function start()
	camera.CameraType = Enum.CameraType.Scriptable
	RunService:BindToRenderStep(STEP, Enum.RenderPriority.Camera.Value + 1, function(dt)
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
		if root then
			focus = focus:Lerp(root.Position, 1 - math.exp(-10 * dt)) -- same at any frame rate
			camera.CFrame = CFrame.lookAt(focus + OFFSET, focus)
		end
	end)
end

local function stop()
	RunService:UnbindFromRenderStep(STEP)
	camera.CameraType = Enum.CameraType.Custom
end

start()
print(stop)
```

## Recipes

- **Over the shoulder**: keep the default camera and set `Humanoid.CameraOffset = Vector3.new(2, 0.5, 0)`, with a zoom limit through `Player.CameraMaxZoomDistance`.
- **First person**: `player.CameraMode = Enum.CameraMode.LockFirstPerson`.
- **Side-scroller**: a fixed offset on one axis, and restrict movement to a plane.
- **Avoid walls**: raycast from focus to camera, and move the camera in to the hit point minus 0.5 studs.
- **Shake**: keep a `trauma` value from 0 to 1 that decays. Offset by `trauma ^ 2` times noise. Rotate more than you move, and respect reduced motion.
- **Speed**: tween `FieldOfView` from 70 to 80 or 85.

## Problems

- The camera snaps back: the default script still runs, because `CameraType` was reset on respawn. Set it again on `CharacterAdded`.
- It jitters: you updated in `Heartbeat`. Use `BindToRenderStep`.
- The world pops in: streaming follows the character, not the camera. For distant shots, request streaming or add a replication focus.

## Related skills

`roblox-cframe-math`, `roblox-fps-viewmodel`, `roblox-cutscenes`

## Official docs

- [Customize the camera](https://create.roblox.com/docs/workspace/camera)
- [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera)
