# Mining and digging: deeper design

## Layers

```luau
export type Ore = { id: string, weight: number, health: number, value: number }

export type Layer = {
	name: string,
	from: number,
	filler: Ore,
	ores: { Ore },
	oreChance: number,
	hazard: string?,
}

local function layerAt(layers: { Layer }, depth: number): Layer
	local current = layers[1]
	for _, layer in layers do
		if depth >= layer.from then
			current = layer
		end
	end
	return current
end

return layerAt
```

List layers from shallow to deep. Each needs a new color, a new sound when hit, one new ore and ideally one new rule: loose sand that falls, water, darkness, heat.

## Tools

| Tool | Changes | Feeling |
| --- | --- | --- |
| Shovel | Power only | Honest start |
| Pickaxe | Power and reach | Precision |
| Drill | Hold to dig, needs fuel or cooling | Momentum |
| Explosives | Many cells at once | Release |
| Detector | Points at rare finds | A hunt |

A blast must use the same function as a single hit, block by block, so bag limits and rewards stay correct.

```luau
local function cellsWithin(center: Vector3, radius: number): { Vector3 }
	local list: { Vector3 } = {}
	for x = -radius, radius do
		for y = -radius, radius do
			for z = -radius, radius do
				local offset = Vector3.new(x, y, z)
				if offset.Magnitude <= radius then
					table.insert(list, center + offset)
				end
			end
		end
	end
	return list
end

return cellsWithin
```

Unexposed cells can be marked as used without ever creating a part, which keeps large blasts cheap.

## Terrain or parts

Parts give exact cells, easy ore looks and simple checks. Terrain gives smooth holes and a natural feel, but ores must be separate objects and you have to decide yourself what each dig removed. Choose parts for a grid game, terrain for freeform digging.

## Getting back up

The climb out should be quick. Offer ladders bought per metre, a rope, a lift at checkpoints or a free return button with a short wait. Charging real money to escape a pit feels like a trap.

## Surprise and discovery

Ore alone becomes routine. Hide things that break the pattern: a sealed room, an old minecart, a fossil that fills a museum shelf, a cave that opens into a large space after one swing. Place them when the mine is created, from a list of cells the server keeps to itself, so clients cannot scan for them. A sound that grows louder near a find rewards attention. Give one or two secrets per layer and add new ones with updates, so veterans keep looking at the walls.

## The first five minutes

Start the player beside the mine with a tool in hand. Put copper in the top rows where it cannot be missed, let the bag fill quickly, and light the way to the seller. The first upgrade should halve the hits needed for dirt, which is felt at once. Then show the next layer as a colored band in the wall, so there is a reason to go on.

## Economy

Value per minute should roughly double with each layer. Tool price grows with it, so each upgrade takes a few trips. Keep a sink for veterans: supports, fuel, decorations or a rebirth that trades tools for a multiplier.

## Saving

Do not save every block. Save money, tools, depth record and finds, and give a fresh mine each session. If players own a claim they shape, store dug cells compactly per column and set a size limit.

## Server size and social play

Small groups of five to eight keep ore from being stripped, or give each player a claim. Cooperative drills suit four. Shared big veins that pay everyone who hits them bring people together. Turn off player collisions in narrow shafts.

## Performance

- Parts created only when exposed, anchored, and without shadows underground.
- Reset the mine before the part count grows too large, and measure on a phone.
- Play break particles on clients from a small pool.
- Keep light sources few, and use a helmet light on the client.

## Controls

Hold to keep swinging on every device, aiming at the center of the screen or the tapped block. Show a highlight on the target cell. On gamepad, right trigger digs and a face button returns to the surface.

## Accessibility

Ores get patterns and names on hover, not only color. Offer a brightness setting for deep layers and reduced shake.

## First three updates

1. Week 1: smooth the slowest upgrade and fix stuck spots.
2. Week 3: a new layer with one new rule.
3. Week 6: a museum or index for finds and a limited event vein.

## Checklist

- [ ] No cell can be mined twice.
- [ ] The server checks reach, swing time and bag space.
- [ ] A way out always exists.
- [ ] Part count stays stable across resets.
