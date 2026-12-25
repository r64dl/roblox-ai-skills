---
name: roblox-trading-hub
description: Build a trading hub where players post have and want listings, browse stands, meet and swap safely. Use for trade plazas, collectible swap games, card or toy trading and market places.
license: MIT
metadata:
  category: games-media-social
---

# Trading hubs

A hub is where a collection turns into conversation. Players come to find one missing item, and stay to look at what everyone else has. Your job is to make finding a partner fast and cheating very hard.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Data, value hints and scam defense are in `references/design.md`.

The swap itself, with two confirms and an atomic save, is covered by `roblox-trading`. This skill covers the market around it. Trade only items from your own game, with your own art. Do not build around other games' items or names.

## Core loop

1. Collect something worth showing.
2. Post what you have and what you want.
3. Browse stands or a search board.
4. Meet, open a trade window, inspect, confirm twice.
5. Fill a gap in your collection and set a new goal.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Stand plaza | Walking a busy market | Readable stands |
| Listing board | Finding an exact item | Search and filters |
| Trade table | Quick face to face swaps | The confirm screen |
| Merchant tycoon | Buying low, selling high | Price movement that can be learned |
| Collect and trade | Completing a set | Sources of items |

## Build order

1. Inventory with unique item ids (`roblox-inventory`).
2. A source of items that is fun alone.
3. The trade window (`roblox-trading`) and logs.
4. Listings and stands.
5. Search, wishlists and cross-server listings (`roblox-memory-stores`).

Do not open trading until saving is solid. A duplication bug ruins an economy for good.

## The key system

A listing is a public promise about items the player owns right now. The server builds it from ids, checks ownership, and drops it when the items leave.

```luau
-- ServerScriptService/Listings.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local CATALOG: { [string]: boolean } = { redKite = true, tinRobot = true, moonLamp = true }
local MAX_ITEMS, MAX_WANTS, POST_COOLDOWN = 6, 4, 5

type Listing = { owner: number, itemIds: { string }, wants: { string } }

local board: { [number]: Listing } = {}
local lastPost: { [Player]: number } = {}

local post = Instance.new("RemoteFunction")
post.Name = "Listing"
post.Parent = ReplicatedStorage

-- your inventory service keeps one Configuration per owned item,
-- named by unique id, with a "Kind" attribute, under player.Inventory
local function owns(player: Player, itemId: string): boolean
	local folder = player:FindFirstChild("Inventory")
	local item = folder and folder:FindFirstChild(itemId)
	return item ~= nil and item:GetAttribute("Locked") ~= true
end

local function cleanList(raw: unknown, limit: number, valid: (string) -> boolean): { string }?
	if typeof(raw) ~= "table" then
		return nil
	end
	local result: { string } = {}
	local seen: { [string]: boolean } = {}
	for _, value in raw :: { [unknown]: unknown } do
		if typeof(value) ~= "string" or seen[value] or not valid(value) then
			return nil
		end
		seen[value] = true
		table.insert(result, value)
		if #result > limit then
			return nil
		end
	end
	return result
end

local function view(): { Listing }
	local list: { Listing } = {}
	for userId, listing in board do
		local player = Players:GetPlayerByUserId(userId)
		local valid = player ~= nil
		for _, id in listing.itemIds do
			valid = valid and player ~= nil and owns(player, id)
		end
		if valid then
			table.insert(list, listing)
		else
			board[userId] = nil
		end
	end
	return list
end

post.OnServerInvoke = function(player: Player, action: unknown, items: unknown, wants: unknown): unknown
	if action == "Browse" then
		return view()
	elseif action == "Remove" then
		board[player.UserId] = nil
		return true
	end
	local now = os.clock()
	if action ~= "Post" or now - (lastPost[player] or 0) < POST_COOLDOWN then
		return false
	end
	local offered = cleanList(items, MAX_ITEMS, function(id)
		return owns(player, id)
	end)
	local wanted = cleanList(wants, MAX_WANTS, function(kind)
		return CATALOG[kind] == true
	end)
	if not offered or not wanted or #offered == 0 then
		return false
	end
	lastPost[player] = now
	board[player.UserId] = { owner = player.UserId, itemIds = offered, wants = wanted }
	return true
end

Players.PlayerRemoving:Connect(function(player)
	board[player.UserId] = nil
	lastPost[player] = nil
end)
```

Listings use choices from your catalog instead of typed text, so there is nothing to filter and no room for off-platform requests. A listing never moves items; only the trade window does.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Item kinds at launch | 60 to 120 |
| Items per listing | 6 |
| Wants per listing | 4 |
| Post cooldown | 5 s |
| New account trade unlock | After 30 minutes of play |
| Server size | 20 to 30 |

## Map and interface

- Stands show item pictures and names, large enough to scan while walking.
- A board at spawn searches all listings here and can teleport you to the stand.
- The trade screen shows both sides large, rarity in words, and a warning when one side is much smaller.
- Keep a trade history the player can read.

## Money

Hubs sell bigger or styled stands, signs, extra listing slots and cosmetic effects; `references/games.md` shows prices. Do not sell the items' trade advantage, hidden value or a paid middleman that replaces your safe window. Trading paid random items has extra rules, and Roblox limits it for some players. Follow `roblox-paid-random-items` and check the policy service before allowing it.

## Common mistakes

- Swaps done in two separate saves.
- Listings that stay after the item is gone.
- Chat-only deals that depend on trust.
- No sink, so every item becomes worthless.
- Outside value lists deciding everything. Give players your own history.

## Test before launch

- List an item you do not own, a duplicate id and a huge table.
- Trade away a listed item and browse again.
- Leave during a trade on each side.
- Read the trade screen on a small phone.

## Related skills

`roblox-trading`, `roblox-inventory`, `roblox-memory-stores`, `roblox-economy-balance`, `roblox-paid-random-items`, `roblox-secure-remotes`

## Official docs

- [Memory stores](https://create.roblox.com/docs/cloud-services/memory-stores)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
- [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items)
