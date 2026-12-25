# Horse games: deeper design

## Data model

```luau
export type Genes = { base: { string }, dun: { string }, spot: { string } }

export type Horse = {
	id: string,
	name: string,
	breed: string,
	genes: Genes,
	stats: { speed: number, stamina: number, jump: number },
	bond: number,
	care: { fed: number, watered: number, brushed: number }, -- os.time stamps
	tack: { [string]: string },
	parents: { string },
}

export type Profile = { version: number, coins: number, stalls: number, horses: { Horse } }

return {}
```

Filter horse names every time another player will see them.

## Coats that can be planned

Give each trait two copies, one from each parent. A capital letter is dominant.

```luau
local rng = Random.new()

local function inherit(mother: { string }, father: { string }): { string }
	return { mother[rng:NextInteger(1, 2)], father[rng:NextInteger(1, 2)] }
end

local function shows(pair: { string }, dominant: string): boolean
	return pair[1] == dominant or pair[2] == dominant
end

return { inherit = inherit, shows = shows }
```

Show the chance of each coat before the player confirms. Breeding should need one click at a paddock and produce a foal later. Keep it about inheritance, with no mating animation.

## Care and bond

Care should raise bond and a small temporary bonus. Neglect pauses the bonus and never harms or removes the horse. Make each task physical: carry the bucket, brush the marked patches, pick the hooves. Bond unlocks tricks, gallop and coming when whistled.

## Wild taming

Wild herds roam and flee. Approach slowly, throw the rope, then hold through bucks with a timing bar judged by the server. Give each player their own attempt, or first claim with a visible marker, so others cannot snatch.

## Competitions

| Event | Score | Server checks |
| --- | --- | --- |
| Show jumping | Time plus fault points | Gates passed in order, rails touched |
| Cross country | Time over terrain | Every checkpoint |
| Race | Finish order | Route and speed |
| Dressage | Gait changes on markers | Position at each command |

Start the clock and judge gates on the server (`roblox-racing`). Run divisions by horse level so new riders can place. Let players build and share courses from a fixed set of fences.

## Stable manager variant

Guest horses arrive with needs written on a card. Meet the trailer, lead to a stall, feed the right mix, clean and return on time. Payment depends on how many needs were met. Upgrades shorten walks.

## Content plan

Launch with 4 breeds that differ in silhouette, 8 coat colors with 3 patterns, 3 trails, 1 arena, 2 events and a small tack shop. Draw your own breeds or use real breed types; avoid brands and book or show characters.

## Progression and social play

Long goals: a full coat collection, ribbons, a custom barn and a horse club with a shared arena. 12 to 30 players works well. Group rides give a small bond bonus.

## Performance

Each horse is a rig with manes and tails. Limit summoned horses to one per player, stable the rest as data, simplify far manes and keep horse-to-horse collisions off with collision groups.

## Controls and accessibility

Touch: a stick, faster and slower buttons, jump. Gamepad: stick, shoulder buttons for gait, face button to jump. Offer auto follow on trails, a steady camera and patterns that do not rely on color alone for jump judging.

## First three updates

1. Riding feel and stuck spots.
2. A new trail and a cross country course.
3. A new pattern gene and a breeding record book.

## Checklist

- [ ] Riding is pleasant with nothing to do.
- [ ] Two horses of one breed look different.
- [ ] A week away costs nothing but bonus.
- [ ] Coat odds shown match the server.

## Making the ride feel right

Spend more time here than anywhere else. A horse should take a moment to speed up, lean into turns, turn wider at a gallop and drop a gait on a steep slope. Play hoofbeats from animation markers so the rhythm matches each gait, and change the sound for grass, sand, stone and water. Let the camera sit a little farther back as speed rises. A jump needs a clear takeoff zone: press within it for a clean jump, early or late and the horse clips a rail or refuses, with no injury and no fall that takes control away for long.

## The first session

Give every new player one free horse with a choice of coat before anything else. Lead them to brush it once, which fills the first piece of bond, then mount and follow a short trail to a lookout. On the way, teach the two gait buttons and one small log to jump. End at the stable with coins and a visible next goal, such as a saddle pad or a second stall.
