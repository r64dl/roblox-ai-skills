# Home building games: deeper design

## Data model

```luau
export type Piece = { k: string, x: number, z: number, f: number, r: number, c: number? }

export type HomeSave = {
	version: number,
	money: number,
	lotSize: number,
	slots: { [string]: { name: string, pieces: { Piece } } },
	current: string,
	owned: { [string]: boolean },
}
```

Short keys keep saves small: kind, cell, floor, rotation, color index. Store a color index from your palette. When an item is retired, keep it loadable.

## Walls

Walls sit on cell edges, not in cells, so doors and rooms behave. Name an edge by its cell and side, and store each edge once.

```luau
local function edgeKey(x: number, z: number, side: number): string
	-- sides: 0 north, 1 east, 2 south, 3 west
	if side == 2 then
		return `{x},{z + 1},0`
	elseif side == 1 then
		return `{x + 1},{z},3`
	end
	return `{x},{z},{side}`
end

return edgeKey
```

A door or window replaces the wall on that edge. Dragging along edges should lay a whole run with one price shown before release.

## Second mechanic: the client brief

A brief is a list of wishes the server can check: at least two seats, one light per 20 cells, mostly warm colors, a bed. Score each wish from 0 to 1 and show which were met. Player voting works for taste, but hide names, give each voter one vote per entry and keep a report button.

## Furniture that does something

Seats, lamps with a switch, a stove that cooks, a bed that skips to morning, a radio with licensed or platform audio only. Each interaction multiplies the value of the catalog. Use `ProximityPrompt` and check distance and permission on the server.

## Content plan

| Group | Launch items | Later |
| --- | --- | --- |
| Structure | Walls, floors, doors, windows, stairs | Roof shapes |
| Living | Sofas, tables, shelves | Themed sets |
| Kitchen and bath | Counters, sink, tub | Working appliances |
| Outdoor | Fence, plants, path | Pools, play items |
| Light and decor | Lamps, rugs, frames | Seasonal |

Invent furniture styles and set names. Do not copy a real furniture brand or another game's catalog.

## Progression

- Money from light jobs or daily visits, never so slow that building stalls.
- Collections unlock as sets, so each unlock enables a whole room.
- Seasonal items return each year.
- Lot expansions and new neighborhoods are long goals.

## Social play and safety

Roles per home: owner, co-builder, guest. The owner can lock the door, kick and ban from their lot. Home roleplay needs moderation: filtered chat through `TextChatService`, no typed signs without filtering, no private closed bedrooms presented as romantic spaces, and report tools that work. Read `roblox-content-policy` before adding pictures or custom images.

## Performance

- Anchor everything and turn off `CanTouch`.
- Share meshes between items.
- Load neighbors' homes with fewer small items.
- Spread loading over frames.
- Streaming for large neighborhoods (`roblox-streaming`).

## Controls and accessibility

- Touch: drag the ghost, then confirm, rotate or cancel with large buttons.
- Gamepad: grid cursor, bumpers to rotate, triggers to change floor.
- Keyboard: R to rotate, Ctrl Z to undo.
- Previews change outline shape as well as color.
- Camera pan and zoom without precision.

## First three updates

1. Week 1: tool fixes and twenty requested items.
2. Week 3: paint and materials set plus friend permissions.
3. Week 6: weekly theme contest.

## Checklist

- [ ] First room in five minutes.
- [ ] Undo and full refund work.
- [ ] A home loads the same on any lot.
- [ ] Guests cannot edit without permission.
- [ ] Contest entries can be reported.

## Onboarding the empty lot

An empty plot frightens many new players. Offer three starter shells (a cabin, a small flat-roofed house, a garden) that are built from ordinary catalog pieces and can be changed or cleared. Give one first task, such as placing a chair by a window, so the player learns ghost, rotate and confirm in a single action. After that, stop instructing and let ideas come from the street.
