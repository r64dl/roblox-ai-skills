---
name: roblox-privacy-rtbf
description: Handle deletion requests, minimize personal data and keep player data practices compliant on Roblox. Use when storing user data, adding third-party services, or after receiving a right-to-erasure message.
license: MIT
metadata:
  category: data
---

# Privacy rtbf

This is engineering guidance, not legal advice.

## Design so deletion is easy

- Put the user id in the key with a fixed pattern, such as `User_123` in one store. Roblox's automated right-to-be-forgotten processing relies on static patterns.
- Keep a short list of every place that holds user data: standard stores, ordered stores, memory stores, your own backend, Discord logs, analytics exports.
- Store ids, not usernames. Names change and are harder to find.
- Never collect real names, emails, ages, locations or passwords inside a game. Many players are children.

## When a request arrives

1. Verify that it came from Roblox, not a random message claiming to be one.
2. If automated processing covers the store, confirm the template matches your keys.
3. For the rest, delete the user's keys in every listed location, including leaderboards (`OrderedDataStore`).
4. Do not write the id back. Make sure a later autosave or cached copy cannot recreate it.
5. Record that the request was handled, without keeping the deleted data.

```luau
local DataStoreService = game:GetService("DataStoreService")

local function erase(userId: number)
	local jobs = {
		function()
			DataStoreService:GetDataStore("PlayerData"):RemoveAsync(`User_{userId}`)
		end,
		function()
			DataStoreService:GetOrderedDataStore("TotalWins"):RemoveAsync(tostring(userId))
		end,
	}
	for index, job in jobs do
		local ok, err = pcall(job)
		if not ok then
			warn(`erase step {index} failed, retry it: {err}`)
		end
	end
end

print(erase)
```

Shared records need thought. If a guild lists the user, remove the entry and keep the guild.

## Related skills

`roblox-datastores`, `roblox-webhooks`

## Official docs

- [RTBF and creators](https://create.roblox.com/docs/production/publishing/RTBF-and-creators)
- [Data store right to be forgotten (RTBF)](https://create.roblox.com/docs/cloud-services/data-stores/right-to-be-forgotten)
- [Webhook notifications](https://create.roblox.com/docs/cloud/webhooks/webhook-notifications)
