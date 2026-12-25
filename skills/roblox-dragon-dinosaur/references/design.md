# Dragons and dinosaurs: deeper design

## Data model

```luau
export type Diet = "Plants" | "Meat" | "Both"

export type Species = {
	id: string,
	diet: Diet,
	group: number,
	moves: "Walk" | "Swim" | "Fly",
	health: number,
	bite: number,
	speed: number,
	calls: { string },
}

export type Slot = {
	species: string,
	growth: number,
	colors: { Color3 },
	pattern: string,
	parents: { string }?,
}

export type Profile = { version: number, currency: number, owned: { [string]: boolean }, slots: { Slot } }

local function canEat(diet: Diet, food: "Plant" | "Meat"): boolean
	return diet == "Both" or (diet == "Plants") == (food == "Plant")
end

return { canEat = canEat }
```

Color values need converting before saving to a data store, for example to hex strings.

## Species that differ

| Kind | Strength | Weakness |
| --- | --- | --- |
| Small runner | Speed, hides well | Fragile |
| Armored grazer | Survives bites | Slow to turn |
| Pack hunter | Strong in threes | Weak alone |
| Apex | Huge bite | Always hungry, easy to spot |
| Flyer | Scouting and escape | Tires, light health |

Every apex needs a cost. Without one, everyone picks it and the food chain disappears.

## Flight

Let the client own its flight motion for smoothness, using a `LinearVelocity` and `AlignOrientation`, with stamina spent on flapping and regained while gliding or perched. The server samples positions, enforces a top speed per species, drains stamina and refuses flight when empty. Give a one-button takeoff and forgiving landings. For riding, seat the rider on the creature and keep collision groups so the two never push each other.

## Combat and protection

Use bite hitboxes in front of the head, judged on the server, with damage scaled by stage. Add bleeding sparingly. Protect young players with safe nesting grounds and a rule that a large adult gains nothing from attacking a hatchling. Keep the look clean and free of gore so the game stays broadly suitable (`roblox-content-policy`).

## Breeding

Two adults at a nest produce an egg that takes colors and pattern from the parents with a small mutation chance. Require both players to confirm, limit how often an adult can breed and show the possible results. Call it nesting and hatching; it needs no romance.

## Park builder and egg heist variants

A park needs habitats, fences, paths and visitor routes, with income from how well each creature's needs are met. A heist needs a sleeping guardian with a readable wake meter and a route home; give the thief cover and the guardian a clear top speed.

## Content plan

Launch with 6 species, 3 biomes, 2 water types of risk (river and lake), weather and one rare world event. Add species monthly only if each has its own silhouette, call and behavior.

## Server size, progression and social play

20 to 60 players for survival, so packs can form and meet. Use simple invite and accept for packs, with a shared marker. Long-term goals are new species, patterns, elder marks and a family album.

## Performance

Large rigged creatures are costly. Keep mesh and bone counts modest, use one collision box per creature, stop animation on far ones and turn on instance streaming. Test 40 adults together.

## Controls and accessibility

On touch use a move stick, one attack, one special, a call wheel and a context button to eat or drink. Offer camera distance settings that fit large bodies, subtitles or icons for calls, and reduced shake from heavy footsteps.

## First three updates

1. Animation and stuck-spot fixes.
2. A swimming species and a wetland.
3. Nesting with inherited colors.

## Checklist

- [ ] A hatchling survives its first five minutes often.
- [ ] Each species is recognizable far away.
- [ ] Growth is saved and cannot be duplicated.
- [ ] Flight speed is checked by the server.
- [ ] No design copies a film or toy creature.

## Making growth feel big

Change more than scale at each stage. Give the juvenile a new call and a sprint, the adult its signature attack and longer horns or wings, the elder markings earned by the life it led. Deepen footstep sounds, pull the camera back and let small plants bend aside. Freeze the player for no more than two seconds during the change, somewhere safe, and announce it to the pack. Scale attack range and hitboxes with the body so that what looks like a hit is one, and check that doors, bridges and caves intended for adults are wide enough at elder size.

## Scent as a guide

Let a player hold a button to sniff. Nearby food, water and recent tracks glow for a few seconds, limited by distance so the map still needs exploring. It replaces a minimap with something that feels like the animal, and gives hatchlings a way to find water without reading anything.
