---
name: roblox-vehicle-collection-tycoon
description: Build a car dealership, garage or vehicle collecting game with showrooms, buying, restoring, selling and driving owned cars. Use for dealership tycoons, car flipping, auctions or roll-for-cars games.
license: MIT
metadata:
  category: games-building-vehicles
---

# Vehicle collection tycoons

The player wants to own more and better machines, look at them lined up and drive them past other people. The business is how they pay for that.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. Get a vehicle: buy, win at auction, unbox or restore.
2. Improve it: wash, repair, paint, tune.
3. Decide: display it for income, drive it or sell it.
4. Spend on showroom space, tools and better sources.
5. Drive out to show it, race or find the next deal.

The keep or sell choice is the heart of it. Make keeping pay a little over time and selling pay a lot now.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Dealership | A growing showroom | Display, income and variety |
| Flip and restore | Turning rust into shine | Repair minigames and price feedback |
| Auction hunter | Guessing what is under the cover | Fair bidding and hints |
| Collector rolls | The rare pull | Honest odds and a great garage |
| Drive and own | Cruising with friends | Handling and the map |

## Build order

1. One drivable car that feels good (`roblox-vehicles`).
2. Buy a second car and switch between them.
3. A showroom plot where owned cars stand and earn.
4. A source with choice, such as a used lot with changing stock.
5. Saving cars by id (`roblox-player-data`).
6. Restoring, auctions or trading.

## The key system

Each car a player owns is a record with its own id and condition. The server creates the offers, so a client never names a price, and every change is checked against the record.

```luau
-- ServerScriptService/Garage.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Car = { model: string, condition: number }
type Offer = { id: string, price: number, expires: number }
type Garage = { cash: number, cars: { [string]: Car }, slots: number, offer: Offer?, nextId: number, last: number }

local CATALOG: { [string]: number } = { Hatch = 500, Pickup = 1400, Coupe = 4000 }

local remote = Instance.new("RemoteFunction")
remote.Name = "Garage"
remote.Parent = ReplicatedStorage

local garages: { [Player]: Garage } = {}
local rng = Random.new()

local function count(cars: { [string]: Car }): number
	local total = 0
	for _ in cars do
		total += 1
	end
	return total
end

local function worth(car: Car): number
	return math.floor((CATALOG[car.model] or 0) * (0.4 + 0.6 * car.condition))
end

remote.OnServerInvoke = function(player: Player, action: unknown, arg: unknown): (boolean, any)
	local garage = garages[player]
	if not garage or typeof(action) ~= "string" or typeof(arg) ~= "string" then
		return false, "Bad request"
	end
	local now = os.clock()
	if now - garage.last < 0.3 then
		return false, "Slow down"
	end
	garage.last = now

	if action == "BuyUsed" then
		local price = CATALOG[arg]
		if not price then
			return false, "Unknown car"
		end
		local cost = math.floor(price * 0.6)
		if garage.cash < cost or count(garage.cars) >= garage.slots then
			return false, "No cash or no space"
		end
		garage.cash -= cost
		garage.nextId += 1
		local id = tostring(garage.nextId)
		garage.cars[id] = { model = arg, condition = rng:NextNumber(0.1, 0.5) }
		return true, id
	end

	local car = garage.cars[arg]
	if not car then
		return false, "Not your car"
	end
	if action == "AskOffer" then
		local offer: Offer = { id = arg, price = math.floor(worth(car) * rng:NextNumber(0.9, 1.15)), expires = now + 20 }
		garage.offer = offer
		return true, offer.price
	elseif action == "Sell" then
		local offer = garage.offer
		if not offer or offer.id ~= arg or now > offer.expires or count(garage.cars) <= 1 then
			return false, "No offer, or this is your only car"
		end
		garage.cars[arg] = nil
		garage.offer = nil
		garage.cash += offer.price
		return true, garage.cash
	end
	return false, "Unknown action"
end

local function added(player: Player)
	garages[player] = { cash = 1000, cars = { ["0"] = { model = "Hatch", condition = 0.8 } }, slots = 4, offer = nil, nextId = 0, last = 0 }
end
Players.PlayerAdded:Connect(added)
for _, player in Players:GetPlayers() do
	added(player)
end
Players.PlayerRemoving:Connect(function(player)
	garages[player] = nil
end)
```

Nothing here yields, so a double click cannot sell one car twice. Restoring raises `condition` through server-checked jobs. Asking again rerolls the offer, so add a longer wait if the spread grows.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First drive | Within 20 seconds of joining |
| First sale profit | 20% to 50% after restoring |
| Second car | Within 3 minutes |
| Showroom slots | 4 at start, more bought |
| Display income | Pays back a car in 20 to 40 minutes |
| Auction length | 20 to 30 seconds, extended by late bids |
| Cars at launch | 15 to 25 with clear differences |

## Map and interface

- Plot, buying source and test road all visible from spawn.
- Each car card shows buy price, value, income and two driving stats.
- Spawn the chosen car from one button, one per player, at a clear pad.
- Warn before selling a rare or modified car, and offer a favorite lock.

## Money

The usual sales are double cash, more slots, special vehicles, faster rolls or repairs and cosmetic paints. `references/games.md` shows prices. Do not use real makes, badges or body designs you have no license for. Invent your own marques. Paid containers with random cars follow `roblox-paid-random-items`.

## Common mistakes

- Client-sent prices or car stats.
- Fifty cars that drive the same.
- Spawned cars left behind until the server crawls.
- Trading before you can trace duplicates.
- Parked display cars simulating physics.

## Test before launch

- Sell a car you do not own, your last car, and the same car twice.
- Leave while driving and while an auction runs.
- Fill every plot with the maximum cars on a phone.
- Flip a car, fall off the map and recover it.
- Check that income from trading between friends cannot loop.

## Related skills

`roblox-vehicles`, `roblox-tycoon`, `roblox-trading`, `roblox-player-data`, `roblox-paid-random-items`, `roblox-driving-world`, `roblox-economy-balance`

## Official docs

- [Physics](https://create.roblox.com/docs/physics)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Intellectual property](https://create.roblox.com/docs/production/publishing/ip-guidelines)
