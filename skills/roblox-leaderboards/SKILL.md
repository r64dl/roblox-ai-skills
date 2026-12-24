---
name: roblox-leaderboards
description: Create in-server leaderstats and global all-time, weekly or friends leaderboards. Use when showing player stats in the player list or ranking players across all servers.
license: MIT
metadata:
  category: data
---

# Leaderboards

## Player list stats

```luau
local Players = game:GetService("Players")

Players.PlayerAdded:Connect(function(player)
	local leaderstats = Instance.new("Folder")
	leaderstats.Name = "leaderstats" -- exact, lowercase

	local coins = Instance.new("IntValue")
	coins.Name = "Coins"
	coins.Parent = leaderstats

	leaderstats.Parent = player
end)
```

These values are for display. Keep the real number in player data and copy it here.

## Global board

`OrderedDataStore` holds integers only. Update each player's score when it changes meaningfully (on leave, or every few minutes) and refresh the board on a timer.

```luau
local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local board = DataStoreService:GetOrderedDataStore("TotalWins")
local names: { [number]: string } = {}

local function submit(player: Player, wins: number)
	pcall(function()
		board:UpdateAsync(tostring(player.UserId), function(old)
			return math.max(old or 0, math.floor(wins))
		end)
	end)
end

local function nameOf(userId: number): string
	if not names[userId] then
		local ok, result = pcall(Players.GetNameFromUserIdAsync, Players, userId)
		if not ok then
			return "Unknown"
		end
		names[userId] = result
	end
	return names[userId]
end

local function fetchTop(count: number): { { rank: number, name: string, value: number } }
	local rows = {}
	local ok, pages = pcall(function()
		return board:GetSortedAsync(false, count)
	end)
	if ok then
		for rank, entry in pages:GetCurrentPage() do
			table.insert(rows, { rank = rank, name = nameOf(tonumber(entry.key) or 0), value = entry.value })
		end
	end
	return rows
end

print(submit, #fetchTop(50))
```

- Refresh every 60 to 120 seconds with jitter. If a refresh fails, keep showing the previous rows.
- For huge simulator numbers, store `math.floor(math.log10(value) * 1e6)` so they fit, and convert back for display.
- **Weekly**: put the week in the store name, such as `Wins_` .. `math.floor(os.time() / 604800)`. A memory store sorted map with an expiration also works and cleans itself up.
- Remove cheaters with `RemoveAsync(key)`. Leave developers off the board.

## Related skills

`roblox-datastores`, `roblox-in-world-ui`

## Official docs

- [Leaderboards](https://create.roblox.com/docs/players/leaderboards)
- [OrderedDataStore](https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore)
