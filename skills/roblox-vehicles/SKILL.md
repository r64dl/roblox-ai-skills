---
name: roblox-vehicles
description: Build cars, boats, planes and other rideable vehicles with seats, springs and good handling. Use when adding or fixing vehicles that flip, slide, lag or feel heavy.
license: MIT
metadata:
  category: physics
---

# Vehicles

## Two designs

| | Constraint wheels | Raycast hover chassis |
| --- | --- | --- |
| Feel | Realistic | Arcade, stable |
| Parts | Hinges, springs, cylinders | One body and visual wheels |
| Best for | Offroad, sandbox | Racing, phones, many cars |

## Essentials for both

- Low, heavy chassis. Put mass near the ground, and make everything decorative `Massless`.
- The driver's client owns the vehicle. A `VehicleSeat` hands over ownership when someone sits.
- Read `seat.ThrottleFloat` and `seat.SteerFloat`. They already handle keyboard, touch and gamepad.
- Reduce the steering angle as speed rises, or it will flip.
- Set the model to `Atomic` streaming.

```luau
-- Client, while seated: arcade drive on a hovering chassis
local RunService = game:GetService("RunService")

local function drive(seat: VehicleSeat, body: BasePart)
	local params = RaycastParams.new()
	params.FilterDescendantsInstances = { seat:FindFirstAncestorOfClass("Model") or seat }
	local RIDE, STIFFNESS, DAMPING = 3, 60, 8 -- studs, spring, damper (per unit mass)
	local TOP_SPEED, GRIP = 90, 6

	return RunService.PreSimulation:Connect(function(dt)
		local mass = body.AssemblyMass
		local force = Vector3.zero
		local grounded = false
		for _, corner in { Vector3.new(-3, 0, -5), Vector3.new(3, 0, -5), Vector3.new(-3, 0, 5), Vector3.new(3, 0, 5) } do
			local origin = body.CFrame:PointToWorldSpace(corner)
			local hit = workspace:Raycast(origin, -body.CFrame.UpVector * RIDE * 1.6, params)
			if hit then
				grounded = true
				local compression = RIDE * 1.6 - hit.Distance
				local velocity = body:GetVelocityAtPosition(origin):Dot(body.CFrame.UpVector)
				local push = math.max(0, compression * STIFFNESS - velocity * DAMPING) * mass / 4
				body:ApplyImpulseAtPosition(body.CFrame.UpVector * push * dt, origin)
			end
		end
		if grounded then
			local look, right = body.CFrame.LookVector, body.CFrame.RightVector
			local velocity = body.AssemblyLinearVelocity
			force += look * (seat.ThrottleFloat * TOP_SPEED - velocity:Dot(look)) * 1.5
			force -= right * velocity:Dot(right) * GRIP -- sideways grip
			body:ApplyImpulse(force * mass * dt)
			local turn = -seat.SteerFloat * 2 * math.clamp(velocity:Dot(look) / 25, -1, 1)
			body.AssemblyAngularVelocity = Vector3.new(body.AssemblyAngularVelocity.X, turn, body.AssemblyAngularVelocity.Z)
		end
	end)
end

print(drive)
```

Treat the numbers as starting points and expose them as attributes for tuning.

## Around the car

- Spawn from the server with a limit of one per player, and destroy it when they leave.
- Offer a flip-back button when the up vector points down for 2 seconds.
- Check speed on the server and reset impossible values.
- Add FOV widening, wind sound and engine pitch tied to speed. They create more speed than raw numbers do.

## Related skills

`roblox-network-ownership`, `roblox-racing`, `roblox-camera`

## Official docs

- [Mechanical constraints](https://create.roblox.com/docs/physics/mechanical-constraints)
- [VehicleSeat](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat)
