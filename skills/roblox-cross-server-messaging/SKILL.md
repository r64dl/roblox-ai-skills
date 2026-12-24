---
name: roblox-cross-server-messaging
description: Send live messages between servers with MessagingService. Use for global announcements, cross-server chat relays, remote shutdowns or instant config refreshes.
license: MIT
metadata:
  category: data
---

# Cross server messaging

Delivery is best effort. Messages can be lost or arrive late, so never use them as the only record of something important. Store the truth in a data store or memory store and use the message as a nudge to read it.

```luau
local HttpService = game:GetService("HttpService")
local MessagingService = game:GetService("MessagingService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local announce = ReplicatedStorage.Remotes.Announce :: RemoteEvent
local TOPIC = "Announcements"

local function onMessage(message: { Data: any, Sent: number })
	local data = message.Data
	if typeof(data) == "string" then -- Open Cloud can only send strings
		local ok, decoded = pcall(HttpService.JSONDecode, HttpService, data)
		data = if ok then decoded else nil
	end
	if typeof(data) ~= "table" or typeof(data.key) ~= "string" then
		return
	end
	announce:FireAllClients(data.key, data.value)
end

task.spawn(function()
	for attempt = 1, 5 do
		local ok = pcall(function()
			MessagingService:SubscribeAsync(TOPIC, onMessage)
		end)
		if ok then
			return
		end
		task.wait(2 ^ attempt)
	end
	warn("could not subscribe to", TOPIC)
end)

local function publish(key: string, value: any)
	local ok, err = pcall(function()
		MessagingService:PublishAsync(TOPIC, { key = key, value = value })
	end)
	if not ok then
		warn("publish failed", err)
	end
end

publish("BossSpawned", "Volcano")
```

## Rules

- A message is at most 1 KB. Send ids and keys, not content.
- Publishing is limited to 600 + 240 × players in the server, per minute. A topic receives 40 + 80 × servers per minute.
- Subscribe once per server, not once per player.
- The publishing server receives its own message too.
- Player-written text must be filtered on the receiving server, for each viewer. See `roblox-text-filtering`.
- Outside tools can publish to the same topics through Open Cloud.

## Related skills

`roblox-memory-stores`, `roblox-open-cloud`, `roblox-text-filtering`

## Official docs

- [Cross-server messaging](https://create.roblox.com/docs/cloud-services/cross-server-messaging)
- [MessagingService](https://create.roblox.com/docs/reference/engine/classes/MessagingService)
