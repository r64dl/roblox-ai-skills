---
name: roblox-memory-stores
description: Share fast temporary data between servers with MemoryStoreService queues, sorted maps and hash maps. Use for matchmaking queues, live auctions, global events, server lists or cross-server locks.
license: MIT
metadata:
  category: data
---

# Memory stores

## Pick a structure

| Structure | Use for |
| --- | --- |
| Hash map | Lookup by key at high volume. Spreads load across partitions |
| Sorted map | Ranked or listable data, such as open lobbies or a weekly board |
| Queue | Work processed in order, with priorities, such as matchmaking |

Everything expires, with a maximum of 45 days. Anything a player would be upset to lose belongs in a data store.

## Limits to design around

- Request units per minute for the whole experience: 1000 + 120 × concurrent users.
- Memory: 64 KB + 1.2 KB × users. When it is full, writes fail until items expire.
- One sorted map or queue lives on one partition, and throttles at roughly 30,000 units per minute. Shard hot ones.
- `GetRangeAsync` costs one unit per returned item.

## Atomic update

```luau
local MemoryStoreService = game:GetService("MemoryStoreService")
local event = MemoryStoreService:GetHashMap("GlobalEvent")

local function contribute(amount: number): number?
	local ok, total = pcall(function()
		return event:UpdateAsync("damage", function(old)
			return (old or 0) + amount
		end, 3600)
	end)
	return if ok then total else nil
end

-- Batch: add up locally, send every 10 seconds
local pending = 0
task.spawn(function()
	while true do
		task.wait(10 + math.random() * 2)
		if pending > 0 then
			local sending = pending
			pending = 0
			if not contribute(sending) then
				pending += sending
			end
		end
	end
end)
```

## Queue pattern

`AddAsync(value, expiration, priority)`, then `ReadAsync(count, allOrNothing, waitTimeout)` returns items and an id. Process them, then call `RemoveAsync(id)`. If the server crashes before removal, the items become visible again after the invisibility timeout, so processing must be safe to repeat.

## Mistakes

- Calling per player per second. Batch and cache instead.
- Treating a failed call as "no data".
- Long expirations on data that matters for minutes, which fills the quota.
- Forgetting that Studio and live servers use separate memory stores.

## Related skills

`roblox-cross-server-messaging`, `roblox-datastores`, `roblox-teleport-matchmaking`

## Official docs

- [Memory stores](https://create.roblox.com/docs/cloud-services/memory-stores)
- [Memory store sorted map](https://create.roblox.com/docs/cloud-services/memory-stores/sorted-map)
- [Memory store queue](https://create.roblox.com/docs/cloud-services/memory-stores/queue)
- [Memory store hash map](https://create.roblox.com/docs/cloud-services/memory-stores/hash-map)
- [Choose between cloud services](https://create.roblox.com/docs/cloud-services/data-stores-vs-memory-stores)
