# Scavenger hunts: deeper design

## Data

Ids are forever. Change a name or a model freely, never the id.

```luau
export type Collectible = {
	id: string,
	name: string,
	area: string,
	tier: "Easy" | "Medium" | "Hard" | "Secret",
	riddle: string,
}

export type Save = { version: number, found: { [string]: number } } -- id to os.time()

local function areaCount(list: { Collectible }, save: Save, area: string): (number, number)
	local have, total = 0, 0
	for _, item in list do
		if item.area == area then
			total += 1
			if save.found[item.id] then
				have += 1
			end
		end
	end
	return have, total
end

return { areaCount = areaCount }
```

## Ways to hide

| Trick | Example | Teaches |
| --- | --- | --- |
| Behind | Under a bridge | Look around things |
| Camouflage | A stripe matching the wall | Look closely |
| Height | On a chimney | Plan a route |
| Trigger | Ring three bells | Act on the world |
| Riddle | Where the sun is painted | Read the index |
| Timed | Appears at night | Come back |
| Shared | A door needing two plates | Ask others |

Never use the same trick more than three times in a row. Add a small tell for hard spots: a sound, a sparkle seen from one angle, a trail of crumbs.

## A second mechanic: triggered secrets

```luau
local ORDER = { "Sun", "Fish", "Key" }
local progress: { [Player]: number } = {}

local function ring(player: Player, bell: string): boolean
	local step = progress[player] or 0
	if ORDER[step + 1] == bell then
		step += 1
	else
		step = if ORDER[1] == bell then 1 else 0
	end
	if step == #ORDER then
		progress[player] = nil
		return true -- reveal the secret for this player only
	end
	progress[player] = step
	return false
end

return { ring = ring }
```

Call it from a `ProximityPrompt` on the server and clear the entry when the player leaves. Keep the reveal personal, so nobody has the answer spoiled.

## Hidden object scenes

A variant with no walking: a dense diorama, a list of five targets and a tap. The server keeps target ids and checks the tapped part against the list, with a short penalty after three wrong taps so that tapping everything does not work. Camera pan and zoom matter more than anything else here.

## Content plan

Launch with two areas. Each needs a theme, a landmark, about twenty items and one set piece secret. Build items from a shared base shape with different colors and accessories, but give the rare ones their own silhouette. Add ten to thirty items per update, and an area each month or two.

For seasonal hunts, state the end date in game, keep the set small enough to finish in a few sessions, and do not reset permanent progress.

## Progression

- Milestone rewards at 10, 25, 50 and 100 percent: trails, a cap, a title.
- Wear what you found, if items are characters.
- Doors that open at counts, always visible from early on.
- A leaderboard of totals. Skip speed boards, since videos give away spots.

## Social play and server size

Servers of 12 to 30 let players see others heading somewhere and follow. Emotes and pointing help. Shared doors create friends. Avoid tools that push players off ledges during hard climbs, or let players switch them off.

## Performance

- Turn on streaming for large maps, and keep collectibles present by distance design: far items can load late without harm, but the hint and checks use server positions.
- Spin and bob items on the client.
- With hundreds of items, group them by area and only scan the player's area.
- Hide collected ones locally by setting transparency, and do not destroy them on the server.

## Controls and accessibility

- Pick up on touch or approach, so no extra button is needed.
- Make jumps to required items generous.
- Shapes should stand out without color vision.
- Offer a sound ping for items within a short range as an assist.
- Large index cards with gamepad navigation.

## First three updates

1. Week 1: move spots that nobody or everybody finds, using pickup counts.
2. Week 3: a secret chain and new badges.
3. Week 6: a new area with one new hiding trick.

## Checklist

- [ ] Every id is unique and permanent.
- [ ] Every item is reachable without paid tools.
- [ ] Progress survives rejoin and updates.
- [ ] The index shows what is missing and roughly where.
- [ ] The first area can be explored in ten minutes.
