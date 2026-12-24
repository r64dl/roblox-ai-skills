---
name: roblox-network-optimization
description: Cut bandwidth and remote traffic with batching, buffers, smaller payloads and smarter replication. Use when ping rises, remotes are throttled or many objects sync.
license: MIT
metadata:
  category: performance
---

# Network optimization

## Find it

Developer Console, Network: which remote is called most, and how large is it? Aim for well below 50 KB per second per client.

## Reduce, in order

1. **Do not send it.** Can the client compute it from a start time and speed? Projectiles, moving platforms, countdowns and enemies on a path can.
2. **Send changes only**, not the entire inventory.
3. **Send less often.** Ten updates per second with interpolation looks smooth.
4. **Send to those who need it.** Only players within range, not `FireAllClients`.
5. **Group.** One remote per frame with a list in place of 40 calls.
6. **Shrink.** Numbers instead of strings, a buffer instead of a table.
7. Use `UnreliableRemoteEvent` for anything that will be replaced a moment later. Its payload is limited to about 1,000 bytes.

```luau
--!strict
-- 9 bytes per object: id (2), position to 0.1 stud (6), rotation in 256 steps (1)
type State = { id: number, position: Vector3, angle: number }
local STRIDE = 9

local function pack(states: { State }): buffer
	local data = buffer.create(#states * STRIDE)
	for index, state in states do
		local at = (index - 1) * STRIDE
		buffer.writeu16(data, at, state.id)
		buffer.writei16(data, at + 2, math.clamp(math.round(state.position.X * 10), -32768, 32767))
		buffer.writei16(data, at + 4, math.clamp(math.round(state.position.Y * 10), -32768, 32767))
		buffer.writei16(data, at + 6, math.clamp(math.round(state.position.Z * 10), -32768, 32767))
		buffer.writeu8(data, at + 8, math.floor(state.angle / (2 * math.pi) * 256) % 256)
	end
	return data
end

local function unpack(data: buffer): { State }
	local count = buffer.len(data) // STRIDE
	local states = table.create(count)
	for index = 1, count do
		local at = (index - 1) * STRIDE
		states[index] = {
			id = buffer.readu16(data, at),
			position = Vector3.new(buffer.readi16(data, at + 2), buffer.readi16(data, at + 4), buffer.readi16(data, at + 6)) / 10,
			angle = buffer.readu8(data, at + 8) / 256 * 2 * math.pi,
		}
	end
	return states
end

return { pack = pack, unpack = unpack }
```

This format covers positions within about 3,276 studs of the origin.

## Hidden traffic

- The server changing properties every frame. Each change replicates.
- Tweens on the server.
- Many unanchored parts that never come to rest.
- Large models parented to Workspace at once. Spread them out.
- Attributes that change every frame.
- Everything in `ReplicatedStorage` is sent on join.

When reading a buffer from a client, check its type and length first. A bad length raises an error.

## Related skills

`roblox-client-server`, `roblox-luau-performance`, `roblox-performance`

## Official docs

- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
- [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote)
