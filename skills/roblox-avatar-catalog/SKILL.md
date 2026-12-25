---
name: roblox-avatar-catalog
description: Build an avatar catalog and outfit maker with search, try on, saved outfits, purchase prompts, themes and sharing. Use for catalog editors, outfit inspiration feeds or dress and vote games.
license: MIT
metadata:
  category: games-media-social
---

# Avatar catalog and outfit makers

A fitting room that never closes. Players try things they would never buy, find one they love, and want someone to see it. Speed matters: every slow try on costs you an outfit.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Search, outfits and social features are in `references/design.md`.

For themed runway rounds in depth, see `roblox-dress-up`.

## Core loop

1. See your avatar large, with categories beside it.
2. Search or browse, tap to try, tap again to remove.
3. Save the outfit to a slot.
4. Show it: pose, rate, runway or copy a friend's look.
5. Buy a favorite through the official prompt, or keep it for this game only.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Free editor | Trying everything | Search speed and filters |
| Outfit gallery | Copying a great look | Curation and safety |
| Theme contest | Competing | Fair voting |
| Item creator | Painting their own | Tools and moderation |

## Build order

1. Try on five fixed items, server side.
2. Catalog search with `AvatarEditorService:SearchCatalogAsync`.
3. Remove, undo and reset to original.
4. Saved outfits (`roblox-datastores`).
5. Purchase prompts and saving to Roblox.
6. Social: poses, ratings, copy look with consent.

## The key system

The client searches. The server applies. It accepts only an asset id, asks the platform what kind of asset that is, and puts it in the matching slot of a `HumanoidDescription`.

```luau
-- ServerScriptService/TryOn.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local MarketplaceService = game:GetService("MarketplaceService")

local remote = Instance.new("RemoteFunction")
remote.Name = "TryOn"
remote.Parent = ReplicatedStorage

local SINGLE: { [number]: string } = {
	[Enum.AvatarAssetType.Shirt.Value] = "Shirt",
	[Enum.AvatarAssetType.Pants.Value] = "Pants",
	[Enum.AvatarAssetType.TShirt.Value] = "GraphicTShirt",
	[Enum.AvatarAssetType.Face.Value] = "Face",
}
local MULTI: { [number]: string } = {
	[Enum.AvatarAssetType.Hat.Value] = "HatAccessory",
	[Enum.AvatarAssetType.HairAccessory.Value] = "HairAccessory",
	[Enum.AvatarAssetType.FaceAccessory.Value] = "FaceAccessory",
	[Enum.AvatarAssetType.BackAccessory.Value] = "BackAccessory",
}
local MAX_PER_SLOT = 3

local typeCache: { [number]: number } = {}
local busy: { [Player]: boolean } = {}

local function assetType(id: number): number?
	if typeCache[id] then
		return typeCache[id]
	end
	local ok, info = pcall(function()
		return MarketplaceService:GetProductInfoAsync(id, Enum.InfoType.Asset)
	end)
	if ok and typeof(info.AssetTypeId) == "number" then
		typeCache[id] = info.AssetTypeId
		return info.AssetTypeId
	end
	return nil
end

local function toggle(description: HumanoidDescription, kind: number, id: number): boolean
	local fields = description :: any -- the slot name is chosen at run time
	local single = SINGLE[kind]
	if single then
		fields[single] = if fields[single] == id then 0 else id
		return true
	end
	local slot = MULTI[kind]
	if not slot then
		return false
	end
	local worn = string.split(fields[slot], ",")
	local kept: { string } = {}
	local removed = false
	for _, value in worn do
		if value == tostring(id) then
			removed = true
		elseif value ~= "" then
			table.insert(kept, value)
		end
	end
	if not removed then
		if #kept >= MAX_PER_SLOT then
			table.remove(kept, 1)
		end
		table.insert(kept, tostring(id))
	end
	fields[slot] = table.concat(kept, ",")
	return true
end

remote.OnServerInvoke = function(player: Player, assetId: unknown): unknown
	if typeof(assetId) ~= "number" or assetId ~= assetId or assetId % 1 ~= 0 or assetId <= 0 then
		return false
	end
	if busy[player] then
		return false
	end
	busy[player] = true
	local ok, result = pcall(function()
		local kind = assetType(assetId)
		local character = player.Character
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if not kind or not humanoid then
			return false
		end
		local description = humanoid:GetAppliedDescription()
		if not toggle(description, kind, assetId) then
			return false
		end
		humanoid:ApplyDescriptionAsync(description)
		return true
	end)
	task.wait(0.3)
	busy[player] = nil
	return ok and result
end

Players.PlayerRemoving:Connect(function(player)
	busy[player] = nil
end)
```

Extend the two tables for layered clothing, bundles and animations after you test how each behaves. Block ids you do not want in your game with a deny list.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Search results per page | 24 to 30 |
| Try on cooldown | 0.3 s |
| Accessories per slot | 3 |
| Free outfit slots | 5 to 10 |
| Server size | 15 to 30 |
| Theme round, if any | 4 to 5 minutes dressing |

## Map and interface

- The avatar is the center; the catalog takes one side, never the middle.
- Category tiles with pictures, a search box, a price filter.
- Always show Undo, Reset and the price of what is worn.
- A mirror room or photo corner for showing off.

## Money

Passes seen here sell extra slots, custom chat bubbles, more votes, emotes and fun vehicles. Item sales happen through official prompts such as `PromptPurchase` or `PromptBulkPurchase`, and you should check current docs for what your game earns on them. Try on stays free.

## Common mistakes

- Applying outfits on the client only, so nobody else sees them.
- Fetching item info on every click without a cache.
- Losing the player's original look.
- A public outfit gallery with no report button.
- Buy buttons placed where try on taps land.

## Test before launch

- Send text, negative and enormous ids.
- Spam clicks and reset mid-load.
- Try R6 and R15 settings and very small and tall bodies.
- Browse on a slow connection.

## Related skills

`roblox-avatar-appearance`, `roblox-dress-up`, `roblox-ui-layout`, `roblox-datastores`, `roblox-ugc-accessories`, `roblox-content-policy`

## Official docs

- [Avatar editor service](https://create.roblox.com/docs/players/avatar-editor)
- [Passes](https://create.roblox.com/docs/production/monetization/passes)
- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores)
