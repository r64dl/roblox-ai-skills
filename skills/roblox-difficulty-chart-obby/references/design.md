# Difficulty chart obbies: deeper design

## What each tier may use

Write this down first. It keeps builders consistent and makes the curve real.

| Tier band | Jumps | Allowed ideas | Recovery |
| --- | --- | --- | --- |
| First two | Short, wide landings | Gaps, steps | Checkpoint every stage |
| Third and fourth | Medium, narrower | Ladders, kill strips, slow movers | Every stage |
| Fifth and sixth | Precise landings | Spinners, fading tiles, wraparounds | Every stage |
| Seventh and up | Chains of precise jumps | Timing plus precision together | Every stage, or a short chain |

Difficulty comes from five dials: landing size, distance, timing window, number of jumps in a row and how visible the answer is. Turn one or two dials per tier. Longer chains raise difficulty much faster than you expect: if a player clears one jump nine times in ten, ten such jumps in a row succeed only about one time in three.

```luau
local function chainChance(singleJump: number, jumps: number): number
	return math.clamp(singleJump, 0, 1) ^ math.max(jumps, 0)
end

local function expectedTries(singleJump: number, jumps: number): number
	local chance = chainChance(singleJump, jumps)
	return if chance > 0 then 1 / chance else math.huge
end

return expectedTries
```

Use it as a planning guess, then trust your data.

## Stage records

```luau
export type StageSpec = {
	id: string,
	tier: number,
	technique: string,
	hasMovingPart: boolean,
	author: string,
}
```

Keep `id` separate from position. To reorder stages after launch, save progress as the id of the last cleared stage, or only swap stages within a tier so tier progress stays true. Decide this before release.

## Rebalancing

After a few days, list the median deaths per stage. A stage far above its neighbors is a spike. Fix in this order: make the answer visible, widen the landing, shorten the distance, split the chain. Also find stages where players leave, since quitting tells more than dying. Change a few at a time and compare.

## The chart itself

The chart is interface and art at once. Order it from easy at the bottom to hardest at the top, give each row its color and name, and light the rows the player has finished. Show friends and the server leader as small head markers beside their row. Teasing one hidden top row is a good goal, but be honest: add it when it is built. On phones, offer a small version that opens from the tier label and does not cover the course.

## Testing with the right people

Builders are the worst judges, because they know each jump. Ask three kinds of testers: someone new to obbies, a regular and a strong player. Record which tier each reaches in thirty minutes. A good launch has the new player finishing the first tier, the regular landing in the middle and the strong one still climbing. If all three stop at the same stage, that stage is the problem, whatever its color says.

Practice areas help a wall feel fair. A small room beside a hard tier that repeats its single technique, with instant retry and no rewards, lets players learn without losing ground.

## Variants

- Chart tower: no checkpoints inside a floor, one at each floor door.
- Rising hazard: a server-owned height that rises at a fixed speed, slow enough that a typical player at that tier keeps ahead. Reset it per round and offer a calm mode.
- Daily chart: build from your stage kit with a seed based on the date, keeping the tier order.

## Progression

A badge per tier, a title over the head, a trail in the tier color and a small room for each tier where only those who reached it can rest. Rebirth with a marker for those who finish. Show server first clears without mocking anyone.

## Social play

Turn off player collisions. Allow spectating a friend on a hard stage. Seats at tier entrances give players a place to watch and give tips.

## Performance

A long spiral of stages strains phones. Use streaming, one controller per moving behavior and plain materials.

## Controls and accessibility

Precise stages expose control problems. Test shift lock on keyboard and the mobile equivalent, and gamepad camera speed. Every tier color needs a written name and a number, since several colors look alike to many players. Offer a setting to reduce effects and avoid flashing hazards.

## First three updates

1. Smooth the worst spikes from data.
2. Practice mode for a single cleared stage.
3. A new top tier with a teaser on the chart.

## Checklist

- [ ] Tier rules are written.
- [ ] Every stage cleared without gear.
- [ ] Death and time data arrive in analytics.
- [ ] Reordering cannot break saves.
- [ ] Original names, colors and art.
