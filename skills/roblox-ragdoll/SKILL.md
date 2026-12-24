---
name: roblox-ragdoll
description: Make characters go limp on death, knockback or stun, and stand up again. Use for ragdoll deaths, tripping, or physical knockback.
license: MIT
metadata:
  category: characters
---

# Ragdoll

Replace each limb's `Motor6D` with a `BallSocketConstraint` while limp, then turn the motors back on.

```luau
local Ragdoll = {}

local function eachMotor(character: Model, callback: (Motor6D) -> ())
	for _, item in character:GetDescendants() do
		if item:IsA("Motor6D") and item.Name ~= "Root" and item.Name ~= "RootJoint" then
			callback(item)
		end
	end
end

function Ragdoll.setup(character: Model) -- once per spawn, on the server
	local humanoid = character:FindFirstChildOfClass("Humanoid") :: Humanoid
	humanoid.BreakJointsOnDeath = false
	eachMotor(character, function(motor)
		local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
		a0.CFrame, a1.CFrame = motor.C0, motor.C1
		a0.Parent, a1.Parent = motor.Part0, motor.Part1
		local socket = Instance.new("BallSocketConstraint")
		socket.Name = "RagdollSocket"
		socket.Attachment0, socket.Attachment1 = a0, a1
		socket.LimitsEnabled, socket.TwistLimitsEnabled = true, true
		socket.UpperAngle = 60
		socket.Enabled = false
		socket.Parent = motor.Parent
	end)
end

function Ragdoll.set(character: Model, limp: boolean)
	eachMotor(character, function(motor)
		motor.Enabled = not limp
	end)
	for _, item in character:GetDescendants() do
		if item:IsA("BallSocketConstraint") and item.Name == "RagdollSocket" then
			item.Enabled = limp
		end
	end
	character:SetAttribute("Ragdolled", limp)
end

return Ragdoll
```

The owning client must also change the humanoid state, because it controls it. Watch the attribute in a character LocalScript: when limp, call `humanoid:ChangeState(Enum.HumanoidStateType.Physics)`. When recovering, use `GettingUp`.

- Turn limb `CanCollide` on during the ragdoll, or the body sinks through the floor. The Humanoid resets it, so set it after the state change.
- Knockback: `root:ApplyImpulse(direction * root.AssemblyMass * 50)` after going limp. If a client owns the character, apply it on that client.
- Clean up dead bodies after a few seconds, and limit how many exist.

## Related skills

`roblox-physics-constraints`, `roblox-melee-combat`

## Official docs

- [BallSocket](https://create.roblox.com/docs/physics/constraints/ball-socket)
- [Characters](https://create.roblox.com/docs/characters)
