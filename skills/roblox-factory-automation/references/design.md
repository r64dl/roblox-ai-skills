# Factory games: deeper design

## Data model

```luau
export type Recipe = { output: string, inputs: { [string]: number }, seconds: number }
export type MachineDef = { name: string, price: number, recipe: string?, power: number, width: number, depth: number }
export type Built = { kind: string, x: number, z: number, turn: number, level: number }

export type FactoryProfile = {
	version: number,
	cash: number,
	built: { Built },
	stock: { [string]: number },
	research: { [string]: boolean },
	leftAt: number,
}

local function offlinePay(perSecond: number, leftAt: number, now: number): number
	local seconds = math.clamp(now - leftAt, 0, 6 * 3600)
	return math.floor(perSecond * seconds * 0.5)
end

return { offlinePay = offlinePay }
```

Use `os.time()` for `leftAt`, since it survives between servers. Compute the pay on the server when the profile loads.

## Second mechanic: free layout

Let players place belts and machines on a grid. When the layout changes, walk each belt from its source and build an ordered list of steps. Simulate that list exactly like the fixed line above.

```luau
type Cell = { kind: string, dx: number, dz: number }

local function trace(grid: { [string]: Cell }, x: number, z: number): { string }
	local path: { string } = {}
	local seen: { [string]: boolean } = {}
	while true do
		local key = x .. "," .. z
		local cell = grid[key]
		if not cell or seen[key] then
			return path
		end
		seen[key] = true
		table.insert(path, cell.kind)
		x += cell.dx
		z += cell.dz
	end
end

return trace
```

The `seen` table stops a looped belt from hanging the server. Splitters and mergers turn the list into a graph; add them only when players ask for more.

## Drawing the items

Clients spawn small anchored models and slide them along the path at the belt speed, as many as the rate suggests, capped. A backed-up buffer stops the models. This is decoration, so a missed frame costs nothing.

## Content plan

| Tier | Product | New idea |
| --- | --- | --- |
| 1 | One raw item | Source and seller |
| 2 | Processed item | Bottlenecks |
| 3 | Two-part item | Ratios |
| 4 | Ordered contracts | Choosing what to make |
| 5 | Power and space | Trade-offs |

Contracts that ask for a specific product stop one best line from ending the game. Invent your own products and machines, and do not use real brands.

## Progression

- Research opens recipes, cash buys machines.
- Rebirth keeps blueprints and cosmetics and multiplies value.
- Show the next three unlocks as silhouettes.
- Keep late-game choices: speed against power, or volume against quality (`roblox-economy-balance`).

## Server size and social play

Six plots is a good start. Co-op works well: one feeds, one packs, one upgrades. Give permissions per friend. A visitor board showing the busiest factory should use production earned today, not paid multipliers alone.

## Performance

- One loop for all lines, a few ticks per second.
- No touched events for belts and no constraint-driven item piles.
- Merge decorative detail into meshes and limit machines per plot.
- Send state changes, not every item.
- Stream the map so far plots are cheap (`roblox-streaming`).

## Controls and accessibility

- Touch: tap a machine to open its card; large rotate and place buttons.
- Gamepad: grid cursor, bumpers to rotate, a button to open the nearest machine.
- Bottlenecks shown with a shape and a pile, not color alone.
- Let players turn off moving items.
- Short words on buttons with icons.

## First three updates

1. Week 1: smooth the first ten purchases and fix layout bugs.
2. Week 3: a two-input product and contracts.
3. Week 6: co-op permissions and a cosmetic belt set.

## Checklist

- [ ] The player performs a step by hand before automating it.
- [ ] Every upgrade changes the movement on screen.
- [ ] The slow machine is obvious.
- [ ] Offline pay is capped and server-computed.
- [ ] No physics parts hold value.

A layout is ready to ship when a new player can predict what one more machine will do before buying it.
