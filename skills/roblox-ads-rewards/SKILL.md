---
name: roblox-ads-rewards
description: Earn from rewarded video ads and immersive ads placed inside a game. Use when adding watch-to-earn rewards, billboards or portals.
license: MIT
metadata:
  category: monetization
---

# Ads rewards

Rewards must be a **developer product** of the same game, granted through the normal receipt handler. Robux cannot be a reward. At the time of writing, publishers need to be 13 or older, ID-verified, and have a public game with 2,000 monthly visitors. Check current eligibility.

```luau
-- Server
local AdService = game:GetService("AdService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local watch = ReplicatedStorage.Remotes.WatchAd :: RemoteEvent
local PRODUCT_ID = 111111 -- replace
local busy: { [Player]: boolean } = {}

watch.OnServerEvent:Connect(function(player)
	if busy[player] then
		return
	end
	busy[player] = true
	local ok, result = pcall(function()
		local reward = AdService:CreateAdRewardFromDevProductId(PRODUCT_ID)
		return AdService:ShowRewardedVideoAdAsync(player, reward)
	end)
	busy[player] = nil
	watch:FireClient(player, ok and result == Enum.ShowAdResult.ShowCompleted)
end)
```

```luau
-- Client: ask for availability when the button is about to be seen, not on join
local AdService = game:GetService("AdService")

local function isAvailable(): boolean
	local ok, info = pcall(function()
		return AdService:GetAdAvailabilityNowAsync(Enum.AdFormat.RewardedVideo)
	end)
	return ok and info.AdAvailabilityResult == Enum.AdAvailabilityResult.IsAvailable
end

print(isAvailable())
```

The reward itself arrives in `ProcessReceipt`. Do not grant it again when the ad call returns.

## Placement that works

- When a need appears: revive, double the round reward, finish a timer, one free spin.
- Always optional, with the reward stated before watching.
- Protect the player while the ad plays, or offer it only in safe places.
- Worth about 3 to 5 minutes of play. If it is worth more, the ad replaces the game.
- Add a cooldown and a daily limit.
- Hide the button when no ad is available. Many players are not eligible because of age or region.

## Immersive ads

`AdGui` billboards and `AdPortal` units show ads in the world. Put them where a real ad would be, such as a stadium or a street, facing where players stop. They must not cover gameplay. A player who may not see ads gets a fallback, so make sure the place still looks finished.

## Related skills

`roblox-developer-products`, `roblox-analytics`, `roblox-ad-rules`

## Official docs

- [Rewarded video ads](https://create.roblox.com/docs/production/promotion/rewarded-video-ads)
- [Rewarded Video Playbook](https://create.roblox.com/docs/production/promotion/rewarded-video-playbook)
- [Immersive ads](https://create.roblox.com/docs/production/monetization/immersive-ads)
