---
name: roblox-lighting
description: Set mood with Lighting, Atmosphere, Sky, fog, post-processing and local lights. Use when a game looks flat or default, or for day-night cycles, horror, sunset or stylized looks.
license: MIT
metadata:
  category: world
---

# Lighting

## Order of work

1. `Lighting.LightingStyle` (Realistic or Soft), set in Studio, and `ClockTime` for the sun angle. Low sun gives long shadows and shape.
2. `Ambient` and `OutdoorAmbient`. Never pure black outside horror, and tint them slightly (cool shade, warm sun).
3. `Atmosphere` for depth. Small `Density` changes matter most.
4. `ColorCorrectionEffect` and gentle `BloomEffect`.
5. Local lights to point at gameplay.

## Starting presets

| Look | ClockTime | Atmosphere density | Color correction |
| --- | --- | --- | --- |
| Bright simulator | 14 | 0.25 | Saturation 0.15, contrast 0.05 |
| Golden hour | 17.6 | 0.35 | Warm tint, contrast 0.1 |
| Night city | 0 | 0.3 | Slight blue tint, bloom 0.6 |
| Horror | 0 | 0.45 | Saturation -0.3, contrast 0.15 |

```luau
local Lighting = game:GetService("Lighting")

local function ensure(className: string): any
	local existing = Lighting:FindFirstChildOfClass(className)
	if existing then
		return existing
	end
	local new = Instance.new(className)
	new.Parent = Lighting
	return new
end

Lighting.ClockTime = 17.6
Lighting.OutdoorAmbient = Color3.fromRGB(110, 105, 125)
local atmosphere = ensure("Atmosphere")
atmosphere.Density = 0.35
atmosphere.Color = Color3.fromRGB(255, 214, 170)
atmosphere.Haze = 1.5
local grade = ensure("ColorCorrectionEffect")
grade.TintColor = Color3.fromRGB(255, 244, 230)
grade.Contrast = 0.1
```

## Zones

Change lighting on the client when a player enters an area, and tween it over 1 to 2 seconds. Client changes affect only that player.

## Local lights

- `PointLight` for lamps, `SpotLight` for beams, `SurfaceLight` for panels and screens.
- Turn `Shadows` on only for a few important lights. Shadow-casting lights that move are expensive.
- Give every light a visible source, such as a Neon part.

Test at graphics quality 1 and at 10. Gameplay must stay readable when effects turn off, and enemies must not vanish in shadow on a phone in sunlight.

## Related skills

`roblox-weather-daynight`, `roblox-vfx`, `roblox-performance`, `roblox-stylized-landscapes`

## Official docs

- [Global lighting](https://create.roblox.com/docs/environment/lighting)
- [Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere)
- [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects)
- [Light sources](https://create.roblox.com/docs/effects/light-sources)
