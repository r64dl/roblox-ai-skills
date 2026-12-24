---
name: roblox-cframe-math
description: Position, rotate and aim things with CFrame, Vector3 and basic trigonometry. Use for offsets, facing a target, orbits, grids, arcs, smooth motion or fixing objects that rotate wrongly.
license: MIT
metadata:
  category: world
---

# Cframe math

A CFrame is a position plus a rotation. `A * B` means "start at A, then move by B in A's own directions". Order matters.

| Goal | Code |
| --- | --- |
| 5 studs in front | `cf * CFrame.new(0, 0, -5)` (forward is -Z) |
| 5 studs up in the world | `cf + Vector3.new(0, 5, 0)` |
| Turn 90° in place | `cf * CFrame.Angles(0, math.rad(90), 0)` |
| Face a target | `CFrame.lookAt(from, target)` |
| World to local | `cf:PointToObjectSpace(point)` |
| Offset between two | `a:ToObjectSpace(b)`, reapplied with `a * offset` |
| Blend | `a:Lerp(b, alpha)` |
| Move a whole model | `model:PivotTo(cf)` |

## Vector essentials

- Distance is `(a - b).Magnitude`. Direction is `(b - a).Unit`, which is NaN when the points are equal, so guard it.
- `a:Dot(b)` of two unit vectors is 1 facing the same way, 0 sideways, -1 opposite. Field of view check: `look:Dot(toTarget) > math.cos(math.rad(45))`.
- `a:Cross(b)` gives the perpendicular direction.

```luau
-- Even circle of points, facing the center
local function circle(center: Vector3, radius: number, count: number): { CFrame }
	local result = table.create(count)
	for index = 1, count do
		local angle = (index / count) * 2 * math.pi
		local position = center + Vector3.new(math.cos(angle), 0, math.sin(angle)) * radius
		result[index] = CFrame.lookAt(position, center)
	end
	return result
end

-- Smoothing that behaves the same at any frame rate
local function smooth(current: number, target: number, speed: number, dt: number): number
	return target + (current - target) * math.exp(-speed * dt)
end

print(#circle(Vector3.zero, 10, 8), smooth(0, 1, 10, 1 / 60))
```

## Mistakes

- Forgetting `math.rad`. `CFrame.Angles` takes radians.
- Setting `Position` on one part of a model and leaving the rest behind. Use `PivotTo`.
- Looking straight up with `CFrame.lookAt`, where the default up vector is parallel. Pass another up vector.
- Lerping with a fixed 0.1 every frame, which runs faster at 120 FPS.

## Related skills

`roblox-raycasting`, `roblox-camera`

## Official docs

- [CFrames](https://create.roblox.com/docs/workspace/cframes)
- [CFrame](https://create.roblox.com/docs/reference/engine/datatypes/CFrame)
- [Vector3](https://create.roblox.com/docs/reference/engine/datatypes/Vector3)
