# Park and hospitality tycoons: deeper design

## Data model

```luau
export type ItemDef = { name: string, price: number, width: number, depth: number, appeal: number, upkeep: number }
export type PlacedItem = { item: string, x: number, z: number, turn: number, level: number }

export type ParkProfile = {
	version: number,
	cash: number,
	stars: number,
	plotSize: number,
	items: { PlacedItem },
	paths: { [string]: boolean }, -- key is "x,z"
}

local function cellKey(x: number, z: number): string
	return x .. "," .. z
end

return { cellKey = cellKey }
```

## Does a path reach it?

A flood fill from the gate over path cells answers this without physics. Run it only when something is placed or removed.

```luau
local function reachable(paths: { [string]: boolean }, startX: number, startZ: number): { [string]: boolean }
	local seen: { [string]: boolean } = {}
	local open = { { startX, startZ } }
	while #open > 0 do
		local cell = table.remove(open) :: { number }
		local key = cell[1] .. "," .. cell[2]
		if paths[key] and not seen[key] then
			seen[key] = true
			table.insert(open, { cell[1] + 1, cell[2] })
			table.insert(open, { cell[1] - 1, cell[2] })
			table.insert(open, { cell[1], cell[2] + 1 })
			table.insert(open, { cell[1], cell[2] - 1 })
		end
	end
	return seen
end

return reachable
```

An attraction counts when one of its entrance cells is in the result.

## Custom coasters and slides

Store a track as a list of piece ids (straight, curve left, climb, loop). Each piece knows the offset it adds, so the whole track is rebuilt from the start. Validate that it does not leave the plot, cross itself or dip below ground. Score excitement from height changes, turns and length, with diminishing returns so a tower of loops is not optimal. Move cars along the pieces with `CFrame` on each client from a shared start time instead of using physics.

## Habitats, rooms and gates

| Theme | The unit | What lowers the rating | A hands-on job |
| --- | --- | --- | --- |
| Zoo | Enclosure | Wrong ground, too small | Feeding and cleaning |
| Hotel | Room | Dirty, no amenity nearby | Making beds |
| Aquarium | Tank | Poor water, clashing fish | Filling and decorating |
| Airport | Gate | Long walks, late baggage | Guiding a plane in |

One hands-on job per theme keeps the early game active. Staff take it over later. Animals should be treated kindly and never die from neglect in an all-ages game.

## Progression

- Stars unlock item tiers. Cash buys them.
- Themes (jungle, space, winter) give set bonuses and reasons to rebuild.
- Land expansions are a strong long sink.
- Weekly contests judged by player votes need a report button and one vote per visitor.
- Offline income uses the last computed rate, halved, for at most 8 hours (`roblox-economy-balance`).

## Server size and social play

Four to eight plots keeps part counts sane. Visiting is the social system: a teleport pad to each park, a ride-together button and an in-game cash ticket the owner sets within limits. Co-owners need explicit permission levels: visit, build, remove.

## Performance

- Set a part budget per plot and count items by their real cost.
- Turn on streaming and load other parks at lower detail.
- Guests are anchored client models moved along path cells.
- Ride animation runs on clients, near the camera only.
- Build saved layouts in batches over several frames.

## Controls and accessibility

- Touch: drag to move the ghost, buttons to rotate, confirm and cancel.
- Gamepad: a grid cursor on the stick, bumpers to rotate, one button to place.
- Always offer undo.
- A first-person ride view needs a comfortable third-person option.
- Rating problems shown with icons and words.

## First three updates

1. Week 1: better build controls from player feedback and two cheap items.
2. Week 3: a new theme set and a staff role.
3. Week 6: visiting rewards and a custom track piece pack.

## Checklist

- [ ] Guests are visible within a minute.
- [ ] Every complaint names a fix.
- [ ] Layout changes income.
- [ ] Delete and undo are free.
- [ ] A rejoined park matches the saved one.
- [ ] The owner can ride what they built.
