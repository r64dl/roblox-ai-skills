---
name: roblox-vr
description: Build or adapt games for VR headsets with comfort, hand interaction and readable UI. Use for VR-first games or adding VR support.
license: MIT
metadata:
  category: design
---

# Vr

## Hands and head (client)

```luau
local VRService = game:GetService("VRService")
local RunService = game:GetService("RunService")
local camera = workspace.CurrentCamera

local function worldCFrame(userCFrame: Enum.UserCFrame): CFrame
	local offset = VRService:GetUserCFrame(userCFrame)
	local scale = camera.HeadScale
	return camera.CFrame * (offset.Rotation + offset.Position * scale)
end

if VRService.VREnabled then
	RunService.PreRender:Connect(function()
		local rightHand = worldCFrame(Enum.UserCFrame.RightHand)
		local hit = workspace:Raycast(rightHand.Position, rightHand.LookVector * 30)
		if hit then
			-- highlight what the player points at
		end
	end)
end
```

## Comfort first

- Never move or turn the camera without the player's action. No shake, no FOV change, no cutscene moves. Fade to black and cut.
- Offer teleport movement as well as smooth, and stepped turning. Keep the vignette option.
- A steady frame rate matters more than graphics. Test on a standalone headset.
- Keep a stable horizon and constant speed, without sudden acceleration.

## Interface

- Screen-fixed UI feels bad. Put panels in the world on a `SurfaceGui`, 2 to 4 meters away and slightly below eye level, or on the wrist.
- Large text and large targets. Pointing hands tremble.
- Do not require reading while moving.

## Interaction

- Generous grab distance, with a highlight before the grab and vibration on it.
- Support sitting players. Nothing important on the floor or above the head.
- Hand positions come from the client. The server must check reach and speed.
- Mixed servers: VR players aim differently from mouse players, so balance or separate competitive modes.

Under the server authority model, avatar gestures behave differently. See its documentation.

## Related skills

`roblox-cross-platform`, `roblox-camera`, `roblox-performance`

## Official docs

- [VR guidelines](https://create.roblox.com/docs/production/publishing/vr-guidelines)
- [VRService](https://create.roblox.com/docs/reference/engine/classes/VRService)
