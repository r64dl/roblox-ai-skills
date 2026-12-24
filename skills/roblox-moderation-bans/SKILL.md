---
name: roblox-moderation-bans
description: Ban, unban and manage rule breakers with the Ban API, mute, reports and appeals. Use for ban systems, alt account handling or moderation tooling.
license: MIT
metadata:
  category: security
---

# Moderation bans

Use the built-in Ban API rather than a homemade data store list. It blocks joins, handles known alternate accounts and appears on Creator Hub.

```luau
local Players = game:GetService("Players")

local function ban(userId: number, days: number?, publicReason: string, privateReason: string): boolean
	local ok, err = pcall(function()
		Players:BanAsync({
			UserIds = { userId },
			Duration = if days then days * 86400 else -1, -- seconds, -1 is permanent
			DisplayReason = publicReason,
			PrivateReason = privateReason,
			ExcludeAltAccounts = false,
			ApplyToUniverse = true,
		})
	end)
	if not ok then
		warn("ban failed", err)
	end
	return ok
end

local function unban(userId: number): boolean
	return (pcall(function()
		Players:UnbanAsync({ UserIds = { userId }, ApplyToUniverse = true })
	end))
end

local function offences(userId: number): number
	local ok, pages = pcall(function()
		return Players:GetBanHistoryAsync(userId)
	end)
	return if ok then #pages:GetCurrentPage() else 0
end

print(ban, unban, offences)
```

- Server only, and it has no effect in Studio.
- Banning also removes the player from running servers.
- The display reason is shown to the player and is filtered. Say which rule and how to appeal. Do not include other players' names or how you caught them.
- Escalate: warning, 1 day, 7 days, permanent. Use the history to decide.
- Permanent bans should have a person's review and saved evidence.
- For chat behavior, consider removing the ability to speak instead: set `TextSource.CanSend` to false for that player on each channel.
- Give moderators a clear rulebook, and separate "banned by a detection" from "banned by a person".
- For threats, exploitation or self-harm, use Roblox's own reporting. Do not investigate it yourself.

## Related skills

`roblox-admin-commands`, `roblox-anti-cheat`, `roblox-chat`

## Official docs

- [Bans](https://create.roblox.com/docs/production/bans)
- [Players](https://create.roblox.com/docs/reference/engine/classes/Players)
