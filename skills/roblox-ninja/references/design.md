# Ninja games: deeper design

## Technique data

```luau
export type Technique = {
	id: string,
	sequence: string,
	element: string,
	cost: number,
	cooldown: number,
	rank: number,
	kind: "Projectile" | "Trap" | "Movement" | "Area",
}

local function usableBy(technique: Technique, rank: number): boolean
	return rank >= technique.rank
end

local function conflicts(a: Technique, b: Technique): boolean
	return a.id ~= b.id and a.sequence == b.sequence
end

return { usableBy = usableBy, conflicts = conflicts }
```

Run `conflicts` across the whole list at startup so two techniques never share a sequence.

## A world of your own

Pick one idea that shapes everything: lantern guilds in a floating city, gardeners who fight with plants, couriers who fold paper into weapons. Then name villages, ranks and techniques from that idea. Your game becomes recognizable instead of a copy.

| Element idea | Plays like | Answered by |
| --- | --- | --- |
| Paper | Many small throws | Area burst |
| Mist | Hiding and repositioning | Lantern light |
| Bamboo | Walls and cages | Movement |
| Sparks | Fast lines | Sidestep |

## Stealth

Missions gain tension with simple, visible rules: enemies see in a cone, bushes hide you, running makes noise. Show a filling eye icon before anyone raises an alarm. A silent takedown should be a bloodless knockout.

## Movement

Wall run and tree jumps should work by holding forward and jump, with no precise angle. Simulate on the player's device and validate distance on the server. Give water walking to a rank, so it reads as progress.

## Missions

| Rank | Example |
| --- | --- |
| Student | Deliver a parcel across roofs |
| Scout | Recover scrolls from a camp without alarms |
| Guard | Escort a cart |
| Master | A team fight against a named rival |

Pair each with a teacher character who gives one line of story and one reward.

## Clans and styles

A clan gives a passive and a look, such as quieter steps or a longer dash. Keep passives small. Allow free rerolls at milestones and keep one saved slot, so a player never loses a favorite by accident.

## Progression

Ranks unlock technique slots and longer sequences. Scrolls come from missions. Mastery on a technique shortens its cooldown slightly and changes its effect color at milestones.

## Social play

Three-player cells with a shared mission board. A sparring ring with consent. A village square for emotes and showing rank. Roleplay needs filtered names and report tools (`roblox-text-filtering`).

## Performance traps

- Cloned decoys and substitution logs that are never removed.
- Trails on every thrown tool.
- Many computer enemies pathfinding every frame.
- Large forests of unique meshes.

## Balancing techniques against movement

This genre lives or dies on whether a fast player can escape. Area techniques need a ground mark before they trigger. Traps need a visible seal. Projectiles should be slower than a dash at close range. When one technique shows a much higher win rate, lengthen its sequence or its recovery before cutting damage, because players notice weaker hits more than a slower weave.

## The first session

Teach one two-sign technique in a quiet courtyard with a straw target. Then teach substitution by having the teacher throw something slowly. Then send the player across three roofs to deliver a message, which teaches movement with no fight at all. Only after those three lessons should the arena or the mission board open. Let players skip the lessons on a second character or a new server, and keep the courtyard available for practice.

## Controls

| Action | Keyboard | Touch | Gamepad |
| --- | --- | --- | --- |
| Signs A, B, C | Z, X, C | Three buttons that appear in weave mode | Face buttons while holding a bumper |
| Release | Click | Tap release | Right trigger |
| Substitution | F | Dedicated button | B |

Offer quick slots that replay a learned sequence with the same total weave time. It keeps phones competitive without making techniques instant.

## Accessibility

Signs carry letters and shapes, not only colors. Each technique has a distinct sound. Offer reduced flashes and a camera that does not spin during wall runs.

## First three updates

1. Week 1: shorten the worst sequences and tune substitution.
2. Week 3: a new element with three techniques.
3. Week 6: a co-op raid mission.

## Checklist

- [ ] A new player casts a technique in the first minute.
- [ ] Every technique can be seen coming and answered.
- [ ] Sequences are written down in game.
- [ ] The world, names and powers are original.
- [ ] Paid rolls show odds.
