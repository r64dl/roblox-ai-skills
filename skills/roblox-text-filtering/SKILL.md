---
name: roblox-text-filtering
description: Filter player-written text for names, signs, messages and stored content, and meet the editable text rules. Use whenever text from one player can be seen by another.
license: MIT
metadata:
  category: security
---

# Text filtering

**Any text a player wrote that another person can see must be filtered by Roblox's filter.** That includes pet names, signs, clan names, stored text and text sent through your own web server. Skipping it can get a game taken down.

## Two rules besides filtering

1. Text for conversation must use `TextChatService`. A custom chat window built from remotes is not allowed, even with filtering.
2. Editable text such as signs or names is limited to **one change per player per minute**, so it cannot become chat.

```luau
local TextService = game:GetService("TextService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local setSign = ReplicatedStorage.Remotes.SetSign :: RemoteEvent
local lastChange: { [Player]: number } = {}

local function filterForAll(text: string, authorId: number): string?
	local ok, result = pcall(function()
		return TextService:FilterStringAsync(text, authorId):GetNonChatStringForBroadcastAsync()
	end)
	return if ok then result else nil
end

setSign.OnServerEvent:Connect(function(player, text: unknown)
	if typeof(text) ~= "string" or utf8.len(text) == nil or #text > 60 then
		return
	end
	local now = os.clock()
	if now - (lastChange[player] or -math.huge) < 60 then
		return
	end
	lastChange[player] = now
	local filtered = filterForAll(text, player.UserId)
	if filtered then
		player:SetAttribute("SignText", filtered)
	end
	-- if filtering failed, show nothing. Never fall back to the raw text
end)

Players.PlayerRemoving:Connect(function(player)
	lastChange[player] = nil
end)
```

## Details

- Seen by everyone: `GetNonChatStringForBroadcastAsync`. Seen by one person: `GetNonChatStringForUserAsync(userId)`, which adapts to their age.
- **Stored text**: save the original with the author's id, and filter again each time it is loaded. The rules change over time.
- Filter after submission, not on each keystroke.
- Preview for the author before confirming, so they see the tags.
- Random letter generators and text from the internet need filtering too.
- Do not add your own "bypass" for trusted players.

## Related skills

`roblox-chat`, `roblox-secure-remotes`

## Official docs

- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
- [Chat system guidelines](https://create.roblox.com/docs/chat/guidelines)
- [Temporary text limits](https://create.roblox.com/docs/ui/temporary-limits)
