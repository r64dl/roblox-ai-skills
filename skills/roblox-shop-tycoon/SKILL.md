---
name: roblox-shop-tycoon
description: Build a restaurant, bakery, cafe, salon or store tycoon with customers, orders, hands-on service, staff and decoration. Use when players run a business by serving visitors and expanding it.
license: MIT
metadata:
  category: games-building-vehicles
---

# Shop, restaurant and store tycoons

A shop game is a chain of small jobs with a person waiting at the end. The player should always have something in their hands, then slowly hire others to do it while they design the place.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. A customer arrives and asks for something.
2. Prepare it: gather, cook, cut, pack or style.
3. Hand it over and get paid, with a tip for speed and accuracy.
4. Restock ingredients or goods.
5. Spend on recipes, equipment, seats, decor and staff.
6. A better shop draws customers who order harder, richer things.

The first sale should happen within 45 seconds of joining.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Restaurant builder | Designing a dining room | Placement tools and seating |
| Craft service | Doing the job well by hand | The minigame and its judging |
| Retail store | Shelves, prices and growth | Stocking feel and price feedback |
| Mall or chain | Many shops at once | Switching jobs and managers |
| Cozy cafe | Recipes and friends | Mood, pace, customization |

## Build order

1. One counter, one product, a queue of gray customers.
2. A two or three step recipe with visible results.
3. Payment, patience and a second product.
4. A plot that saves what was bought and placed (`roblox-tycoon`, `roblox-placement-system`).
5. One hired helper who is slower than a good player.
6. Ratings, decor effects, visitors and events.

## The key system

The server creates each order and remembers which steps are done. The client asks to work at a station; the server checks the station is in the player's own shop, the player is beside it and enough time has passed for the step before.

```luau
-- ServerScriptService/Orders.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Recipe = { steps: { string }, price: number }
type Order = { recipe: string, step: number, madeAt: number, expires: number }

local RECIPES: { [string]: Recipe } = {
	Toast = { steps = { "Bread", "Toaster" }, price = 8 },
	Soup = { steps = { "Vegetables", "Pot", "Bowl" }, price = 18 },
}
local STEP_TIME: { [string]: number } = { Bread = 0.3, Toaster = 3, Vegetables = 0.3, Pot = 5, Bowl = 0.5 }
local PATIENCE, REACH = 45, 9

local remote = Instance.new("RemoteEvent")
remote.Name = "Shop"
remote.Parent = ReplicatedStorage

local orders: { [Player]: Order } = {}
local rng = Random.new()

local function nearStation(player: Player, station: Instance): boolean
	local plot = workspace:FindFirstChild("Plot_" .. player.UserId)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not plot or not station:IsDescendantOf(plot) or not station:IsA("BasePart") then
		return false
	end
	return root ~= nil and root:IsA("BasePart") and (root.Position - station.Position).Magnitude <= REACH
end

local function newOrder(player: Player)
	local names = { "Toast", "Soup" }
	local name = names[rng:NextInteger(1, #names)]
	local now = os.clock()
	local order: Order = { recipe = name, step = 1, madeAt = now, expires = now + PATIENCE }
	orders[player] = order
	remote:FireClient(player, "Order", name, RECIPES[name].steps, PATIENCE)
	task.delay(PATIENCE, function()
		if orders[player] == order then
			orders[player] = nil
			remote:FireClient(player, "Left")
		end
	end)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, station: unknown)
	local order = orders[player]
	if action == "Next" and not order then
		newOrder(player)
		return
	end
	if action ~= "Work" or not order or typeof(station) ~= "Instance" then
		return
	end
	if not nearStation(player, station) then
		return
	end
	local recipe = RECIPES[order.recipe]
	local kind = station:GetAttribute("Kind")
	if typeof(kind) ~= "string" or kind ~= recipe.steps[order.step] then
		remote:FireClient(player, "Wrong")
		return
	end
	local now = os.clock()
	if now - order.madeAt < (STEP_TIME[kind] or 0.3) then
		return
	end
	order.madeAt = now
	order.step += 1
	if order.step <= #recipe.steps then
		remote:FireClient(player, "Step", order.step)
		return
	end
	orders[player] = nil
	local tip = math.floor(recipe.price * 0.5 * math.clamp((order.expires - now) / PATIENCE, 0, 1))
	local cash = tonumber(player:GetAttribute("Cash")) or 0
	player:SetAttribute("Cash", cash + recipe.price + tip)
	remote:FireClient(player, "Paid", recipe.price, tip)
end)

Players.PlayerRemoving:Connect(function(player)
	orders[player] = nil
end)
```

Long steps like baking should become a timer on the station, so the player can do something else while it runs. The time gate above is the floor a cheater cannot go under.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First recipe | 2 steps, under 10 seconds |
| Patience | 3 to 4 times the time a new player needs |
| Tip | Up to 50% of the price |
| Upgrade spacing | Every 2 to 4 minutes early |
| First staff member | After 15 to 25 minutes |
| Staff speed | 50% to 70% of an active player |
| Recipes at launch | 8 to 12 |

## Map and interface

- Lay stations in the order of the recipe so feet teach the steps.
- Show the order as pictures above the customer.
- A failed order costs a tip and a little rating, never saved money.
- Keep the street alive: visitors should see each other's shops.
- Show income per minute only once the shop has staff.

## Money

Common passes in these games include double cash, extra staff, auto restock or auto cooking, faster walking, more floors or space, VIP decor and music. `references/games.md` shows prices. Sell space and style generously, automation carefully. Card packs and mystery crates are random items: read `roblox-paid-random-items`. Never put a real brand, band or product on your shelves.

## Common mistakes

- Menus instead of walking and doing.
- Staff so good that the player only watches.
- Customers blocked by furniture the player placed.
- Saving whole parts instead of item ids and positions.
- Decor that does nothing and is hidden behind a paywall.

## Test before launch

- Work at another player's station, from the doorway and out of order.
- Leave during an order and during a purchase, then rejoin.
- Box in the counter with furniture and see that customers still cope.
- Play on a small phone: can stations be tapped without hitting neighbors?
- Time the first three upgrades with a new player.

## Related skills

`roblox-tycoon`, `roblox-placement-system`, `roblox-npc-pathfinding`, `roblox-player-data`, `roblox-economy-balance`, `roblox-text-filtering`, `roblox-factory-automation`

## Official docs

- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
- [Character pathfinding](https://create.roblox.com/docs/characters/pathfinding)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
