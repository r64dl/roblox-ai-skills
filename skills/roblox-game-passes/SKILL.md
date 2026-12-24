---
name: roblox-game-passes
description: Sell one-time permanent perks with ownership checks, instant activation and gifting alternatives. Use for VIP, double coins or any permanent unlock.
license: MIT
metadata:
  category: monetization
---

# Game passes

Pass for something owned forever. Developer product for something used up. Subscription for something ongoing.

```luau
local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")

local PASSES: { [string]: number } = { VIP = 111111, DoubleCoins = 222222 } -- replace with your ids
local owned: { [Player]: { [string]: boolean } } = {}

local function activate(player: Player, name: string)
	local mine = owned[player]
	if not mine or mine[name] then
		return
	end
	mine[name] = true
	player:SetAttribute(`Pass_{name}`, true)
end

local function check(player: Player)
	owned[player] = {}
	for name, id in PASSES do
		for attempt = 1, 3 do
			local ok, owns = pcall(function()
				return MarketplaceService:UserOwnsGamePassAsync(player.UserId, id)
			end)
			if ok then
				if owns then
					activate(player, name)
				end
				break
			end
			task.wait(attempt)
		end
	end
end

Players.PlayerAdded:Connect(check)
for _, player in Players:GetPlayers() do
	task.spawn(check, player)
end

MarketplaceService.PromptGamePassPurchaseFinished:Connect(function(player, passId, purchased)
	if not purchased then
		return
	end
	for name, id in PASSES do
		if id == passId then
			activate(player, name) -- no rejoin needed
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	owned[player] = nil
end)
```

- The ownership result is cached. If it was false on join, it can stay false after a purchase in the same server. That is why the finished event also activates.
- All game logic reads the server's `owned` table. The attribute is for UI only.
- Hide the buy button for owners. Prompting an owner looks broken.
- Get price and name with `GetProductInfoAsync(id, Enum.InfoType.GamePass)` from the client, so regional prices are correct.
- Passes cannot be gifted through ownership. Sell a developer product that records the perk for the friend.

## Good passes

A clear, permanent benefit: double currency, extra slots, a VIP area, cosmetics, convenience. Avoid "wins the game" in competitive modes. Two to six good ones beat twenty. Typical ladder: something cheap, a popular middle, and one premium.

## Related skills

`roblox-developer-products`, `roblox-shop`, `roblox-price-strategy`

## Official docs

- [Passes](https://create.roblox.com/docs/production/monetization/passes)
- [MarketplaceService](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService)
