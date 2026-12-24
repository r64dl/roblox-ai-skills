---
name: roblox-ad-rules
description: Check promotions, sponsorships, giveaways and brand deals against Roblox advertising rules, including limits for players under 13. Use before accepting a sponsor, adding branded content or running a giveaway.
license: MIT
metadata:
  category: marketing
---

# Ad rules

Rules change, and this is not legal advice. Read the linked page and the Roblox Advertising Standards before you sign anything.

## Is it an ad?

Roblox treats content in a game as an ad if **either** is true:

1. It is there in exchange for any compensation: money, items or favors.
2. It promotes a product, service, event or person **outside** Roblox. This includes your own merchandise.

A sign for your next update in your own game is normally not one. A poster for your T-shirt shop is.

## If it is an ad

- Register the campaign in Ads Manager under **Ad integrations**, and submit every asset for review. At least 5 days before the start is recommended.
- Show the **Ad** label where players first meet it, readable from a distance. For players of 12 and under, use larger labels, more often.
- Check each player with `AdService:GetCampaignEligibilityAsync(campaignId)` before you show it.
- Register impression sources, so that visits are counted.
- Plan for Roblox's share of the campaign, charged per 1,000 qualified visits. Look up the present rates and starting date, and put the cost in your price.

```luau
--!strict
-- LocalScript: branded content stays hidden unless this player may see it
local AdService = game:GetService("AdService")
local CAMPAIGN_ID = "your-campaign-id"

local function mayShow(): boolean
	local ok, result = pcall(function()
		return AdService:GetCampaignEligibilityAsync(CAMPAIGN_ID)
	end)
	return ok and result.IsEligible == true
end

local branded = workspace:WaitForChild("BrandedArea", 10)
if branded and not mayShow() then
	branded:Destroy() -- local only, so the place must still look complete
end
```

## Rewards for ads

A free or cheaper thing of value that a player **keeps** because they interacted with an ad may only go to players of **13 or older**. Interaction includes watching, visiting a branded area, finishing a branded quest, following, joining a group or using a code. Put those rewards in a separate 13+ campaign.

For all ages instead: items at the normal price, boosts that end with the campaign, a ranking without a prize.

Rewards for completing video ads must not be random items.

## Giveaways

- Say what, how many, who may join, the end date and how the winner is chosen.
- Never ask for passwords, cookies or personal details. Winners do not pay anything.
- No Robux for likes, follows, visits or ratings.
- Deliver what you promised, and say in public that it was delivered.
- Many countries have laws for prize draws. When money is involved, or players are young, ask someone who knows them.

## Younger players

- They often cannot tell an ad from the game. Say it plainly, in a few words.
- No pressure: "Only today!" when it is not true, "your friends all have it", sad characters when they do not buy.
- Do not send them to outside apps or shops.
- Collect no contact details.

## Before a brand deal

- [ ] The brand is allowed on Roblox and suits all your players
- [ ] Written contract: content, dates, price, approval, end of campaign, who pays Roblox's share
- [ ] A parent or guardian signs if you are under 18
- [ ] Rights for logos, music and characters
- [ ] Registered, labeled, checked for each player
- [ ] The game looks complete without the branded content
- [ ] It is removed on the end date

## Common mistakes

| Mistake | Better |
| --- | --- |
| A Discord invite on a wall | "Links are on our game's page" |
| "Follow us for 500 coins" | A code in an update post for everyone |
| Hidden sponsor in a video | "Ad" said and shown at the start |
| Copying a famous character for a thumbnail | Your own character |
| "Free Robux" in a title | The best true thing in the game |

## Related skills

`roblox-content-policy`, `roblox-ads-rewards`, `roblox-creator-partnerships`, `roblox-community-building`

## Official docs

- [Ad integrations](https://create.roblox.com/docs/production/promotion/ad-integrations)
- [Social media links](https://create.roblox.com/docs/production/promotion/social-media-links)
- [Roblox Kids and Select](https://create.roblox.com/docs/production/publishing/kids-and-select)
