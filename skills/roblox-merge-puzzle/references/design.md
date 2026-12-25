# Merge and combine puzzles: deeper design

## Items as data

```luau
export type ItemDef = { chain: string, tier: number, name: string, value: number }
export type Order = { chain: string, tier: number, count: number, reward: number }

local function itemsNeeded(tier: number): number
	return 2 ^ (tier - 1) -- tier 1 items consumed to make one of this tier
end

local function reward(order: Order, coinPerBaseItem: number): number
	return math.floor(order.count * itemsNeeded(order.tier) * coinPerBaseItem * (1 + 0.1 * order.tier))
end

return { reward = reward }
```

The doubling matters. A tier 10 item holds 512 base items, so a small change in the top tier is a large change in play time. Price rewards from base items used, then add a modest bonus for higher tiers.

## Recipe discovery

The second variant replaces tiers with pairs. Sort the two ids so order does not matter.

```luau
local recipes: { [string]: string } = {
	["fire+water"] = "steam",
	["earth+water"] = "mud",
	["fire+mud"] = "brick",
}

local function combine(known: { [string]: boolean }, a: string, b: string): (string?, boolean)
	if not known[a] or not known[b] then
		return nil, false
	end
	local key = if a < b then `{a}+{b}` else `{b}+{a}`
	local made = recipes[key]
	if not made then
		return nil, false
	end
	local fresh = not known[made]
	known[made] = true
	return made, fresh
end

return { combine = combine }
```

Keep recipes on the server, so the list cannot be read from the client. Hint by naming one ingredient of something reachable. Reward a first discovery in the whole server with a short, friendly message. Write recipes by hand or check every generated one: odd or unsafe combinations will be screenshotted.

## Drop and merge

For balls or jellies falling into a cup, decide who simulates. A safe approach is to let the server own the parts and set their network owner to the server, so no client can push them. Merge when two of the same tier touch, and mark both as consumed before creating the result, since touch events can fire several times. Cap the number of balls, end the run when the pile crosses a line for two seconds, and test stacks at the largest size.

## Orders and space

Orders give merging a purpose and remove items. Show two or three at once, so one can be saved for while another is filled. Include a sell button for anything, at a poor price. Add storage slots as an early upgrade. Blocked cells that open by merging next to them make a board feel like a map.

## Content plan

Start with three chains of ten tiers, or a recipe set of at least 150 results where most lead somewhere. Draw items from a kit with one outline style and lighting. Add a chain per update. Seasonal chains can have their own small board so they do not clog the main one.

## Progression

- Collection book with gray shapes for undiscovered items.
- Player level from orders, unlocking chains and cells.
- Spawner tiers as the main coin sink.
- A restored place (a shop, a garden) that shows progress to visitors.

## Social play and server size

Merging is quiet, so give reasons to look around: plots that display the best item, a gift of one low tier item between friends with a daily limit, or a shared order board. Servers of 6 to 12 suit plots. A recipe game can run larger, with a ticker of new discoveries. If players can name creations, filter the text (`roblox-text-filtering`).

## Offline rules

Store `lastSeen` with `os.time()` and pay income for at most the capped hours on return. Refill energy from the same stamp. Never trust a time sent by the client.

## Performance

- Draw the grid in the interface, not with parts, unless the 3D pieces are the point.
- Reuse cell frames and only change images.
- Animate on the client. Never tween on the server.
- Save the board on a timer and on leave, not on every move.

## Controls and accessibility

- Support both drag and tap-tap. Tap-tap works better on phones and gamepads.
- Gamepad: move a selection box with the stick, A to pick up and A to place, B to cancel.
- Tiers differ by shape and number, not color alone.
- Offer reduced flashing and separate sliders for effects and music.

## First three updates

1. Week 1: energy and order tuning from real sessions.
2. Week 3: a new chain and the collection rewards.
3. Week 6: a two week event board.

## Checklist

- [ ] First merge within five seconds.
- [ ] No client message can create an item.
- [ ] A full board always has a way out.
- [ ] The board returns exactly after rejoining.
- [ ] The next tier is visible as a goal.
