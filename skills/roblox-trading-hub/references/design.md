# Trading hubs: deeper design

## Item data

```luau
export type ItemKind = {
	id: string,
	name: string,
	set: string,
	rarity: "common" | "uncommon" | "rare" | "epic",
	source: string,
	retired: boolean,
}

export type OwnedItem = {
	uid: string,
	kind: string,
	obtainedAt: number,
	trades: number,
	lockedUntil: number,
}
```

A unique id per copy lets you trace duplicates. If two live copies ever share an id, freeze both and investigate. `lockedUntil` gives a cooldown after a trade, which slows stolen or duplicated items.

## Showing value without setting prices

Players want to know whether a swap is fair. Give them facts you control: how many copies exist, how rare the source is and how often the kind was traded this week. A trade-count window is easy:

```luau
local function rollingCount(times: { number }, now: number, window: number): number
	local kept = 0
	for i = #times, 1, -1 do
		if now - times[i] > window then
			table.remove(times, i)
		else
			kept += 1
		end
	end
	return kept
end

return rollingCount
```

Do not show a single official price. It turns the market into arithmetic and invites manipulation.

## Wishlists and matching

Let each player star wanted kinds. When a listing in the server offers one, mark the stand with an icon only that player sees. When two players want what the other has, suggest it to both and let either ignore it.

## Cross-server listings

Store short listings in a memory store sorted map with an expiry of a few minutes, refreshed while the player stays. Showing a remote listing can offer a teleport to that server, but always re-check ownership when they meet. The remote copy is only an advertisement.

## The market board

The board is the search engine of the hub. Let players filter by set, by kind they own and by what they are missing. Sort newest first by default, since value sorting needs prices you do not set. Each result shows the offered items, the wants, the owner's display name and whether they are free or already in a trade. Tapping a result walks or teleports the viewer to the stand and marks it. Refresh at most every few seconds and send only the page being shown.

A trade request should be easy to decline without a word. After a decline, block repeat requests from the same player for a minute, so a popular owner is not buried.

## Scam defense

- Any change to an offer clears both confirms and starts a short countdown.
- Items are shown with picture, name and rarity, never name alone, so look-alikes are obvious.
- Refuse promises about later delivery. Only what is on the table moves.
- Block trading from blocked users and add a do not disturb switch.
- Log both sides of every trade, and keep a support tool to view them.

## Sources and sinks

A hub needs items flowing in from play and flowing out. Sinks: crafting several commons into a display piece, upgrading a stand with duplicates, seasonal collection rewards that consume copies. Announce before retiring an item, and keep your word about whether it returns.

## Progression

Set pages with rewards, a collector level, stand styles earned by completing sets, and badges for honest milestones such as ten different trade partners. Avoid rewards for raw trade count, which friends farm by swapping back and forth.

## Server and performance

Stands show up to six images, loaded once. Do not spawn a full model for every item on every stand; use pictures and render the model only in the inspect view.

## Onboarding

Give a new player three starter items, one of them a duplicate, and a computer trader who asks for that duplicate in return for a missing piece. The player learns the two confirms with nothing at risk. Make the practice trader clearly a character, not a disguised player. After that, open the board with the player's missing items already filtered.

## Measuring health

Watch completed trades per active player, the share of trades that are one-sided, the number of players who hold most copies of each rare kind and support requests about lost items. A sharp rise in any of these after an update is a reason to pause the new source and read the logs.

## Controls and accessibility

Touch: tap an item to add, hold to inspect. Gamepad: bumpers switch sides, one button confirms with a hold. Write rarity in words and shape as well as color. Give a slow mode that lengthens the confirm countdown.

## First three updates

1. Search, sorting and fixes from trade logs.
2. A new set with a new way to earn it.
3. Cross-server search or a seasonal market day.

## Checklist

- [ ] Every item has a unique id and a history.
- [ ] The swap is atomic and confirmed twice.
- [ ] Listings cannot include unowned or locked items.
- [ ] No typed text in listings.
- [ ] Paid random item rules reviewed.
