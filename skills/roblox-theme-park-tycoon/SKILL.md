---
name: roblox-theme-park-tycoon
description: Build a theme park, water park, zoo, aquarium, hotel or airport tycoon where placed attractions draw simulated guests who queue, rate and pay. Use for park builders and hospitality management.
license: MIT
metadata:
  category: games-building-vehicles
---

# Theme parks, hotels, zoos and airports

The player builds a place and watches strangers enjoy it, or complain. The fun is that layout has consequences: a great ride behind a bad path earns nothing.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. Place an attraction, room, habitat or gate.
2. Guests arrive, choose, queue and use it.
3. They pay and react: happy, bored, hungry or lost.
4. Read the reactions and fix the weakest spot.
5. Earn enough for something bigger.
6. The star rating rises and new kinds of guests appear.

Let the owner ride, swim or walk through their own work. That is the screenshot moment.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Ride park | Designing coasters and slides | The ride itself and track tools |
| Zoo or aquarium | Caring for creatures | Habitats and animal behavior |
| Hotel or motel | Turning a mess into luxury | Cleaning jobs and room upgrades |
| Airport | A busy machine working | Flights, gates and flow |
| Visit-only park | Riding with friends | Set pieces and ride feel |

## Build order

1. A grid plot with a gate, paths and one ride.
2. Guests as data with a visible queue.
3. Income and a single mood reason ("queue too long").
4. Three attractions that appeal to different guests, plus food and toilets.
5. Saving the layout (`roblox-placement-system`, `roblox-player-data`).
6. Ratings, staff, themes, then custom track building.

## The key system

Guests are not characters on the server. Each attraction is a row with a queue length, and the server moves numbers. Clients draw little figures that match.

```luau
-- ServerScriptService/Park.server.luau
local Players = game:GetService("Players")

type Ride = { seats: number, cycle: number, appeal: number, price: number, queue: number, left: number }
type Park = { rides: { Ride }, cash: number, happiness: number }

local QUEUE_PER_SEAT = 4
local parks: { [Player]: Park } = {}
local rng = Random.new()

local function choose(park: Park): Ride?
	local weights: { number } = {}
	local total = 0
	for index, ride in park.rides do
		local room = 1 - ride.queue / (ride.seats * QUEUE_PER_SEAT)
		weights[index] = math.max(0, ride.appeal * room)
		total += weights[index]
	end
	if total <= 0 then
		return nil
	end
	local pick = rng:NextNumber() * total
	for index, ride in park.rides do
		pick -= weights[index]
		if pick < 0 then
			return ride
		end
	end
	return nil
end

local function step(park: Park, dt: number)
	local appeal = 0
	for _, ride in park.rides do
		appeal += ride.appeal
	end
	-- arrivals grow with appeal and mood, and are capped
	local expected = math.min(appeal * 0.02 * park.happiness, 5) * dt
	local arrivals = math.floor(expected)
	if rng:NextNumber() < expected - arrivals then
		arrivals += 1
	end
	local turnedAway = 0
	for _ = 1, arrivals do
		local ride = choose(park)
		if ride then
			ride.queue += 1
		else
			turnedAway += 1
		end
	end
	for _, ride in park.rides do
		ride.left -= dt
		if ride.left <= 0 then
			local riders = math.min(ride.seats, ride.queue)
			ride.queue -= riders
			park.cash += riders * ride.price
			ride.left = ride.cycle
		end
	end
	local target = if turnedAway > 0 then 0.5 else 1
	park.happiness += (target - park.happiness) * math.min(dt / 20, 1)
end

local function added(player: Player)
	local carousel: Ride = { seats = 6, cycle = 12, appeal = 10, price = 3, queue = 0, left = 12 }
	parks[player] = { rides = { carousel }, cash = 0, happiness = 1 }
end
Players.PlayerAdded:Connect(added)
for _, player in Players:GetPlayers() do
	added(player)
end
Players.PlayerRemoving:Connect(function(player)
	parks[player] = nil
end)

task.spawn(function()
	while true do
		local dt = task.wait(1)
		for player, park in parks do
			step(park, dt)
			player:SetAttribute("Cash", math.floor(park.cash))
			player:SetAttribute("Happiness", math.floor(park.happiness * 100))
		end
	end
end)
```

Placing a ride adds a row, after the server checks the price, the grid cells and that a path reaches it. Because money comes only from this loop, there is no income remote to exploit.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First income | Within 30 seconds of the first ride |
| Ride cycle | 10 to 20 s |
| Queue limit | 4 cycles of seats |
| Ride payback | 3 to 6 minutes early, 15 to 30 late |
| Guest models drawn | Under 60 per plot |
| Plot size | Room for about 8 early attractions, then expansions |
| Rating stars | A new one every 10 to 20 minutes at first |

## Map and interface

- Paths should snap and draw by dragging.
- Put the gate at the plot edge facing the public street.
- Show problems where they happen: an icon over the full queue or dirty room.
- A green or red preview with a reason before every placement.
- One overview camera for building and the normal camera for visiting.

## Money

Parks here commonly sell bigger plots, faster income, staff who clean or collect, rare animals or themes, and build tools. `references/games.md` lists prices. Never paywall the path tool, undo or delete. Random animals or eggs bought with paid currency follow `roblox-paid-random-items`.

## Common mistakes

- Full pathfinding for hundreds of guests.
- Income that ignores layout, so building is decoration only.
- No refund when the player removes something.
- Saves that store parts instead of a list of item ids and cells.
- A happiness number with no explanation.

## Test before launch

- Place over other items, outside the plot and with spoofed prices.
- Build the largest park allowed and rejoin it on a phone.
- Delete a ride while guests are queued.
- Leave for a day and check offline income against the cap.
- Ask a new player why their guests are unhappy.

## Related skills

`roblox-tycoon`, `roblox-placement-system`, `roblox-player-data`, `roblox-streaming`, `roblox-shop-tycoon`, `roblox-ride-games`, `roblox-pets`

## Official docs

- [Physics constraints](https://create.roblox.com/docs/physics)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
