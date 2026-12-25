# Animal life: deeper design

## Data model

```luau
export type Species = {
	id: string,
	role: "Predator" | "Prey" | "Scavenger",
	speed: number,
	jump: number,
	senses: number,
	skills: { "Climb" | "Swim" | "Dig" | "Fly" },
	young: string,
}

export type Animal = {
	species: string,
	name: string, -- stored raw, filtered before every showing
	coat: { string },
	markings: { string },
	age: number,
}

export type Profile = { version: number, coins: number, animals: { Animal }, unlocked: { [string]: boolean } }

return {}
```

## Predator and prey

Balance by senses and escape routes, not only damage. Prey hear farther, turn faster and fit through gaps. Predators are fast in a short burst and tire. A crouch that shrinks scent and footstep noise makes stalking a skill. Keep the catch clean, with no gore, and let a caught player return quickly.

## Young and family

Players like to care for each other. Let an adult offer to carry a young animal only after the young player accepts, with a jump button that always gets down. Adoption and den sharing need the same consent. Do not add mating or romance mechanics. New young arrive through a nest or den spot.

## Seasons and events

| Event | Change |
| --- | --- |
| Rain | Scents fade, puddles give water |
| Snow | Tracks show, food is scarce |
| Drought | Everyone shares one waterhole |
| Migration | A herd crosses the map |

Events move players toward each other, which is where stories start.

## Roleplay safety

Use Roblox chat, filter names and descriptions, give block and report controls, and let owners of private servers set rules. Avoid sleeping or carry actions that can hold another player in place. See `roblox-moderation-bans` and `roblox-content-policy`.

## Content plan

Launch with 4 animals that move differently, 3 habitats, 12 markings, 10 actions (sit, lie, groom, call, stretch, pounce, dig, drink, carry, play) and one weather. Invent your own clans and lore. Roleplay based on a book or film series needs that owner's permission.

## Progression

Unlock markings by doing animal things: a long swim, many shared meals, a season survived. Keep cosmetics varied, since identity is the reward. Allow several saved animals.

## Server size and social play

20 to 60 players suit open wilds. Six to ten suit a house pet game. Give packs a marker and a den that others can see but not destroy.

## Performance

Custom rigs replace the usual avatar, so test joint counts and collision shapes. Thin grass far away, limit cloud and particle layers, and draw scent only on the sniffing client.

## Controls and accessibility

Touch needs a stick, jump, one context action and an actions wheel. Gamepad maps the wheel to a shoulder button. Scent should use shape and motion, not only color, and calls should show a direction icon.

## First three updates

1. Movement and collision fixes per species.
2. A new habitat with a skill that matters there.
3. A new animal and a season.

## Checklist

- [ ] Sitting and lying down look good from every side.
- [ ] A new player understands sniffing in one try.
- [ ] No player can be held against their will.
- [ ] Each animal changes how the map plays.

## Needs that start stories

Keep needs few and slow. Hunger and thirst give a reason to leave the den, and warmth or rest can be added in winter. A shared need works best: one large catch feeds several, a den is warmer with more bodies in it, and a young animal cannot yet reach the good water alone. In roleplay versions offer a private server setting that turns needs off, because many groups want only to talk and explore. Never let a need punish a player who is standing still to chat for a few minutes.

## Den building

Offer marked den sites (a hollow log, a cave, a bank) rather than free digging at first. Members can add bedding, a food store and small found objects. The den is where the pack respawns and where new players can ask to join. Save decorations to the founder, clear the site when the pack leaves, and limit how close two dens can be.

## The first five minutes

Start the player as their chosen animal beside water, with one scent trail leading to food. Teach sniffing by making that trail the answer. Then let them hear a friendly call from a computer animal, follow it and learn one social action. No menu should appear until they have moved, sniffed and eaten.

Test the opening with someone who has never played this type, and watch where they stop. If they stand still looking at the screen, the animal needs a clearer scent, sound or nearby friend.
