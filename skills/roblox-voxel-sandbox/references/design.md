# Block sandboxes: deeper design

## Data model

Save ids, not parts. Ids are permanent: retire a block by hiding it, never by reusing its number.

```luau
export type BlockDef = { id: number, name: string, solid: boolean, unlock: string? }
export type Chunk = { [number]: number } -- packed cell index to block id

export type WorldMeta = {
	version: number,
	owner: number,
	editors: { [string]: boolean },
	chunks: { string },
}

local CHUNK, HEIGHT = 16, 64

local function packCell(x: number, y: number, z: number): number
	return x + z * CHUNK + y * CHUNK * CHUNK
end

local function encode(chunk: Chunk): string
	local out: { string } = {}
	for y = 0, HEIGHT - 1 do
		for z = 0, CHUNK - 1 do
			for x = 0, CHUNK - 1 do
				table.insert(out, string.char(chunk[packCell(x, y, z)] or 0))
			end
		end
	end
	return table.concat(out)
end

return { encode = encode, packCell = packCell }
```

Before saving, compress runs of the same byte, since most cells are air. Data stores expect valid UTF-8 strings, so encode bytes into a text-safe form first, and check the current size and request limits in the [data store docs](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits). One byte allows 255 block types.

## Drawing many blocks

| Technique | Saves | Cost |
| --- | --- | --- |
| Skip fully hidden blocks | Most of underground terrain | Update neighbors on break |
| Merge same blocks into longer parts | Flat floors and walls | Splitting on edit |
| Turn off `CastShadow` for inner blocks | Shadow work | Slight look change |
| Streaming | Far plots | Client code must wait for parts |

Start with the first one:

```luau
local function isHidden(blocks: { [string]: number }, cell: Vector3): boolean
	for _, normal in Enum.NormalId:GetEnumItems() do
		local side = cell + Vector3.FromNormalId(normal)
		if not blocks[`{side.X},{side.Y},{side.Z}`] then
			return false
		end
	end
	return true
end

return isHidden
```

## Undo

Keep the last 50 edits per player as (cell, old id, new id). Undo applies the old id through the same checks as a normal edit, and only on plots the player can still edit.

## World and content

A flat plot needs nothing more. A survival world needs height from `math.noise` with a saved seed, so only changed cells are stored. Give the palette families (wood, stone, glass, light, fabric) with a few shapes each. Stairs, slabs and doors add more to building than twenty more colors.

## Progression

In creative modes, unlock decorative sets through play time, daily goals and contests. In survival, tool tiers gate materials. Keep every player able to build something they are proud of on day one.

## Social play and safety

- Roles: visitor, builder, manager. New guests are visitors.
- The owner can kick and roll back a guest's edits.
- Players can draw shapes and letters with blocks, so add a report button on every plot and a way for moderators to clear it.
- Any typed sign goes through `TextService` filtering (`roblox-text-filtering`).
- Build battles need hidden names during voting and one vote per entry.

## Performance

- Spread loading over frames with a fixed budget of blocks per step.
- Server size of 8 to 12 for plots, smaller for dense worlds.
- Measure memory on a low phone at the block limit before raising it.

## Controls and accessibility

- Touch: tap to place, hold to break, with a mode toggle for those who prefer it.
- Gamepad: center crosshair, triggers to place and break, bumpers to change block.
- Block names in the picker so color is not the only difference.
- A flying mode that needs no precise jumps.

## First three updates

1. Week 1: undo problems, load speed and ten requested blocks.
2. Week 3: stairs, slabs and doors.
3. Week 6: build contests or a second world type.

## Checklist

- [ ] Only allowed players can edit.
- [ ] A rejoin restores every block.
- [ ] Block ids never change meaning.
- [ ] Limits are visible before they are hit.
- [ ] Reports reach a person who can act.
