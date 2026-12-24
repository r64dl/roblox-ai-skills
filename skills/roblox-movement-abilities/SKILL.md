---
name: roblox-movement-abilities
description: Add sprint, double jump, dash, wall climb, slide or glide with stamina and cooldowns. Use for custom movement or parkour mechanics.
license: MIT
metadata:
  category: characters
---

# Movement abilities

The player's client owns their character, so run movement there for zero delay, and check limits on the server.

For larger sets of abilities, look at Roblox's Character Controller Library, where abilities are modules with start and run conditions. It is evolving, so confirm its status in the docs.

## Double jump and dash

```luau
-- StarterCharacterScripts (LocalScript)
local UserInputService = game:GetService("UserInputService")
local character = script.Parent :: Model
local humanoid = character:WaitForChild("Humanoid") :: Humanoid
local root = character:WaitForChild("HumanoidRootPart") :: BasePart

local MAX_EXTRA_JUMPS = 1
local DASH_SPEED, DASH_COOLDOWN = 70, 1.5
local extraJumps, airborneAt, lastDash = 0, 0, -math.huge

humanoid.StateChanged:Connect(function(_, state)
	if state == Enum.HumanoidStateType.Landed then
		extraJumps = 0
	elseif state == Enum.HumanoidStateType.Freefall then
		airborneAt = os.clock()
	end
end)

UserInputService.JumpRequest:Connect(function() -- covers keyboard, touch and gamepad
	local falling = humanoid:GetState() == Enum.HumanoidStateType.Freefall
	if falling and os.clock() - airborneAt > 0.15 and extraJumps < MAX_EXTRA_JUMPS then
		extraJumps += 1
		airborneAt = os.clock()
		humanoid:ChangeState(Enum.HumanoidStateType.Jumping)
	end
end)

local function dash()
	if os.clock() - lastDash < DASH_COOLDOWN or humanoid.Health <= 0 then
		return
	end
	lastDash = os.clock()
	local direction = if humanoid.MoveDirection.Magnitude > 0.1 then humanoid.MoveDirection else root.CFrame.LookVector
	root:ApplyImpulse(direction * DASH_SPEED * root.AssemblyMass)
end

UserInputService.InputBegan:Connect(function(input, processed)
	if not processed and (input.KeyCode == Enum.KeyCode.Q or input.KeyCode == Enum.KeyCode.ButtonB) then
		dash()
	end
end)
```

## Making it feel good

- **Coyote time**: allow a jump for about 0.1 seconds after leaving a ledge.
- **Input buffer**: remember a press for 0.1 seconds and use it when it becomes legal.
- Add FOV change, a trail, a sound and a pose on the first frame.
- Give phones a visible button. Double jump should work from the normal jump button.

## Server side

If a dash grants invulnerability or damage, the client only requests it. The server keeps its own cooldown and timing. Allow for legitimate dashes in any speed check.

## Related skills

`roblox-input`, `roblox-anti-cheat`, `roblox-animation`

## Official docs

- [Characters](https://create.roblox.com/docs/characters)
- [Character Controller Library](https://create.roblox.com/docs/characters/character-controller-library)
- [CCL quick start](https://create.roblox.com/docs/characters/character-controller-library/quick-start)
- [Input](https://create.roblox.com/docs/input)
