---
name: roblox-energy-weapons
description: Build laser cannons, charge beams and evolving energy weapons with charge-up, firing, impact and cooldown effects. Use for ray guns, boss beams, ultimates and weapons that upgrade through stages.
license: MIT
metadata:
  category: art
---

# Energy weapons

A beam feels powerful because of what happens **before and after** it. The beam itself is a short part of the show.

## Timeline

| Phase | Time | Look | Sound |
| --- | --- | --- | --- |
| Charge | 0.6 to 1.5 s | Particles pulled **in**, core brightens, parts open or spin faster, light flickers | Rising pitch |
| Hold | 0.08 to 0.15 s | Everything stops, glow shrinks to a point | Near silence |
| Fire | 1 to 3 frames | White flash larger than the barrel, recoil, camera kick | Crack and low boom |
| Beam | 0.2 to 2 s | White core, colored shell, moving noise, impact splash | Steady hum |
| Cooldown | 0.5 to 1.2 s | Vents open, steam, metal fades from orange to dark | Hiss, clicks |

The silence before the shot is the most important tenth of a second.

## Beam layers

1. **Core**: thin, white, width 1.
2. **Shell**: 2.5 to 3 times wider, saturated color, half transparent.
3. **Noise**: a tiling streak texture, `TextureSpeed` 3 to 6.
4. **Arcs or rings** around it, few and quick.
5. **Muzzle flash** and **impact**, both brighter than the beam.
6. **Light** at each end. The impact should light up the wall.

Let the width shiver by 5 to 10%. End the beam by narrowing it in 0.15 seconds, never by just disappearing.

```luau
--!strict
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

type Options = { color: Color3, width: number, duration: number }

local function makeBeam(from: Attachment, to: Attachment, color: Color3, width: number, transparency: number): Beam
	local beam = Instance.new("Beam")
	beam.Attachment0, beam.Attachment1 = from, to
	beam.FaceCamera = true
	beam.LightEmission, beam.LightInfluence = 1, 0
	beam.Color = ColorSequence.new(color)
	beam.Transparency = NumberSequence.new(transparency)
	beam.Width0, beam.Width1 = width, width
	beam.Parent = from
	return beam
end

-- Looks only. The server decides what the shot hits.
local function fireBeam(muzzle: Attachment, target: Vector3, options: Options)
	local anchor = Instance.new("Part")
	anchor.Name = "BeamEnd"
	anchor.Anchored, anchor.CanCollide, anchor.CanQuery, anchor.CanTouch = true, false, false, false
	anchor.Transparency, anchor.Size, anchor.Position = 1, Vector3.one, target
	local finish = Instance.new("Attachment")
	finish.Parent = anchor
	local glow = Instance.new("PointLight")
	glow.Color, glow.Range, glow.Brightness = options.color, 18, 6
	glow.Parent = anchor
	anchor.Parent = workspace

	local shell = makeBeam(muzzle, finish, options.color, options.width * 2.8, 0.45)
	local core = makeBeam(muzzle, finish, Color3.new(1, 1, 1), options.width, 0)
	core.ZOffset = 0.1

	local scale = Instance.new("NumberValue")
	scale.Value = 1.8 -- the first frames are the widest
	TweenService:Create(scale, TweenInfo.new(0.12, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { Value = 1 }):Play()
	local started = os.clock()
	local update = RunService.PreRender:Connect(function()
		local shiver = 1 + 0.08 * math.noise((os.clock() - started) * 30, 0.5)
		core.Width0, core.Width1 = options.width * scale.Value * shiver, options.width * scale.Value * shiver
		shell.Width0, shell.Width1 = core.Width0 * 2.8, core.Width1 * 2.8
	end)
	task.delay(options.duration, function()
		TweenService:Create(glow, TweenInfo.new(0.15), { Brightness = 0 }):Play()
		local close = TweenService:Create(scale, TweenInfo.new(0.15), { Value = 0 })
		close.Completed:Once(function()
			update:Disconnect()
			core:Destroy()
			shell:Destroy()
			scale:Destroy()
			anchor:Destroy()
		end)
		close:Play()
	end)
end

return fireBeam
```

## Weapons that evolve

Each stage must be recognizable from a **silhouette**, not only from a new color. Keep one constant, such as the core, so that players see it is the same weapon.

| Stage | Shape | Core | Beam | Extra |
| --- | --- | --- | --- | --- |
| 1 | Compact, plain casing | Small, dim | Thin, one layer | None |
| 2 | Longer barrel, first fins | Brighter, visible | Two layers | Sparks at the muzzle |
| 3 | Casing splits open, prongs | Exposed, spinning rings | Noise and arcs | Recoil pushes the user back |
| 4 | Floating parts around the core | Large, changes color when full | Widest, ground scorches | Sky or screen tint for 0.3 s |

- Grow by about 15 to 20% per stage. Above stage 3 add gaps and floating parts, not bulk.
- Go from dull metal to bright trim, and from one glow point to connected glow lines.
- **The evolution moment**: old parts lift off, white silhouette for 0.2 seconds, new parts snap in one by one with a click each, then a test pulse. Total 2 to 3 seconds, and it can be skipped after the first time.

## Fair and fast

- Show a warning line for 0.5 seconds or more before a boss beam. The hit area must match the visible core.
- The client sends the aim. The server checks charge time, cooldown, ammo and origin, then raycasts and applies damage in ticks of 0.1 seconds.
- Send start and stop, not every frame.
- No full-screen white. Offer reduced flashes, and stay under three flashes a second.
- On weak devices, keep the core, one shell and the impact, and drop arcs, lights and steam.

## Related skills

`roblox-hero-weapons`, `roblox-cinematic-vfx`, `roblox-guns-hitscan`, `roblox-secure-remotes`

## Official docs

- [Beams](https://create.roblox.com/docs/effects/beams)
- [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)
- [Light sources](https://create.roblox.com/docs/effects/light-sources)
