---
name: roblox-teleport-matchmaking
description: Move players between places, reserve servers, pass data safely and build queues or lobbies. Use for multi-place games, dungeons, ranked queues or party teleports.
license: MIT
metadata:
  category: systems
---

# Teleport matchmaking

Try Roblox's built-in custom matchmaking first, on Creator Hub. It weighs signals such as latency, language or your own skill value without code. Write queues yourself only for formats it cannot do, such as fixed teams.

```luau
local TeleportService = game:GetService("TeleportService")
local HttpService = game:GetService("HttpService")

local function teleportGroup(placeId: number, players: { Player }, info: { [string]: any }): boolean
	local options = Instance.new("TeleportOptions")
	options.ReservedServerId = HttpService:GenerateGUID(false) -- first use creates the server
	options:SetTeleportData(info)
	for attempt = 1, 3 do
		local ok, err = pcall(function()
			TeleportService:TeleportAsync(placeId, players, options)
		end)
		if ok then
			return true
		end
		warn(`teleport attempt {attempt} failed: {err}`)
		task.wait(attempt)
	end
	return false
end

TeleportService.TeleportInitFailed:Connect(function(player, result, message)
	warn(`{player.Name} could not teleport: {result.Name} {message}`)
	-- return the player to the lobby state here, and let them retry
end)

print(teleportGroup)
```

## Rules

- Server only. Client-side `Teleport` is deprecated.
- Teleports do not work in Studio playtests. Test in a published private place.
- Up to 50 players per call. They must all be in the current server.
- Set Access Control for Places on Creator Hub to secure if players must not enter later places directly.

## Passing data

- Teleport data travels through the client, so treat it as untrusted. Fine for "which door did I use". Not for coins, levels or team results.
- For trusted data, write a record in a memory store under the reserved server's id, and read it on arrival.
- Release the player data session lock **before** teleporting, or the next place waits for it.

## A simple queue across servers

1. Each server adds waiting players to a memory store sorted map or queue, with rating and time.
2. One server claims a match atomically, for example with an expiring "leader" key updated through `UpdateAsync`.
3. It writes the match id and members. Each server sees its players and teleports them with the same reserved server id.
4. Expire everything after a minute or two, so crashed servers do not block the queue.

Widen the accepted skill range as waiting time grows. Show the time elapsed and a cancel button.

## Related skills

`roblox-memory-stores`, `roblox-round-system`, `roblox-player-data`, `roblox-social-features`

## Official docs

- [Teleport between places](https://create.roblox.com/docs/projects/teleport)
- [Teleport to private servers](https://create.roblox.com/docs/projects/teleport-private-servers)
- [Matchmaking](https://create.roblox.com/docs/matchmaking)
- [Customize your matchmaking configuration](https://create.roblox.com/docs/matchmaking/customize-matchmaking)
