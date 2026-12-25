# Shop tycoons: deeper design

## Data model

```luau
export type Placed = { item: string, x: number, z: number, turn: number, floor: number }

export type ShopProfile = {
	version: number,
	cash: number,
	rating: number,
	name: string,
	recipes: { [string]: boolean },
	stock: { [string]: number },
	placed: { Placed },
	staff: { { role: string, level: number } },
}

local function income(seats: number, staffRate: number, averagePrice: number, visit: number): number
	-- customers per second is limited by the scarcer of seats and staff
	local perSecond = math.min(seats / visit, staffRate)
	return perSecond * averagePrice
end

return { income = income }
```

The bottleneck formula is the heart of the upgrade game. Show it to players as arrows or warnings: "waiting for a seat", "waiting for food". A shop name typed by a player must go through text filtering before anyone else sees it.

## Second mechanic: judged craft

For barbers, tattooists, decorators and cake makers, the job is a shape to match. Store the target as a set of cells and score the difference.

```luau
local function score(target: { boolean }, made: { boolean }): number
	local right, wrong = 0, 0
	for index, wanted in target do
		if made[index] then
			if wanted then
				right += 1
			else
				wrong += 1
			end
		end
	end
	local total = 0
	for _, wanted in target do
		if wanted then
			total += 1
		end
	end
	return math.clamp((right - wrong * 0.5) / math.max(total, 1), 0, 1)
end

return score
```

The server should receive the list of edits and check how many arrive per second. Free drawing that other players can see needs moderation thought. Stencils and color palettes avoid most of it.

## Prices as a choice

If players set prices, make demand fall smoothly: at the fair price most customers buy, at double the price few do. Show a face that reacts. Cap the range so one shop cannot print money, and restock costs should move a little from day to day.

## Customers

Customers can be simple: walk to a free seat, wait, pay, leave. Move them along fixed waypoints where possible, and use pathfinding only when furniture can block the way. Draw them on clients when there are many. Give a few regulars names, favorite dishes and a short line, and players will remember them. Invent these characters yourself.

## Content plan

| Stage | Adds | Why it matters |
| --- | --- | --- |
| Stall | 2 recipes | Learn the job |
| Small shop | Seats, decor | Ownership |
| Full kitchen | Parallel cooking | Juggling |
| Staff | Waiter, cook, restocker | Managing |
| Second floor | Special guests | Show and prestige |

Each new recipe should introduce a station or a timing twist, not just a price.

## Progression

- Stars from ratings open recipes. Cash buys things. Two currencies of progress stop one grind from doing everything.
- Daily special orders give a reason to use old recipes (`roblox-daily-rewards`).
- Offline earnings from staff only, at a reduced rate, capped at 8 hours.
- Moving to a new town or street works as a rebirth that keeps the decor collection.

## Server size and social play

Six to eight plots on one street is comfortable. Let friends work in each other's shops with permission given by the owner, checked on the server, and removable at once. Visitors may eat and tip with in-game cash, with a cooldown so two accounts cannot farm each other. Never allow tips in Robux outside official purchase flows.

## Performance

- Customers without `Humanoid` objects, or with most states disabled.
- Rebuild a plot over several frames when a player joins.
- Limit placed items per plot and show the limit.
- One server loop for all cooking timers.

## Controls and accessibility

- Touch: proximity prompts with large targets; hold actions under one second.
- Gamepad: every station usable with one face button, shoulder buttons to rotate furniture.
- Order pictures plus names, so color is not the only clue.
- A relaxed mode where customers never leave.

## First three updates

1. Week 1: fix the slowest upgrade gap and add five decor pieces.
2. Week 3: a new station type and a seasonal menu.
3. Week 6: visiting and helping friends.

## Checklist

- [ ] First sale under 45 seconds.
- [ ] Every upgrade changes something visible.
- [ ] Staff never make playing pointless.
- [ ] A shop loads identically after rejoining.
- [ ] Typed names are filtered.
