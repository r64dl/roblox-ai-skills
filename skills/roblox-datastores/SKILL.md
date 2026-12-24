---
name: roblox-datastores
description: Read and write Roblox data stores safely, with limits, retries, versioning and ordered stores. Use for low-level persistence work, throttling errors, or restoring old data.
license: MIT
metadata:
  category: data
---

# Datastores

For ordinary player saves, start from `roblox-player-data`. This skill covers the layer below.

## Key facts

- Server only. In Studio, turn on "Enable Studio Access to API Services", preferably in a separate test game, because Studio writes to real data.
- A value can be up to 4 MB per key once serialized. Key, store and scope names can be up to 50 characters.
- Values must be JSON-like: no instances, functions, `Vector3` or `CFrame`. Convert those to number arrays.
- Mixed tables and sparse arrays do not save correctly. Use string keys: `tostring(userId)`.
- `UpdateAsync` counts against both the read and the write budget. Its callback cannot yield, and may run more than once.
- Returning `nil` from the `UpdateAsync` callback cancels the write.
- An error does not prove the write failed. It may have landed, so make retries safe to repeat.

## Default per-server budgets, requests per minute

| Type | Standard | Ordered |
| --- | --- | --- |
| Read | 60 + 40 × players | 60 + 40 × players |
| Write | 60 + 40 × players | 30 + 5 × players |
| List | 5 + 2 × players | 5 + 2 × players |

Experience-wide limits also apply and are shared with Open Cloud. Check `GetRequestBudgetForRequestType` before bulk work. These numbers change, so confirm them in the docs.

## Wrapper with retries

```luau
local DataStoreService = game:GetService("DataStoreService")
local store = DataStoreService:GetDataStore("PlayerData")

local function retry<T>(attempts: number, fn: () -> T): (boolean, T | string)
	local delaySeconds = 1
	local lastError = ""
	for attempt = 1, attempts do
		local ok, result = pcall(fn)
		if ok then
			return true, result
		end
		lastError = tostring(result)
		if attempt < attempts then
			task.wait(delaySeconds + math.random())
			delaySeconds *= 2
		end
	end
	return false, lastError
end

local ok, result = retry(4, function()
	return store:UpdateAsync("User_1", function(old)
		local data = old or { visits = 0 }
		data.visits += 1
		return data
	end)
end)
if not ok then
	warn("save failed", result)
end
```

## Choose the call

- `UpdateAsync` whenever the new value depends on the old one, or two servers may write.
- `SetAsync` only for brand new keys or values that ignore history.
- `IncrementAsync` for a lone integer counter.

## Restore old data

Use `ListVersionsAsync(key, sortDirection, minDate, maxDate)` to find a version, `GetVersionAsync(key, version)` to read it, then write it back with `SetAsync` while the player is offline. For one player, the Data Stores Manager on Creator Hub is quicker.

## Design

Use few stores and one key per player. Do not compress data yourself, because storage is measured after Roblox compresses it. Put temporary data in memory stores.

## Related skills

`roblox-player-data`, `roblox-memory-stores`, `roblox-leaderboards`, `roblox-privacy-rtbf`

## Official docs

- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores)
- [Data store error codes and limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits)
- [Best practices for data stores](https://create.roblox.com/docs/cloud-services/data-stores/best-practices)
- [Data store versioning, listing, and caching](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching)
