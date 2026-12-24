---
name: roblox-shop
description: Build an in-game shop for coins and Robux items, with server purchases, categories, sales and good presentation. Use for item stores, upgrade menus or NPC vendors.
license: MIT
metadata:
  category: systems
---

# Shop

Keep the catalog in one shared module. The client draws from it, and the server charges from it.

```luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Offer = { price: number, currency: string, once: boolean?, requiredLevel: number? }
local Catalog: { [string]: Offer } = {
	SpeedCoil = { price = 500, currency = "Coins", once = true },
	Potion = { price = 40, currency = "Coins" },
}

type Data = { Coins: number, level: number, owned: { [string]: number } }
local function getData(_player: Player): Data?
	return nil -- replace with your data service
end

local buy = ReplicatedStorage.Remotes.Buy :: RemoteFunction
buy.OnServerInvoke = function(player: Player, id: unknown): (boolean, string)
	if typeof(id) ~= "string" then
		return false, "Invalid"
	end
	local offer = Catalog[id]
	local data = getData(player)
	if not offer or not data then
		return false, "Unavailable"
	end
	if offer.once and data.owned[id] then
		return false, "Owned"
	end
	if data.level < (offer.requiredLevel or 0) then
		return false, "Locked"
	end
	local balance = (data :: any)[offer.currency]
	if balance < offer.price then
		return false, "NotEnough"
	end
	-- no yields between the check and these lines
	(data :: any)[offer.currency] = balance - offer.price
	data.owned[id] = (data.owned[id] or 0) + 1
	return true, "Bought"
end
```

## Item card states

Available, cannot afford (show how much is missing), owned, equipped, locked (show the requirement), on sale (old price crossed out). Disable the button while a request is running.

## Presentation

- Sort by what the player can almost afford. Put one featured item at the top.
- Show the effect in play ("+50% speed") and a preview, not just a name.
- For Robux items, get the live price from `MarketplaceService`, because regional prices differ. Never write the number in the UI by hand.
- Offer things where the need appears: a revive on death, more storage when the bag is full. Limit how often, and never interrupt play.
- Any sale timer must be real. Fake countdowns cost trust and may break platform rules.

## Related skills

`roblox-inventory`, `roblox-developer-products`, `roblox-ui-design`, `roblox-economy-balance`, `roblox-showcase-ui`

## Official docs

- [Shop](https://create.roblox.com/docs/production/monetization/shop)
- [Contextual purchases](https://create.roblox.com/docs/production/game-design/contextual-purchases)
