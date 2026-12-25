# Garden and crop growing: deeper design

## Crop data

```luau
export type CropDef = {
	id: string,
	price: number,
	seconds: number,
	value: number,
	regrows: boolean,
	stockChance: number,
}

local function perMinute(def: CropDef): number
	return (def.value - (if def.regrows then 0 else def.price)) / (def.seconds / 60)
end

return perMinute
```

Short crops should earn most per minute for active players. Long crops should earn most per visit, so someone who checks twice a day still has a reason to plant them.

## Shared restocks

Every server can show the same stock without talking to each other by seeding the random generator with the current time window.

```luau
local WINDOW = 300

local function stockFor(now: number, chances: { [string]: number }): { [string]: number }
	local rng = Random.new(math.floor(now / WINDOW))
	local names: { string } = {}
	for name in chances do
		table.insert(names, name)
	end
	table.sort(names)
	local stock: { [string]: number } = {}
	for _, name in names do
		if rng:NextNumber() < chances[name] then
			stock[name] = rng:NextInteger(1, 5)
		end
	end
	return stock
end

return stockFor
```

Sort before drawing, since table order is not fixed. Track what each player bought in the window, and save it so rejoining does not refill. A determined player could work out future stock from a simple seed, so mix in a secret number kept on the server if that matters.

## Weather and mutations

A weather event every 10 to 20 minutes can add a mutation chance to plants that are growing: rain makes wet crops, a storm charges them. Store the added mutation on the plant when it happens. Keep the list short, and say how mutations multiply, because players will calculate it.

## Water and care

Watering that speeds growth gives active players something to do. Store it as moving `plantedAt` earlier, with a cap per plant. Avoid wilting.

## Animals and machines

Animal farms use the same timestamp: eggs or milk ready since the last collection, capped. Machine farms add driving. Field work should show on the ground as bands of color, and vehicles need care with network ownership (`roblox-vehicles`).

## Pacing the garden

A session has a shape. On arrival there should be a ripe harvest from last time, then a few short crops to manage while active, then a long planting before leaving. Offer all three at every stage of the game, not only at the start. As plots grow, add tools that reduce chores, such as a wider watering can or a basket that gathers a row, because thirty separate prompts stop being fun.

Watch which crops are planted just before players leave and how soon they return. If few return, long crops may be too weak or too long. Optional notifications about a ripe harvest must be something the player agreed to, so read `roblox-notifications` before adding them.

## The look of growth

Every crop needs a readable sprout, a middle stage and a ripe form that can be told apart from across the plot. Let size vary a little from plant to plant so a bed does not look stamped. Mutations should change shape or add an effect as well as color, and the biggest specimens should be visible to neighbors. A harvest deserves a pop, a sound and the value rising from the patch. A basket or barn that visibly fills gives a sense of a season's work, and it is a natural place to stand and compare with visitors.

## Content plan

- Launch: ten crops, two mutations, one weather, plot upgrades, a crop index.
- Weekly: two crops and a short weather event.
- Decoration gives long term goals once the plot earns enough.

## Server size and social play

Plot games often use four to eight, so gardens are large and neighbors known. Let visitors water a friend's plant for a small bonus to both. Gifting and trading need limits and logs.

## Performance

- Draw plants on the client in three or four stages, not smooth scaling of hundreds of parts.
- Do not collide or cast shadows with leaves.
- Stream or hide far plots.
- Update countdown labels once a second and only when near.

## Controls

One prompt per patch with the action chosen by state: plant, water or harvest. Add harvest by walking through ripe plants for touch users. On gamepad, a button cycles the held seed.

## Accessibility

Ripeness needs shape and motion as well as color. Show times in words and numbers.

## First three updates

1. Week 1: tune prices from which seeds go unbought.
2. Week 3: new weather and crops.
3. Week 6: visiting rewards and a seasonal garden theme.

## Checklist

- [ ] Growth survives rejoin.
- [ ] First harvest inside a minute.
- [ ] Harvest cannot pay twice.
- [ ] Stock purchases are limited per window.
