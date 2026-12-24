---
name: roblox-weather-daynight
description: Add a synced day-night cycle, rain, storms and weather events. Use when the sky should change over time or weather should affect gameplay.
license: MIT
metadata:
  category: world
---

# Weather daynight

Let the server own the time and the current weather. Let each client draw rain and tween visuals.

## Day-night from a shared clock

Compute the time from the synced server clock instead of replicating a change every frame. This also keeps every server on the same schedule.

```luau
-- Client
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")
local DAY_SECONDS = 20 * 60

RunService.Heartbeat:Connect(function()
	local progress = (workspace:GetServerTimeNow() % DAY_SECONDS) / DAY_SECONDS
	Lighting.ClockTime = progress * 24
end)
```

Use the same formula on the server for rules such as "monsters spawn from 18:00 to 6:00". To make days longer than nights, warp `progress` before multiplying.

## Weather state

The server sets `workspace:SetAttribute("Weather", "Rain")`. Clients listen with `GetAttributeChangedSignal`, and read it once on join so late players match.

## Rain on the client

- Attach one `ParticleEmitter` in a wide, invisible part about 25 studs above the camera, and move it with the camera. Do not cover the map with emitters.
- Raycast up from the character. If a roof is hit, turn the rate down and muffle the sound.
- Combine a darker `ColorCorrectionEffect`, denser `Clouds`, `workspace.GlobalWind`, and a looping sound that fades in.
- Lightning: raise `Lighting.ExposureCompensation` for 0.1 seconds, then play thunder after a delay. Offer a "reduce flashing" setting.

## Weather as gameplay

Rare weather with real rewards (double growth, a special fish) brings players back. Announce it, show the time left, and drive the schedule from `ConfigService` so you can run events without publishing.

## Related skills

`roblox-lighting`, `roblox-vfx`, `roblox-configs-experiments`

## Official docs

- [Dynamic clouds](https://create.roblox.com/docs/environment/clouds)
- [Global wind](https://create.roblox.com/docs/environment/global-wind)
- [Global lighting](https://create.roblox.com/docs/environment/lighting)
