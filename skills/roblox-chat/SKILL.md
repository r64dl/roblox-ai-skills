---
name: roblox-chat
description: Customize in-game chat with TextChatService, including tags, channels, commands, bubbles and team or proximity chat. Use when changing chat or migrating from the legacy system.
license: MIT
metadata:
  category: security
---

# Chat

All player conversation goes through `TextChatService`, which handles filtering, age rules and reporting. Never rebuild chat with remotes.

## Tags and colors (client)

```luau
local TextChatService = game:GetService("TextChatService")
local Players = game:GetService("Players")

TextChatService.OnIncomingMessage = function(message: TextChatMessage)
	local source = message.TextSource
	local player = source and Players:GetPlayerByUserId(source.UserId)
	if not player then
		return nil
	end
	if player:GetAttribute("Pass_VIP") then
		local properties = Instance.new("TextChatMessageProperties")
		properties.PrefixText = `<font color="#FFC83D">[VIP]</font> {message.PrefixText}`
		return properties
	end
	return nil
end
```

Assign it once per client, and never yield inside. A second script that sets it replaces the first.

## Proximity or role chat (server)

```luau
local TextChatService = game:GetService("TextChatService")
local Players = game:GetService("Players")
local general = TextChatService:WaitForChild("TextChannels"):WaitForChild("RBXGeneral") :: TextChannel
local RANGE = 80

general.ShouldDeliverCallback = function(message, target)
	local source = message.TextSource
	local sender = source and Players:GetPlayerByUserId(source.UserId)
	local receiver = Players:GetPlayerByUserId(target.UserId)
	local a, b = sender and sender.Character, receiver and receiver.Character
	if not a or not b then
		return true
	end
	return (a:GetPivot().Position - b:GetPivot().Position).Magnitude <= RANGE
end
```

## More

- **Commands**: `TextChatCommand` with `PrimaryAlias`, and check permission on the server.
- **System messages**: on the client, `channel:DisplaySystemMessage("text")`.
- **New channel**: create a `TextChannel` under `TextChatService`, then on the server `channel:AddUserAsync(player.UserId)`. For private messages call `SetDirectChatRequester`.
- **Bubbles and window**: edit `BubbleChatConfiguration` and `ChatWindowConfiguration`. An NPC speaks with `TextChatService:DisplayBubble(part, "Hello")`.
- **Availability**: many players cannot chat, because of age or region. Check `CanUserChatAsync`. Do not make a game depend on chat, and offer preset phrases, pings or emotes.
- Do not judge or log message contents in your scripts. When platform chat is on, the text is not available to code.

## Related skills

`roblox-text-filtering`, `roblox-admin-commands`, `roblox-moderation-bans`

## Official docs

- [Text chat overview](https://create.roblox.com/docs/chat/in-experience-text-chat)
- [Customize the chat window](https://create.roblox.com/docs/chat/chat-window)
- [Customize bubble chat](https://create.roblox.com/docs/chat/bubble-chat)
- [Chat system guidelines](https://create.roblox.com/docs/chat/guidelines)
