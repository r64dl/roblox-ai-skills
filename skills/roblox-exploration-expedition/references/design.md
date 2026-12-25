# Exploration and expeditions: deeper design

## Route as data

```luau
export type Leg = {
	from: number,
	to: number,
	name: string,
	minutes: number,
	hazard: "none" | "wind" | "ice" | "dark" | "water",
	needs: string?,
}

local function canStart(leg: Leg, camp: number, pack: { [string]: number }): boolean
	if camp ~= leg.from then
		return false
	end
	return leg.needs == nil or (pack[leg.needs] or 0) > 0
end

return { canStart = canStart }
```

## Supplies and pack space

The second mechanic is choosing what to carry.

```luau
type Item = { slots: number }
local ITEMS: { [string]: Item } = {
	rope = { slots = 2 },
	lantern = { slots = 1 },
	soup = { slots = 1 },
	tent = { slots = 3 },
}
local CAPACITY = 6

local function add(pack: { [string]: number }, id: string): boolean
	local item = ITEMS[id]
	if not item then
		return false
	end
	local used = 0
	for name, count in pack do
		used += ITEMS[name].slots * count
	end
	if used + item.slots > CAPACITY then
		return false
	end
	pack[id] = (pack[id] or 0) + 1
	return true
end

return { add = add }
```

Run this on the server when a player is at a supply table. Six slots force a real choice. In a party, different packs make each player useful: one carries the rope, another the tent.

## Climbing and movement

Start with ladders, ledges and jumps. A custom climbing system, with grips and stamina, is a large task with its own physics and network ownership questions (`roblox-movement-abilities`, `roblox-network-ownership`). Build it only if climbing is the whole game, and give it a long test period with laggy players.

## Level design

- Plant three scales of landmark: the goal, the next camp and the next turn.
- Alternate narrow and wide spaces so views open suddenly.
- Reward side paths with a view, a note or a cosmetic.
- Make safe ground and dangerous ground look different before anyone steps on it.
- Test the route with no interface to see whether the land leads.

## Weather and events

Change weather by server timer with a warning 30 seconds ahead. A storm can double drain, lower view distance and make camps matter. Small events give the walk a story: a lost glove, a friendly animal, a rockfall that opens a new path. Trigger them on the server when the first member of a party reaches a box.

## Content plan

Launch with one mountain or region: five camps, two routes on the hardest leg, ten secrets. Later regions change a rule: thin air, darkness, currents. A photo point at each summit gives players something to share.

## Progression

- Gear: coat, boots, lantern, tent looks.
- A journal of places, wildlife and notes found.
- Badges for each summit and for finishing with no returns to camp.
- A daily or weekly condition, such as night ascent.

Save the highest camp, gear and journal. Let players start from any camp they have reached.

## Social play and server size

Servers of 20 to 40 make busy camps where strangers team up. Parties of 2 to 4 travel together. Offer pings, a map marker and a way to share soup. Keep players from pushing each other off ledges with a collision group for characters.

## Performance

- Large landscapes need streaming. Keep goal silhouettes visible with simple distant models.
- Snow and wind are client effects around the camera only.
- Check the server loop with a full server; test cold zones by leg if there are many.
- Limit real lights in caves.

## Controls and accessibility

- Jump, interact, ping and pack on large buttons and gamepad face buttons.
- Automatic ledge grab as an assist option.
- Warnings through sound, icon and screen edge, not blue tint alone.
- Camera bob and frost overlays can be turned down.
- A relaxed mode with no drain and no summit board.

## First three updates

1. Week 1: the leg where most turn back, and camp placement.
2. Week 3: journal, secrets and a weather event.
3. Week 6: a new region with one new rule.

## Checklist

- [ ] The goal is visible from the start.
- [ ] No fall costs more than one leg.
- [ ] Every meter warns before it matters.
- [ ] A solo player can finish.
- [ ] The summit feels like a moment.
