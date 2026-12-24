---
name: roblox-physics-constraints
description: Build moving things with constraints, forces and assemblies, including doors, elevators, ropes, springs and moving platforms. Use for physical mechanisms or to replace deprecated BodyMovers.
license: MIT
metadata:
  category: physics
---

# Physics constraints

## Assemblies

Parts joined by `WeldConstraint`, `Weld` or `Motor6D` form one assembly and move as one body. If any part is anchored, the whole assembly is. Read and set velocity on the assembly (`AssemblyLinearVelocity`). Set `Massless` on decorations so they do not affect handling.

## Pick a constraint

| Build | Use |
| --- | --- |
| Swinging door, wheel | `HingeConstraint` (Servo for a set angle, Motor for spin) |
| Elevator, sliding door | `PrismaticConstraint` (Servo) |
| Suspension | `SpringConstraint` with `CylindricalConstraint` |
| Rope, chandelier | `RopeConstraint`, `RodConstraint` |
| Ragdoll joint | `BallSocketConstraint` |
| Push at a set speed | `LinearVelocity` |
| Hold a position | `AlignPosition` |
| Face a direction | `AlignOrientation` |
| Constant force (hover, wind) | `VectorForce` |
| Single kick | `part:ApplyImpulse(direction * mass)` |

These replace `BodyVelocity`, `BodyPosition`, `BodyGyro` and friends.

## Platform that carries players

Tweening an anchored part's CFrame does not carry characters reliably. Drive an unanchored part instead:

```luau
local platform = script.Parent :: BasePart
local START = platform.Position
local TRAVEL = Vector3.new(0, 30, 0)
local PERIOD = 8

local attachment = Instance.new("Attachment")
attachment.Parent = platform

local mover = Instance.new("AlignPosition")
mover.Mode = Enum.PositionAlignmentMode.OneAttachment
mover.Attachment0 = attachment
mover.MaxForce = math.huge
mover.Responsiveness = 50
mover.Position = START
mover.Parent = platform

local keepUpright = Instance.new("AlignOrientation")
keepUpright.Mode = Enum.OrientationAlignmentMode.OneAttachment
keepUpright.Attachment0 = attachment
keepUpright.RigidityEnabled = true
keepUpright.CFrame = platform.CFrame.Rotation
keepUpright.Parent = platform

platform.Anchored = false
platform:SetNetworkOwner(nil) -- keep it on the server

while platform.Parent do
	local wave = (1 - math.cos(os.clock() * 2 * math.pi / PERIOD)) / 2
	mover.Position = START + TRAVEL * wave
	task.wait()
end
```

## Problems

- **Jitter**: network ownership is changing hands, or two constraints disagree.
- **Falls apart**: parts were unanchored before welding. Weld first, then unanchor.
- **Too weak**: raise `MaxForce` or `MaxTorque`. Force needed to hover is mass × `workspace.Gravity`.
- **Tunnels through walls**: the object is too fast for its size. Use raycasts for bullets.
- Default gravity is 196.2 studs per second squared.

## Related skills

`roblox-network-ownership`, `roblox-vehicles`, `roblox-ui-animation`

## Official docs

- [Physics](https://create.roblox.com/docs/physics)
- [Mechanical constraints](https://create.roblox.com/docs/physics/mechanical-constraints)
- [Mover constraints](https://create.roblox.com/docs/physics/mover-constraints)
- [Assemblies](https://create.roblox.com/docs/physics/assemblies)
