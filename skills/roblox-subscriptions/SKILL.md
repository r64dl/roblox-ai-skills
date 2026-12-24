---
name: roblox-subscriptions
description: Add monthly subscriptions with status checks, renewals, cancellations and lasting value. Use for memberships, monthly VIP or recurring perks.
license: MIT
metadata:
  category: monetization
---

# Subscriptions

```luau
local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")
local SUBSCRIPTION_ID = "EXP-0000000000000000000" -- replace

local function refresh(player: Player)
	local ok, status = pcall(function()
		return MarketplaceService:GetUserSubscriptionStatusAsync(player, SUBSCRIPTION_ID)
	end)
	if ok then
		player:SetAttribute("Member", status.IsSubscribed == true)
	end
	-- on failure keep the previous value and try again later
end

Players.PlayerAdded:Connect(refresh)
Players.UserSubscriptionStatusChanged:Connect(function(player, subscriptionId)
	if subscriptionId == SUBSCRIPTION_ID then
		refresh(player)
	end
end)
```

The client opens the prompt with `MarketplaceService:PromptSubscriptionPurchase(player, SUBSCRIPTION_ID)`. Check `PolicyService` for `IsEligibleToPurchaseSubscription` first, and hide the offer when it is false.

## Facts (confirm current terms in the docs)

- Robux price at least 49, on all platforms. Local currency has fixed price points and is not available everywhere.
- Up to 50 per game. There are no tiers that exclude each other, so a player can own several at once.
- Names cannot be edited after creation.
- Benefits must be the same on every platform and last the entire paid period.

## What to offer

- Something every day (a daily chest), not one big bundle on day one that people take before cancelling.
- Comfort and status: extra slots, a tag, a monthly cosmetic that stays after cancelling.
- Do not remove earned items when it ends. Stop only the ongoing perks, and say this clearly before purchase.

Grant monthly items once per period, by saving the last period granted. Compute perks from the current status instead of saving "is member" as permanent data.

## Related skills

`roblox-game-passes`, `roblox-webhooks`, `roblox-live-ops`

## Official docs

- [Subscriptions](https://create.roblox.com/docs/production/monetization/subscriptions)
