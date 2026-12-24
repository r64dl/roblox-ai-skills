---
name: roblox-procedural-animation
description: Animate with code using IKControl, Motor6D transforms, springs, tilting, head look and foot placement. Use for aiming, looking at targets, weapon sway, recoil or reactive motion.
license: MIT
metadata:
  category: characters
---

# Procedural animation

## Head looks at a target

```luau
local function lookAt(character: Model, target: BasePart): IKControl
	local humanoid = character:FindFirstChildOfClass("Humanoid") :: Humanoid
	local control = Instance.new("IKControl")
	control.Type = Enum.IKControlType.LookAt
	control.ChainRoot = character:FindFirstChild("UpperTorso")
	control.EndEffector = character:FindFirstChild("Head")
	control.Target = target
	control.SmoothTime = 0.15
	control.Weight = 0.8
	control.Parent = humanoid
	return control
end

print(lookAt)
```

Use `Type = Position` or `Transform` to put a hand on a door handle or a two-handed weapon grip. Point `Target` at an attachment you can move, and tween `Weight` from 0 to 1 to blend in.

## Spring for sway and recoil

```luau
--!strict
local Spring = {}
Spring.__index = Spring

type Fields = { position: Vector3, velocity: Vector3, target: Vector3, frequency: number, damping: number }
export type Spring = typeof(setmetatable({} :: Fields, Spring))

function Spring.new(frequency: number, damping: number): Spring
	return setmetatable({
		position = Vector3.zero,
		velocity = Vector3.zero,
		target = Vector3.zero,
		frequency = frequency,
		damping = damping, -- 1 settles without overshoot, lower bounces
	}, Spring)
end

function Spring.step(self: Spring, dt: number): Vector3
	local omega = self.frequency * 2 * math.pi
	local steps = math.max(1, math.ceil(dt / (1 / 120))) -- substeps keep it stable at low frame rates
	local h = dt / steps
	for _ = 1, steps do
		local acceleration = (self.target - self.position) * omega * omega - self.velocity * 2 * self.damping * omega
		self.velocity += acceleration * h
		self.position += self.velocity * h
	end
	return self.position
end

return Spring
```

Add to `velocity` for a kick (recoil, landing), and change `target` for a lean.

## Notes

- Write `Motor6D.Transform` in `RunService.PreSimulation`, after the Animator has run. Written earlier, it is overwritten.
- These changes are local. Send only the input (a look angle) through an `UnreliableRemoteEvent` about 10 times per second and let each client animate the others.
- Skip procedural work for characters that are far away or off screen.

## Related skills

`roblox-animation`, `roblox-cframe-math`, `roblox-fps-viewmodel`

## Official docs

- [Inverse Kinematics](https://create.roblox.com/docs/animation/inverse-kinematics)
- [Procedural animation](https://create.roblox.com/docs/animation/procedural-animation)
