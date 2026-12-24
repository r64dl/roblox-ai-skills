---
name: roblox-projectiles
description: Simulate arrows, rockets, grenades and spells with travel time, gravity and accurate hits. Use when physics bullets lag, pass through walls, or look choppy.
license: MIT
metadata:
  category: systems
---

# Projectiles

Do not use unanchored parts for fast projectiles. Simulate the math on the server with a ray per step, and let each client draw its own smooth visual from the same starting values.

```luau
-- Shared module
local RunService = game:GetService("RunService")
local Projectile = {}

export type Shot = {
	position: Vector3,
	velocity: Vector3,
	gravity: Vector3,
	life: number,
	params: RaycastParams,
	onStep: ((Vector3, Vector3) -> ())?,
	onHit: ((RaycastResult) -> ())?,
}
local active: { Shot } = {}

function Projectile.fire(shot: Shot)
	table.insert(active, shot)
end

RunService.Heartbeat:Connect(function(dt)
	for index = #active, 1, -1 do
		local shot = active[index]
		local move = shot.velocity * dt + shot.gravity * (0.5 * dt * dt)
		local hit = workspace:Raycast(shot.position, move, shot.params)
		shot.velocity += shot.gravity * dt
		shot.position = if hit then hit.Position else shot.position + move
		shot.life -= dt
		if shot.onStep then
			shot.onStep(shot.position, shot.velocity)
		end
		if hit or shot.life <= 0 then
			active[index] = active[#active] -- swap remove
			active[#active] = nil
			if hit and shot.onHit then
				shot.onHit(hit)
			end
		end
	end
end)

return Projectile
```

- **Server**: `onHit` applies damage. **Clients**: receive origin, velocity and shooter, run the same shot, and use `onStep` to move a visual and `onHit` for the effect.
- The shooter's client starts its visual immediately. The server ignores the client's opinion about hits.
- Thick projectiles: use `workspace:Spherecast(position, radius, move, params)`.
- **Explosions**: find humanoids in a radius with an overlap query, count each once, reduce damage with distance, and raycast to check cover.
- **Homing**: turn the velocity toward the target by a limited angle per second, so it can be dodged.
- **Launch to hit a point** in time `t`: `velocity = (target - origin) / t - gravity * t / 2`, with `gravity` as a vector such as `Vector3.new(0, -196.2, 0)`.
- **Pooling**: reuse visual parts once you have hundreds per minute.

## Related skills

`roblox-guns-hitscan`, `roblox-vfx`, `roblox-secure-remotes`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
