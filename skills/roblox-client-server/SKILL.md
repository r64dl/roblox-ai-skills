---
name: roblox-client-server
description: Explain and implement Roblox client-server communication with RemoteEvents, UnreliableRemoteEvents, RemoteFunctions and replication. Use when a change shows for one player only, or when client and server need to talk.
license: MIT
metadata:
  category: foundations
---

# Client server

## Mental model

The server holds the real game and each client holds a copy. Server changes replicate down. Client changes to the world do not replicate up, except physics of parts and characters that client owns. If "it works on my screen but nobody else sees it", the change was made on the client.

## Choose the channel

| Need | Use |
| --- | --- |
| Client asks for an action, or server announces one | `RemoteEvent` |
| Frequent data where a lost message is fine (aim, effects) | `UnreliableRemoteEvent` |
| Client needs an answer | `RemoteFunction`, client to server only |
| Everyone should see a value | Attribute or property set by the server |
| Two scripts on the same side | A module function or signal, not a remote |

Never call `InvokeClient`. If the client errors, leaves or refuses to answer, the server thread errors or hangs.

## Example

```luau
-- Server
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Remotes = ReplicatedStorage:WaitForChild("Remotes")
local openChest = Remotes:WaitForChild("OpenChest") :: RemoteEvent
local chestOpened = Remotes:WaitForChild("ChestOpened") :: RemoteEvent

openChest.OnServerEvent:Connect(function(player, chest)
	if typeof(chest) ~= "Instance" or not chest:IsDescendantOf(workspace.Chests) then
		return
	end
	-- check distance and cooldown, then decide the reward here
	chestOpened:FireClient(player, chest, 25)
end)
```

```luau
-- Client
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Remotes = ReplicatedStorage:WaitForChild("Remotes")
local openChest = Remotes:WaitForChild("OpenChest") :: RemoteEvent
local chestOpened = Remotes:WaitForChild("ChestOpened") :: RemoteEvent

chestOpened.OnClientEvent:Connect(function(chest, coins)
	print(`{chest.Name} gave {coins} coins`)
end)

openChest:FireServer(workspace.Chests:FindFirstChildWhichIsA("Model"))
```

The first argument of `OnServerEvent` is always the player who fired. The client does not send it, and cannot fake it.

## What survives the trip

- Tables are copied, metatables are dropped, and functions become `nil`.
- A table is an array or a dictionary, not both. Mixed tables lose entries, and non-string dictionary keys turn into strings.
- An instance the receiver cannot see (server-only, or not streamed in) arrives as `nil`.
- Remote order is kept within one `RemoteEvent`, but not guaranteed against property or attribute changes.

## Related skills

`roblox-secure-remotes`, `roblox-network-optimization`

## Official docs

- [Client-server runtime](https://create.roblox.com/docs/projects/client-server)
- [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote)
- [Events](https://create.roblox.com/docs/scripting/events)
