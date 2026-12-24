---
name: roblox-secure-remotes
description: Validate and rate-limit everything clients send so exploiters cannot give themselves items, money or damage. Use when writing any OnServerEvent or OnServerInvoke handler, or auditing remotes.
license: MIT
metadata:
  category: security
---

# Secure remotes

Assume the caller runs modified code. They can fire any remote, with any arguments, thousands of times a second.

## Send intent, not results

| Bad | Good |
| --- | --- |
| `BuyItem(id, price)` | `BuyItem(id)`; the server looks up the price |
| `DealDamage(target, 50)` | `Swing()`; the server finds targets and damage |
| `SetCoins(999)` | Nothing. The client never sets currency |

## Handler checklist, in order

1. Rate-limit per player.
2. Check the type of every argument. Reject NaN and infinity in numbers and in vector components.
3. Check that ids exist in your config table, and that strings are short.
4. Check that instances are the right class and in the right place.
5. Check game state: alive, close enough, off cooldown, owns the item, can afford it.
6. Act, deducting the cost before granting and without yielding in between.

```luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local buyItem = ReplicatedStorage.Remotes.BuyItem :: RemoteEvent

local PRICES: { [string]: number } = { Sword = 100, Shield = 150 }
local RATE, BURST = 4, 8 -- tokens per second, maximum stored
local buckets: { [Player]: { tokens: number, last: number } } = {}

local function allow(player: Player): boolean
	local now = os.clock()
	local bucket = buckets[player] or { tokens = BURST, last = now }
	bucket.tokens = math.min(BURST, bucket.tokens + (now - bucket.last) * RATE)
	bucket.last = now
	buckets[player] = bucket
	if bucket.tokens < 1 then
		return false
	end
	bucket.tokens -= 1
	return true
end

buyItem.OnServerEvent:Connect(function(player, itemId)
	if not allow(player) or typeof(itemId) ~= "string" then
		return
	end
	local price = PRICES[itemId]
	local coins = player:GetAttribute("Coins")
	if not price or typeof(coins) ~= "number" or coins < price then
		return
	end
	player:SetAttribute("Coins", coins - price)
	-- grant the item here
end)

Players.PlayerRemoving:Connect(function(player)
	buckets[player] = nil
end)
```

## Holes people miss

- `amount = -5` in a purchase adds money. Require whole numbers in a range.
- NaN fails every comparison, so `if amount > max then return end` lets it through. Test `amount ~= amount`.
- A yield between "can they afford it" and "take the money" allows double spending. Check and deduct in one step.
- `Touched`, `ProximityPrompt.Triggered` and `ClickDetector` can also be triggered by exploiters. Check the distance on the server.
- Do not return detailed failure reasons that reveal hidden state.
- Do not kick on one bad argument. Lag and bugs cause those too. Drop the request and count it.

## Related skills

`roblox-client-server`, `roblox-anti-cheat`

## Official docs

- [Security and cheat mitigation tactics](https://create.roblox.com/docs/scripting/security/security-tactics)
- [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary)
- [Defensive design tactics](https://create.roblox.com/docs/scripting/security/defensive-design)
