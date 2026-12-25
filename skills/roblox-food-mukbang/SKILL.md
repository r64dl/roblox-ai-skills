---
name: roblox-food-mukbang
description: Build cooking, bakery, restaurant roleplay or eating show games with server-run stations, recipe steps, cook and burn timers, orders, shared kitchens and eating emotes. Use for food and mukbang games.
license: MIT
metadata:
  category: games-roleplay
---

# Food, eating and cooking

Food is easy to understand at any age. A player sees dough, knows it wants an oven and feels proud when it comes out golden. The social half is the table: showing what you made and eating it together.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Recipes, orders and eating shows are in `references/design.md`. For owning a business that runs itself, read `roblox-shop-tycoon`.

## Core loop

1. Take an order or choose a recipe.
2. Gather ingredients.
3. Work the stations in order.
4. Watch the cook timer and pull the food in time.
5. Serve, eat or show it.
6. Unlock recipes, tools and decor.

The first dish should be done within 90 seconds.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Co-op kitchen rush | Shouting and teamwork | Station flow, order rail |
| Cozy bakery | Making and decorating | Smooth steps, lovely results |
| Restaurant roleplay | Being staff or guest | Seats, menus, roles |
| Eating show | Posing with a feast | Food looks, sounds, camera |
| Recipe discovery | Combining things | A big, hinted recipe book |

## Build order

1. One ingredient, one oven, one plate. Does pulling it out at the right moment feel good?
2. Three recipes with different step orders.
3. Orders and customers.
4. A second player's station that helps.
5. Recipe book and saves (`roblox-player-data`).
6. Decor and eating emotes.

## The key system

An oven holds one dish. The server records when it went in and judges the result from elapsed time, so clients only draw the progress bar. A player carries at most one item, stored as server attributes.

```luau
-- ServerScriptService/Ovens.server.luau
local Players = game:GetService("Players")

type Recipe = { result: string, cook: number, window: number, price: number }
type Batch = { recipe: Recipe, startedAt: number, owner: Player }

local RECIPES: { [string]: Recipe } = {
	Dough = { result = "Bread", cook = 8, window = 5, price = 12 },
	Batter = { result = "Cupcake", cook = 6, window = 4, price = 10 },
	RawPie = { result = "Pie", cook = 14, window = 7, price = 30 },
}
local STEAL_AFTER = 10 -- seconds burnt before anyone may clear it

local loaded: { [ProximityPrompt]: Batch } = {}

local function quality(batch: Batch): (string, number)
	local elapsed = os.clock() - batch.startedAt
	if elapsed < batch.recipe.cook then
		return "Raw", 0
	elseif elapsed <= batch.recipe.cook + batch.recipe.window then
		return "Perfect", batch.recipe.price
	elseif elapsed <= batch.recipe.cook + batch.recipe.window * 2 then
		return "Crispy", math.floor(batch.recipe.price / 2)
	end
	return "Burnt", 0
end

local function use(oven: BasePart, prompt: ProximityPrompt, player: Player)
	local held = player:GetAttribute("Holding")
	local batch = loaded[prompt]
	if not batch then
		if typeof(held) ~= "string" or not RECIPES[held] then
			return
		end
		local recipe = RECIPES[held]
		loaded[prompt] = { recipe = recipe, startedAt = os.clock(), owner = player }
		player:SetAttribute("Holding", nil)
		oven:SetAttribute("Cooking", recipe.result)
		oven:SetAttribute("ReadyAt", workspace:GetServerTimeNow() + recipe.cook)
		return
	end
	local grade, value = quality(batch)
	local late = os.clock() - batch.startedAt - batch.recipe.cook - batch.recipe.window * 2
	local ownerGone = batch.owner.Parent ~= Players
	if batch.owner ~= player and not ownerGone and late < STEAL_AFTER then
		return
	end
	if held ~= nil or grade == "Raw" then
		return
	end
	loaded[prompt] = nil
	oven:SetAttribute("Cooking", nil)
	oven:SetAttribute("ReadyAt", nil)
	if grade ~= "Burnt" then
		player:SetAttribute("Holding", batch.recipe.result)
		player:SetAttribute("HoldingValue", value)
	end
end

local function register(oven: Instance)
	if not oven:IsA("BasePart") then
		return
	end
	local prompt = oven:FindFirstChildWhichIsA("ProximityPrompt")
	if prompt then
		prompt.Triggered:Connect(function(player)
			use(oven, prompt, player)
		end)
	end
end

local ovens = workspace:WaitForChild("Ovens")
for _, oven in ovens:GetChildren() do
	register(oven)
end
ovens.ChildAdded:Connect(register)
```

A counter script takes `Holding`, matches it to an order and pays `HoldingValue`. Share the same attribute rules across mixers and choppers so one item cannot exist twice. Clear `Holding` when a character dies.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Cook time | 6 to 15 seconds |
| Perfect window | 4 to 7 seconds |
| Steps per early recipe | 2 to 3 |
| Order patience | 60 seconds, no penalty for new players |
| Ovens | 1 per 2 cooks |

## Map and interface

- Lay stations out in the order of the work, in a loop.
- Show each oven's timer above it with a shape change for ready and overdone.
- Pin orders as pictures, not paragraphs.
- Make serving visible to the dining room.

## Money

Listed games sell premium dishes, private rooms, cameras and studio spaces, music, extra layouts, colors and double income. Cooking games should sell speed and decor gently. Keep every recipe needed for progress free, and do not sell a way to ruin another player's food.

## Common mistakes

- Waiting at a timer with nothing else to do.
- Recipes that differ only by name.
- Food that looks dull. Color and steam matter.
- Eating challenges built on eating until ill, or jokes about body size.
- Real brands on packaging.

## Test before launch

- Put in and take out with two players on the same frame.
- Leave with food in an oven and while holding a dish.
- Die while holding.
- Run a full rush on a phone.

## Related skills

`roblox-shop-tycoon`, `roblox-crafting`, `roblox-round-system`, `roblox-player-data`, `roblox-audio`, `roblox-content-policy`

## Official docs

- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
- [Sound](https://create.roblox.com/docs/sound)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
