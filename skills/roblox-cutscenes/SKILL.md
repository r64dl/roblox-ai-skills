---
name: roblox-cutscenes
description: Create cutscenes, intros and cinematic camera moves with skip support and safe cleanup. Use for story scenes, boss entrances, trailers or map flyovers.
license: MIT
metadata:
  category: input
---

# Cutscenes

Place camera points as invisible anchored parts, named in order, and play them on the client.

```luau
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")
local camera = workspace.CurrentCamera

type Shot = { cframe: CFrame, seconds: number, fov: number?, cut: boolean? }

local function play(shots: { Shot }, isSkipped: () -> boolean)
	local player = Players.LocalPlayer
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	local previousType, previousFov = camera.CameraType, camera.FieldOfView
	camera.CameraType = Enum.CameraType.Scriptable
	if root then
		root.Anchored = true
	end

	local ok, err = pcall(function()
		for _, shot in shots do
			if isSkipped() then
				break
			end
			if shot.cut then
				camera.CFrame = shot.cframe
			end
			local tween = TweenService:Create(camera, TweenInfo.new(shot.seconds, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut), {
				CFrame = shot.cframe,
				FieldOfView = shot.fov or 70,
			})
			tween:Play()
			local finishAt = os.clock() + shot.seconds
			while os.clock() < finishAt and not isSkipped() do
				task.wait()
			end
			tween:Cancel()
		end
	end)

	-- always restore, even after an error
	camera.CameraType, camera.FieldOfView = previousType, previousFov
	if root then
		root.Anchored = false
	end
	if not ok then
		warn(err)
	end
end

print(play)
```

- Always offer Skip after the first second, and remember who has seen it.
- Keep the first-join intro under 10 seconds. New players leave during long ones.
- Protect the player on the server while they watch, with a time limit. Do not trust the client to say when it ended.
- Call `RequestStreamAroundAsync` for far locations before the scene.
- Hide the HUD, add letterbox bars, and bring both back at the end.
- Mix cuts and slow moves. A good shot lasts 2 to 4 seconds and shows one thing.

## Related skills

`roblox-camera`, `roblox-dialogue`, `roblox-streaming`

## Official docs

- [Customize the camera](https://create.roblox.com/docs/workspace/camera)
- [UI animation/tweens](https://create.roblox.com/docs/ui/animation)
