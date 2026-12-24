---
name: roblox-player-data
description: Build player saving that does not lose or duplicate data, with session locks, templates, migrations, autosave and shutdown saves. Use for any saved coins, levels, inventories or settings.
license: MIT
metadata:
  category: data
---

# Player data

## Library or custom

For a real game, prefer a maintained community library with session locking, such as ProfileStore. Do not start new projects on DataStore2, which Roblox calls legacy. Write your own only for small games or when dependencies are not allowed. If the project already uses one, keep it.

## Rules any solution must meet

1. **Never save after a failed load.** Kick with a friendly message, or play without saving. This rule prevents the classic wipe.
2. **Session lock.** Record which server owns the key, so a fast rejoin cannot load stale data or duplicate items.
3. **One cached copy** in server memory. Gameplay edits the cache, not the store.
4. **Save** on leave, on shutdown, periodically (about every 3 minutes, staggered) and right after purchases.
5. **Template and version.** Fill in missing fields on load, and migrate old shapes step by step.

## Compact implementation

```luau
--!strict
local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")

local store = DataStoreService:GetDataStore("PlayerData")
local TEMPLATE = { version = 1, coins = 0, items = {} :: { string } }
local LOCK_SECONDS = 600 -- must be longer than the autosave interval
local AUTOSAVE_SECONDS = 180

type Data = typeof(TEMPLATE)
local cache: { [Player]: Data } = {}

local function deepCopy<T>(value: T): T
	if typeof(value) ~= "table" then
		return value
	end
	local copy: any = {}
	for key, item in value :: any do
		copy[key] = deepCopy(item)
	end
	return copy
end

local function keyFor(player: Player): string
	return `User_{player.UserId}`
end

local function load(player: Player): Data?
	for attempt = 1, 6 do
		local lockedElsewhere = false
		local ok, record = pcall(function()
			return store:UpdateAsync(keyFor(player), function(old: any)
				local now = os.time()
				local current = old or { data = deepCopy(TEMPLATE) }
				local lock = current.lock
				lockedElsewhere = lock ~= nil and lock.jobId ~= game.JobId and now - lock.time < LOCK_SECONDS
				if lockedElsewhere then
					return nil -- leave the record alone
				end
				current.lock = { jobId = game.JobId, time = now }
				return current
			end)
		end)
		if ok and record and not lockedElsewhere then
			local data = record.data
			for key, default in TEMPLATE :: any do
				if data[key] == nil then
					data[key] = deepCopy(default)
				end
			end
			return data
		end
		if not player.Parent then
			return nil
		end
		task.wait(2 * attempt)
	end
	return nil
end

local function save(player: Player, release: boolean): boolean
	local data = cache[player]
	if not data then
		return false
	end
	local saved = false
	local ok, err = pcall(function()
		store:UpdateAsync(keyFor(player), function(old: any)
			saved = false
			if not (old and old.lock and old.lock.jobId == game.JobId) then
				return nil -- we no longer hold the lock, so do not overwrite
			end
			saved = true
			return {
				data = data,
				lock = if release then nil else { jobId = game.JobId, time = os.time() },
			}
		end)
	end)
	if not ok then
		warn(`Saving {player.Name} failed: {err}`)
	end
	return ok and saved
end

local function onJoin(player: Player)
	local data = load(player)
	if not data then
		player:Kick("Your data could not load, so we stopped to keep it safe. Please rejoin.")
		return
	end
	cache[player] = data
	if not player.Parent then -- left while loading
		save(player, true)
		cache[player] = nil
		return
	end
	player:SetAttribute("DataLoaded", true)
end

Players.PlayerAdded:Connect(onJoin)
for _, player in Players:GetPlayers() do
	task.spawn(onJoin, player)
end

Players.PlayerRemoving:Connect(function(player)
	save(player, true)
	cache[player] = nil
end)

task.spawn(function()
	while true do
		task.wait(AUTOSAVE_SECONDS)
		for player in table.clone(cache) do
			task.spawn(save, player, false)
			task.wait(0.2)
		end
	end
end)

game:BindToClose(function()
	local pending = 0
	for player in cache do
		pending += 1
		task.spawn(function()
			save(player, true)
			pending -= 1
		end)
	end
	local deadline = os.clock() + 25 -- the server allows 30 seconds
	while pending > 0 and os.clock() < deadline do
		task.wait()
	end
end)
```

This shows the shape. Before release add retries around saves, and a `getData(player)` accessor for other systems.

## Migrations

```luau
local migrations: { [number]: (any) -> () } = {
	[1] = function(data) -- version 1 to 2
		data.gems = data.gems or 0
	end,
}

local function migrate(data: any)
	while migrations[data.version] do
		migrations[data.version](data)
		data.version += 1
	end
end

migrate({ version = 1 })
```

## Test it

Join, earn, leave, rejoin. Stop the server mid-play. Teleport between places quickly. Block loading on purpose and check that nothing is overwritten.

## Related skills

`roblox-datastores`, `roblox-developer-products`, `roblox-trading`

## Official docs

- [Implement player data and purchasing systems](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing)
