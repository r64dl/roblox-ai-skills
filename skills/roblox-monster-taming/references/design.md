# Monster catching and taming: deeper design

## Data model

```luau
export type Element = "Leaf" | "Ember" | "Tide" | "Stone" | "Gale"

export type SpeciesDef = {
	id: string,
	element: Element,
	habitat: string,
	active: "Day" | "Night" | "Any",
	stats: { health: number, attack: number, speed: number },
	moves: { { level: number, move: string } },
	evolvesTo: string?,
	evolveLevel: number?,
}

export type Creature = {
	id: string,
	species: string,
	nickname: string?,
	level: number,
	xp: number,
	potential: { health: number, attack: number, speed: number },
	variant: string?,
	originalOwner: number,
}

local function stat(base: number, potential: number, level: number): number
	return math.floor(base * (1 + level * 0.06) * (0.9 + potential / 500))
end

return { stat = stat }
```

A range of about 20% between the worst and best potential gives collectors a hunt without making an average catch useless. A nickname is player text, so filter it before anyone else sees it (`roblox-text-filtering`).

## Designing a family of creatures

Give every species one shape you can read in black silhouette, one habitat, one behavior and one move that is its own. An evolution keeps a feature from the young form, a horn or a tail pattern, so players recognize their old friend. Cute starters, strange mid-game finds and a few huge ones cover different tastes. Draw from nature and your own myths.

## Behaviors that change the catch

| Behavior | Player answer |
| --- | --- |
| Skittish | Approach crouched or from behind |
| Territorial | Battle first |
| Greedy | Place its favorite food |
| Night flyer | Return after dark with a light |
| Burrower | Wait at the hole |

This is where the type beats a loot table: the player learns the animal.

## A lasso or struggle variant

For a physical catch, replace the roll with a short contest: the creature pulls in bursts, the player holds during calm and releases during bursts. The server sets the burst timing and judges the total time, as in a fishing fight (`roblox-fishing`).

## Habitats and spawning

Keep a spawn budget per area and refill slowly. Weight rare spawns by time and weather, so there is a reason to come back. Animate creatures on the client and keep the server to position and state. Destroy those with no player nearby.

## Uses for the team

A collection needs a job. Battles suit story games. Ranch work (mining, watering, guarding) suits idle play. Riding and field skills (cut a vine, light a cave) make the world open up with each catch, and are the strongest reason to want a specific species.

## Trading

Trade only after catches are saved reliably. Show full stats to both sides, require two confirms with a short delay, lock the offer on change and record the original owner. Disclose if a creature came from a paid source.

## Social play and server size

10 to 20 players share habitats well. Ranch games with personal pens run better at 5 to 8. Add a meadow where followers walk and can be admired, and a shared rare sighting a few times an hour.

## Performance

Followers are the trap: six per player at twenty players is 120 models. Show one follower, render others on the client, turn off their collisions and simplify far ones.

## Controls and accessibility

A single big throw button that auto-targets the creature in view works on touch and gamepad. Do not require precise aiming. Mark elements and variants with icons and words as well as color.

## First three updates

1. Balance catch rates from real attempts, and fix stuck creatures.
2. A new habitat with six species and one field skill.
3. Trading or friendly duels.

## Checklist

- [ ] Every species is original and readable at a distance.
- [ ] A duplicate is still worth something.
- [ ] Catch chance shown equals catch chance used.
- [ ] No creature is obtainable only with money.
- [ ] Storage is saved before a creature is removed from the world.

## Saving without losing creatures

A lost creature hurts more than lost coins. Keep one list per player, give each entry its permanent id at the moment of the catch, and write the profile soon after a rare one. Release and fuse should ask for confirmation and offer a lock toggle for favorites. When you rename or remove a species in an update, keep a table that maps old ids to new ones so no save breaks.

## The first ten minutes

Offer a choice of three starters that move and sound different, then walk the player past one creature that is easy to catch and one that clearly is not yet. The second is the reason to return. Show the index fill from zero to two, name the next habitat and let the starter follow at the player's side the whole way, so the bond begins before any menu is opened.

## Keeping old creatures relevant

New species should add new jobs or matchups rather than bigger numbers. Weekly requests from a ranger, such as a calm night flyer or a very small stone creature, send players back into earlier habitats and give common catches a second life.
