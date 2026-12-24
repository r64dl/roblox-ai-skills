---
name: roblox-developer-products
description: Sell repeatable Robux purchases such as coins, boosts and revives, with receipt handling that never loses or double-grants. Use for developer products or ProcessReceipt.
license: MIT
metadata:
  category: monetization
---

# Developer products

Prompt from the client or server with `PromptProductPurchase(player, productId)`. Grant **only** in the receipt handler. `PromptProductPurchaseFinished` does not prove that a purchase succeeded.

```luau
local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")

type Data = { coins: number, receipts: { string } }
local function getData(_player: Player): Data?
	return nil -- replace: loaded profile, or nil when not ready
end
local function saveNow(_player: Player): boolean
	return false -- replace: write to the data store, return whether it worked
end

local grants: { [number]: (Data) -> () } = {
	[111111] = function(data) -- replace with your product id
		data.coins += 1000
	end,
}

MarketplaceService.ProcessReceipt = function(receipt)
	local notYet = Enum.ProductPurchaseDecision.NotProcessedYet
	local player = Players:GetPlayerByUserId(receipt.PlayerId)
	local data = player and getData(player)
	local grant = grants[receipt.ProductId]
	if not player or not data or not grant then
		return notYet -- Roblox will offer it again later
	end
	if not table.find(data.receipts, receipt.PurchaseId) then
		local ok, err = pcall(grant, data)
		if not ok then
			warn(`product {receipt.ProductId} failed: {err}`)
			return notYet
		end
		table.insert(data.receipts, receipt.PurchaseId)
		while #data.receipts > 100 do
			table.remove(data.receipts, 1)
		end
	end
	-- the reward and its receipt id are saved together
	if not saveNow(player) then
		return notYet
	end
	return Enum.ProductPurchaseDecision.PurchaseGranted
end
```

## Why it is built this way

- The purchase id is stored **in the same save** as the reward, so a repeat call cannot grant twice and a crash cannot lose it.
- Returning `PurchaseGranted` before saving loses the item if the server crashes.
- There is one `ProcessReceipt` per game. Set it once, early, in one server script. With no callback set, receipts are acknowledged and lost.
- An unfinished receipt is retried when the player buys again or joins again, not on a timer.
- Grants must work without a character, since a player can buy from the store page and then join.
- If an effect is momentary (a revive), store a credit and use it when possible.

`MarketplaceService:BindReceiptHandler(Enum.ReceiptType.DeveloperProduct, handler, productIds)` is the newer option, with one handler per group of products. It returns `Enum.ReceiptDecision.Processed` or `NotProcessedYet`. The same rules apply.

## Selling outside the game

Listed products can appear on Roblox's own surfaces. Roblox checks your receipt handling, so an unknown product id must return `NotProcessedYet`. Products can no longer be sold from another game.

## Test

Studio purchases are free. Try: a normal buy, buy then leave at once, a failed save, and two quick purchases.

## Related skills

`roblox-player-data`, `roblox-game-passes`, `roblox-shop`, `roblox-price-strategy`

## Official docs

- [Developer Products](https://create.roblox.com/docs/production/monetization/developer-products)
- [Implement player data and purchasing systems](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing)
- [MarketplaceService](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService)
