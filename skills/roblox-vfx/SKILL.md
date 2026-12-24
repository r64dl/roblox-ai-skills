---
name: roblox-vfx
description: Create particle effects, beams, trails, explosions, impacts and magic with good timing and performance. Use for ability effects, hit feedback, auras or environmental effects.
license: MIT
metadata:
  category: audio-visual
---

# Vfx

## Structure of an impact

1. **Anticipation** (0.1 to 0.3 s): glow gathers, a small inward pull.
2. **Contact** (1 to 3 frames): a bright flash, the biggest shape.
3. **Burst** (0.2 to 0.4 s): sparks, a ring, debris moving fast and slowing down.
4. **Fade** (0.5 to 1.5 s): smoke, embers.

Layer one flash, one shape, one spark burst and one lingering element. Four clear layers beat fifteen emitters.

## Fire effects on clients

The server says what happened, and each client draws it. Keep effect templates in `ReplicatedStorage`, with an `EmitCount` attribute on each emitter.

```luau
local Debris = game:GetService("Debris")
local TweenService = game:GetService("TweenService")

local function burst(template: BasePart, at: CFrame, lifetime: number)
	local effect = template:Clone()
	effect.Anchored, effect.CanCollide, effect.CanQuery, effect.CanTouch = true, false, false, false
	effect.CFrame = at
	effect.Parent = workspace
	for _, item in effect:GetDescendants() do
		if item:IsA("ParticleEmitter") then
			item.Enabled = false
			item:Emit(item:GetAttribute("EmitCount") or 10)
		elseif item:IsA("PointLight") then
			TweenService:Create(item, TweenInfo.new(0.25), { Brightness = 0 }):Play()
		end
	end
	Debris:AddItem(effect, lifetime)
end

print(burst)
```

## Particle settings that matter

- `Size` and `Transparency` over lifetime: start large and shrink, or pop then fade. Never constant.
- `Speed` high with `Drag` 3 to 8 gives an explosive start and a soft stop.
- Randomize `Rotation` (0 to 360) and use a `Lifetime` range.
- `LightEmission` 1 for energy and fire, 0 for smoke and dust.
- `ZOffset` pulls a flash in front of the body.
- Flipbook textures give animated smoke or fire from one emitter.
- `LockedToPart` keeps auras attached to a moving character.

## Beam and Trail

A `Beam` joins two attachments: lasers, lightning, portals. Animate `Width0` and `TextureSpeed`. A `Trail` follows a moving part with two attachments: sword arcs, dashes. Keep `Lifetime` at 0.1 to 0.3 for swings.

## Budget

Overlapping large transparent particles are the expensive part, especially on phones. Prefer 10 large particles to 100 small ones, limit range, and skip effects over 150 studs away. Effects must not hide enemies or warnings.

## Related skills

`roblox-abilities`, `roblox-audio`, `roblox-performance`, `roblox-lighting`, `roblox-cinematic-vfx`, `roblox-energy-weapons`

## Official docs

- [Effects](https://create.roblox.com/docs/effects)
- [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)
- [Beams](https://create.roblox.com/docs/effects/beams)
- [Trails](https://create.roblox.com/docs/effects/trails)
- [Highlighting objects](https://create.roblox.com/docs/effects/highlighting)
