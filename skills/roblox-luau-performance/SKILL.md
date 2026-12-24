---
name: roblox-luau-performance
description: Make hot Luau code faster with better algorithms, native code generation, buffers and parallel Luau. Use when a script is slow, runs every frame, or processes large amounts of data.
license: MIT
metadata:
  category: foundations
---

# Luau performance

Measure first with the Script Profiler in the Developer Console, or `debug.profilebegin` and `debug.profileend` around the suspect block. Most slow scripts do too much work, not slow work.

## In order of payoff

1. **Do it less often.** Move work from per-frame to an event, or to a 0.1 to 0.5 second loop. Spread batches over frames.
2. **Use a better data structure.** Use dictionary lookup instead of scanning an array, or a spatial grid instead of comparing every pair.
3. **Touch instances less.** Reading and writing properties crosses into the engine. Cache values in locals and write only on change.
4. **Move many parts at once** with `workspace:BulkMoveTo(parts, cframes, Enum.BulkMoveMode.FireCFrameChanged)`.
5. **Micro-optimize last**: `table.create`, `table.concat` instead of repeated `..`, and no closures created inside tight loops.

## Native code

Add `--!native` at the top of math-heavy scripts, or `@native` before one function. It runs on servers and on Android clients. It helps loops over numbers, vectors and buffers, and does little for code that mostly calls engine methods. It costs startup time and memory, and there is a cap on native code per game, so do not add it everywhere. Accurate type annotations help it, especially `Vector3`.

## Parallel Luau

Code runs in parallel only inside separate `Actor` instances, after `ConnectParallel` or `task.desynchronize()`.

```luau
-- Script inside an Actor
local RunService = game:GetService("RunService")
local part = script.Parent.Parent :: BasePart

RunService.Heartbeat:ConnectParallel(function()
	local hit = workspace:Raycast(part.Position, Vector3.new(0, -50, 0)) -- safe in parallel
	task.synchronize()
	part.Transparency = if hit then 0 else 0.5 -- writes must be serial
end)
```

- Many reads are allowed in parallel, but most writes are not. Check the thread safety tag in the API reference.
- Each Actor has its own copy of required modules. Share data with `SharedTable` or `Actor:SendMessage`.
- Use more Actors than cores (dozens, not two) so work balances.

## Buffers

Use `buffer` for compact binary data, such as packed network payloads. It avoids table overhead and can be sent through remotes.

```luau
local packed = buffer.create(6)
buffer.writeu16(packed, 0, 1200) -- id
buffer.writef32(packed, 2, 3.5) -- value
print(buffer.readu16(packed, 0), buffer.readf32(packed, 2))
```

## Related skills

`roblox-performance`, `roblox-memory-leaks`

## Official docs

- [Native code generation](https://create.roblox.com/docs/luau/native-code-gen)
- [Parallel Luau](https://create.roblox.com/docs/scripting/multithreading)
- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
