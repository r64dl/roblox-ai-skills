---
name: roblox-donation-booths
description: Build a donation booth game with claimable stands, filtered signs, official Robux transfers or purchases, raised totals and anti-spam rules. Use for booth plazas, tip stages or stand games.
license: MIT
metadata:
  category: games-media-social
---

# Donation booths

A booth game is a street fair. Someone sets up a stand, says something about themselves or shows something they made, and passers-by choose whether to give. The fun is the personality of the stands. Pressure and pity ruin it.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Booth data, decoration and leaderboards are in `references/design.md`.

Robux rules change. Use only official Roblox purchase and transfer prompts, never promise anything Roblox does not deliver, and read the current [Robux transfers](https://create.roblox.com/docs/production/monetization/robux-transfers) page before you build.

## Core loop

1. Claim a free stand.
2. Write a short sign and pick a look for the booth.
3. Stand, chat, perform or show art.
4. Visitors browse, some give, everyone sees a thank you.
5. Totals and decorations grow, and the player returns to their style.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Open plaza | A stand of their own | Claiming and decorating |
| Talent stage | Performing for tips | Turns and audience view |
| Outfit or art market | Showing creations | Preview of the work |
| Queue stage | A guaranteed turn | A fair line |

## Build order

1. Booths that can be claimed and released.
2. Filtered signs (`roblox-text-filtering`).
3. The transfer or purchase flow with saved totals.
4. Thank you effects and a board.
5. Decoration, emotes and music with approved audio.

## The key system

Robux transfers are started on the server with `PromptRobuxTransferAsync`. The docs state that only Roblox Plus subscribers can send them, within set amount limits, and that your game earns a share. Count money only when a receipt arrives, and record each receipt once.

```luau
-- ServerScriptService/Booths.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local MarketplaceService = game:GetService("MarketplaceService")
local DataStoreService = game:GetService("DataStoreService")

type Totals = { raised: number, given: number, seen: { [string]: boolean } }

local store = DataStoreService:GetDataStore("BoothTotals_v1")
local booths = workspace:WaitForChild("Booths")
local give = Instance.new("RemoteEvent")
give.Name = "Give"
give.Parent = ReplicatedStorage

local AMOUNTS: { [number]: boolean } = { [10] = true, [50] = true, [100] = true, [500] = true }
local RANGE = 20
local busy: { [Player]: boolean } = {}

give.OnServerEvent:Connect(function(player: Player, booth: unknown, amount: unknown)
	if busy[player] or typeof(booth) ~= "Instance" or typeof(amount) ~= "number" or not AMOUNTS[amount] then
		return
	end
	if not booth:IsA("Model") or booth.Parent ~= booths then
		return
	end
	local ownerId = booth:GetAttribute("OwnerId")
	local character = player.Character
	if typeof(ownerId) ~= "number" or ownerId == player.UserId or not character then
		return
	end
	if (character:GetPivot().Position - booth:GetPivot().Position).Magnitude > RANGE then
		return
	end
	if not Players:GetPlayerByUserId(ownerId) then
		return
	end
	busy[player] = true
	local ok, problem = pcall(function()
		local eligibility = MarketplaceService:CanUsersTransferRobuxAsync(player, ownerId)
		if eligibility == Enum.RobuxTransferEligibility.Eligible then
			MarketplaceService:PromptRobuxTransferAsync(player, ownerId, amount)
		else
			give:FireClient(player, "Unavailable")
		end
	end)
	if not ok then
		warn(problem)
	end
	task.wait(3)
	busy[player] = nil
end)

local function record(userId: number, field: "raised" | "given", amount: number, purchaseId: string): boolean
	local ok, result = pcall(function()
		return store:UpdateAsync(tostring(userId), function(old: any)
			local totals: Totals = old or { raised = 0, given = 0, seen = {} }
			local key = field .. purchaseId
			if not totals.seen[key] then
				totals.seen[key] = true
				if field == "raised" then
					totals.raised += amount
				else
					totals.given += amount
				end
			end
			return totals
		end)
	end)
	return ok and result ~= nil
end

local function handler(field: "raised" | "given"): (any) -> Enum.ReceiptDecision
	return function(info: any)
		local player = Players:GetPlayerByUserId(info.PlayerId)
		if not player or not record(info.PlayerId, field, info.CurrencySpent, info.PurchaseId) then
			return Enum.ReceiptDecision.NotProcessedYet
		end
		give:FireClient(player, "Thanks", field, info.CurrencySpent)
		return Enum.ReceiptDecision.Processed
	end
end

MarketplaceService:BindReceiptHandler(Enum.ReceiptType.RobuxTransferSender, handler("given"))
MarketplaceService:BindReceiptHandler(Enum.ReceiptType.RobuxTransferReceiver, handler("raised"))

Players.PlayerRemoving:Connect(function(player)
	busy[player] = nil
end)
```

A booth claim script sets `OwnerId` and clears it when the owner leaves. The receiver amount is what the receipt reports, which can differ from what was sent.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Server size | 20 to 30 |
| Booths | One per player slot, or 24 with a fair wait |
| Sign length | 80 characters |
| Preset amounts | 4 choices inside the allowed range |
| Give range | 20 studs |
| Idle release | 10 minutes away from the booth |

## Map and interface

- Booths in open rows or a ring, all visible from spawn.
- Sign text large enough to read from 15 studs.
- The give panel shows the receiver's name and exact amount before the Roblox prompt.
- A small board of recent thank yous, with an opt out.

## Money

Games here sell booth skins, sign styles, boombox control, disguises and vehicles. Sell expression. Never sell a better position that hides free players, and never sell anything that pretends to raise the chance of receiving Robux.

## Common mistakes

- Adding to totals when the prompt opens instead of on the receipt.
- Signs that beg, promise returns or ask for off-platform contact.
- Unfiltered text.
- Scams such as fake prompts or look-alike amounts.
- Nothing to do except ask.

## Test before launch

- Decline a prompt and confirm no total changes.
- A non-subscriber gets a clear, kind message.
- Deliver the same receipt twice in a test and count once.
- Owner leaves during a prompt.

## Related skills

`roblox-text-filtering`, `roblox-leaderboards`, `roblox-datastores`, `roblox-game-passes`, `roblox-developer-products`, `roblox-content-policy`

## Official docs

- [Robux transfers](https://create.roblox.com/docs/production/monetization/robux-transfers)
- [Passes](https://create.roblox.com/docs/production/monetization/passes)
- [Developer products](https://create.roblox.com/docs/production/monetization/developer-products)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
