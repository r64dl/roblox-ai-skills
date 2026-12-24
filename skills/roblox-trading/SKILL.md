---
name: roblox-trading
description: Build safe player-to-player trading with confirmation, anti-scam and anti-duplication protection. Use when players should exchange items or pets.
license: MIT
metadata:
  category: systems
---

# Trading

Trading attracts scammers and duplication bugs. Build it as a state machine on the server.

## States

`Requested`, `Open`, `Locked` (both ready, countdown running), `Completing`, then `Done` or `Cancelled`.

- Any change to either offer clears **both** confirmations and restarts the countdown.
- Countdown of 3 to 5 seconds after the last change. Highlight what changed.
- Offers list item uids, which the server looks up. The client never describes the item.
- Leaving, dying, or walking away cancels.

## The swap

```luau
type Item = { uid: string, id: string }
type Bag = { [string]: Item }

local function swap(bagA: Bag, bagB: Bag, offerA: { string }, offerB: { string }): boolean
	-- 1. check everything before changing anything
	local seen: { [string]: boolean } = {}
	for _, uid in offerA do
		if not bagA[uid] or seen[uid] then
			return false
		end
		seen[uid] = true
	end
	for _, uid in offerB do
		if not bagB[uid] or seen[uid] then
			return false
		end
		seen[uid] = true
	end
	-- 2. move in one go, with no yields
	for _, uid in offerA do
		bagB[uid], bagA[uid] = bagA[uid], nil :: any
	end
	for _, uid in offerB do
		bagA[uid], bagB[uid] = bagB[uid], nil :: any
	end
	return true
end

print(swap({ a = { uid = "a", id = "Cat" } }, {}, { "a" }, {}))
```

Also check capacity for both sides, that items are tradeable, and that neither is equipped or listed elsewhere.

## Duplication

The usual cause: A's data saves, B's does not, and the server crashes. Two data store keys cannot be written atomically. To reduce the risk:

1. Require session locking on player data.
2. Save both players right after the swap, and pause trading for them until both succeed.
3. Write a trade record with a unique id, and store recent trade ids in each profile, so a half-finished trade can be repaired on next load.
4. Track uids. If one uid appears in two inventories, flag it.

## Rules and safety

- Check `PolicyService:GetPolicyInfoForPlayerAsync(player).IsPaidItemTradingAllowed` before letting a player trade items bought with Robux, directly or indirectly.
- Keep a log so support can review reports.
- Warn that trades are final. Do not offer "trust trades".
- Set a minimum level or playtime to slow down alt accounts.

## Related skills

`roblox-inventory`, `roblox-player-data`, `roblox-content-policy`, `roblox-secure-remotes`

## Official docs

- [Paid random items policy guidelines](https://create.roblox.com/docs/production/monetization/paid-random-items)
- [Implement player data and purchasing systems](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing)
