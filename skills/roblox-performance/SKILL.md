---
name: roblox-performance
description: Find and fix low FPS, high memory, slow joins and server lag with a measured process. Use when a game lags, crashes on phones or has a slow heartbeat.
license: MIT
metadata:
  category: performance
---

# Performance

Measure, change one thing, measure again. Guessing wastes days.

## Which problem is it?

| Symptom | Tool | Usual cause |
| --- | --- | --- |
| Low FPS, everywhere | MicroProfiler (Ctrl+F6), render stats | Too many draw calls, triangles, lights or transparent layers |
| Low FPS on a fast GPU | MicroProfiler, script section | Work every frame |
| Everyone lags, rubber-banding | Server heartbeat in the Developer Console | Server scripts or physics |
| Delay but smooth | Network stats | Too many remotes |
| Crashes on phones | Memory tab | Textures, meshes, leaks |
| Slow join | Join test on a phone | Too much in `ReplicatedStorage`, preloading |

Budget: 16.7 ms per frame at 60 FPS. The server should stay near 60 heartbeats per second.

## Fixes by payoff

**Rendering**
- Reuse identical meshes and materials, so they draw together.
- Turn off `CastShadow` on small parts, and reduce shadow-casting lights.
- Avoid overlapping partial transparency, including particles and UI.
- Streaming on, with `Model.LevelOfDetail` for far buildings.
- Smaller textures. A 1024 texture uses four times the memory of a 512.

**Physics**
- Anchor whatever does not move. Simplify `CollisionFidelity`.
- Fewer moving assemblies. Turn off `CanTouch` and `CanQuery` where unused.

**Scripts**
- Events in place of loops. One manager in place of a script per object.
- Work on what is near the player. Skip what is not visible.
- Effects and tweens on the client.

**Humanoids**
- Expensive. Use `AnimationController` for scenery characters, and turn off unused states.

## Test honestly

On a cheap phone, in a full server, at minute 1 and at minute 30. Studio runs client and server together, so its numbers are not those of real players. Creator Hub shows FPS, memory and crashes by device type after release.

## Related skills

`roblox-memory-leaks`, `roblox-luau-performance`, `roblox-network-optimization`, `roblox-streaming`

## Official docs

- [Performance optimization](https://create.roblox.com/docs/performance-optimization)
- [Identify performance issues](https://create.roblox.com/docs/performance-optimization/identify)
- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
- [Monitor performance](https://create.roblox.com/docs/performance-optimization/monitor)
- [Design for performance](https://create.roblox.com/docs/performance-optimization/design)
