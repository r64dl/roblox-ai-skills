---
name: roblox-paid-random-items
description: Follow Roblox rules for eggs, crates, spins and luck boosts bought with Robux, including odds display and regional limits. Use whenever randomness and Robux meet.
license: MIT
metadata:
  category: monetization
---

# Paid random items

Read the current policy before launch. This is a summary, not legal advice.

## Does it apply?

Yes, if the player pays Robux **or currency that can be bought with Robux** for a random result. That includes spin tickets, upgrade chances and luck boosts. If the currency can only be earned by playing, odds are not required, though showing them is still good.

## Requirements

1. **Show the odds before payment**, as numeric percentages for every possible outcome, adding up to 100%. "Rare" or "low chance" is not enough.
2. If something changes the odds, show the new ones.
3. **Respect region rules** for each player:

```luau
local PolicyService = game:GetService("PolicyService")
local Players = game:GetService("Players")

local function loadPolicy(player: Player)
	local allowed, trading = false, false -- safe values if the check fails
	local ok, policy = pcall(function()
		return PolicyService:GetPolicyInfoForPlayerAsync(player)
	end)
	if ok then
		allowed = not policy.ArePaidRandomItemsRestricted
		trading = policy.IsPaidItemTradingAllowed
	end
	player:SetAttribute("PaidRandomAllowed", allowed)
	player:SetAttribute("PaidTradingAllowed", trading)
end

Players.PlayerAdded:Connect(loadPolicy)
```

Check it on the server in the purchase path as well. Hiding the button is not enough. Restricted players must not pay for random items in any way, including through purchasable currency. Offer them a path to earn the item, or a direct purchase.

4. Generate the display from the same table the roll uses, so they always match.
5. Do not present it like a casino. Avoid slot machines, roulette or card tables with a stake.

## Friendlier alternatives

Direct purchase, a rotating shop, a pity counter that players can see, "choose 1 of 3", or duplicates turned into tokens for a chosen item. These often earn as much with fewer complaints and restrictions.

## Related skills

`roblox-loot-tables`, `roblox-content-policy`, `roblox-pets`

## Official docs

- [Paid random items policy guidelines](https://create.roblox.com/docs/production/monetization/paid-random-items)
- [PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService)
