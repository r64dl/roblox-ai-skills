# Battle royale: deeper design

## Loot spread

Place spawn points by hand, give each a tier and roll on the server at match start.

```luau
export type Drop = { id: string, weight: number }

local TIERS: { [string]: { Drop } } = {
	House = { { id = "Pistol", weight = 50 }, { id = "Bandage", weight = 35 }, { id = "Rifle", weight = 15 } },
	Tower = { { id = "Rifle", weight = 55 }, { id = "Scoped", weight = 25 }, { id = "Medkit", weight = 20 } },
}

local function roll(tier: string, rng: Random): string?
	local list = TIERS[tier]
	if not list then
		return nil
	end
	local total = 0
	for _, drop in list do
		total += drop.weight
	end
	local pick = rng:NextNumber() * total
	for _, drop in list do
		pick -= drop.weight
		if pick <= 0 then
			return drop.id
		end
	end
	return list[#list].id
end

return { roll = roll }
```

Guarantee at least one weapon in each building cluster. Rich places should be exposed or central, so greed has a price. Pickup requests need a distance check, and the server destroys the item before granting it.

## The drop

A moving platform that players jump from spreads them by choice. Glide client side with a speed cap checked by the server. Force anyone still aboard to jump at the end of the path.

## Zone pacing in practice

The circle is the director of the match. Early phases should give time to loot and travel, and late phases should force contact. Watch three numbers from test matches: how long until the first fight, how many players are alive when the second circle closes and how many die to the zone alone. If many die to the zone, lengthen the waits or speed up travel. If the middle is quiet, shrink the first circle. Choose next centers that stay on land by testing the point with a raycast and picking again when it lands in water. In a small map, drop the last phase that closes to nothing only after testing, since it is what guarantees an ending.

## Ending a match

Keep a server set of living participants. Remove on defeat or leaving, and check for one team left after each removal. Handle two falling in the same frame by giving the tie to whoever died last. Then show placements and return everyone.

## Squads

A downed state with a teammate revive makes squads meaningful; see `roblox-tactical-shooter`. Add a ping for places and items with preset words, which works without chat.

## Building variants

Snap pieces to a grid, place them from server checked requests, limit material and pieces per second and remove unsupported ones. Give each piece health. Reset everything between matches, or use a fresh server.

## Spectating and waiting

Let the defeated watch their squad or whoever defeated them, with a queue button always visible. In a single server game, offer a side activity in the lobby.

## Progression

Placements, eliminations and revives give experience. Season tracks with outfits and gliders give reasons to return (`roblox-battle-pass`). Bots can fill early matches; tell players when they do.

## Server size and performance

Test your target player count on low end phones before promising it. Large maps need streaming, and clients must not assume far parts exist. Weld nothing you can anchor, pool effects, and clear dropped items and structures at match end.

## Devices and accessibility

Auto pickup for ammo and healing, a drag to reorder inventory, large fire and jump buttons. Gamepad swaps weapons on bumpers. Show the zone with a pattern as well as color, and give footsteps a visual ring.

## Healing and inventory

Keep the bag small: two weapons, one healing stack and one utility item. Every extra slot adds menu time during a fight. Healing should take a few seconds, show a clear progress ring and stop when the player fires, so using it is a choice. The server owns the counts, checks that the item exists, waits the full duration and only then adds health. Cancel on death, on leaving and when the item is dropped. Show nearby loot by shape and label as well as rarity color.

## First three updates

1. Zone and loot tuning from match logs.
2. One new named area and a vehicle or movement item.
3. A limited mode, such as scoped only.

## Checklist

- [ ] A match ends even if everyone hides.
- [ ] Nobody waits more than a minute to play again.
- [ ] Paid items do not change damage or health.
- [ ] Map, skins and logo are original.

Do not imitate another royale's characters, bus or art. See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).
