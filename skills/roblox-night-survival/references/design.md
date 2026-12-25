# Survive the nights: deeper design

## Run data and saved data

Keep the run in memory and save only rewards. A run that resets is simpler and fairer than a saved world.

```luau
export type ItemDef = { id: string, stack: number, fuel: number?, food: number? }

export type Night = {
	number: number,
	threats: { [string]: number },
	event: string?,
}

export type Profile = {
	version: number,
	gems: number,
	bestNight: number,
	classes: { [string]: boolean },
	equippedClass: string,
}

local function budget(night: number, players: number): number
	return math.floor((4 + night * 2) * (0.6 + 0.4 * math.max(players, 1)))
end

return { budget = budget }
```

Spend the night budget on threats with different prices, so later nights can mix types and not just add more.

## Threats

| Threat | Behavior | Counter |
| --- | --- | --- |
| The stalker | Cannot die, avoids light, hunts the far and lonely | Stay lit, carry a torch |
| Wolves | Come in small packs, test the walls | Fight, traps |
| Thief | Steals from the store pile | Watch duty |
| Biter of walls | Ignores players and breaks defenses | Repair |
| Caller | Mimics a sound to lure players out | Count heads at the fire |

Quiet nights matter. After a hard one, give a calmer one with a discovery, such as a trader or a supply crate. Do not spawn anything inside the light or next to a bed.

## Scavenging

Divide the map into rings. Ring one holds wood and berries. Ring two has a cabin with tools. Ring three has a cave or wreck with parts for the big upgrade. Randomize which sites appear each run, but keep their looks fixed so players learn them.

Validate every pickup on the server: the item still exists, the player is close and the bag has room. Destroy the item in the same step as granting it, so two players cannot both take it.

## Camp upgrades

| Level | Unlocks | Why it feels good |
| --- | --- | --- |
| 1 | Fire | Safety |
| 2 | Workbench | Torches and axes |
| 3 | Walls and a door | Fewer things to watch |
| 4 | Bed | Skip the end of a night if most agree |
| 5 | Map or radio | New places to go |

Let players place walls and furniture freely within the camp (`roblox-placement-system`). Cozy players will stay home and decorate, which is a fine role.

## Classes

Unlock with currency earned from nights survived: a cook makes better food, a scout sees farther, a builder repairs faster. Give each class one strength, and let any class do every job.

## Ending a run

Decide how a run ends before building the first night. When everyone is down, show the night reached, the best find and what was unlocked, then offer the same party a fresh start. Reaching the named goal should play a short rescue scene and grant something visible, such as a lantern skin, that others can see in the lobby. Let players who must go leave at dawn with their reward.

## Server size and social play

Four to eight players per run. Use a lobby with party pads that teleport a group to a reserved server (`roblox-teleport-matchmaking`). Allow late joiners in early nights with a starter kit. Share fuel and food in one pile, with a log of who took what if theft becomes a problem.

## Performance

- Trees are the cost. Use few parts, streaming and simple collision (`roblox-streaming`).
- Regrow resources instead of spawning forever.
- Keep creature count low and pathfind a few times a second at most.
- One shadow casting light at the fire is enough.

## Touch and gamepad

One context button for chop, pick up, feed fire and revive. A small bag bar with drop. On gamepad, tools on the bumpers and the context button on X.

## Accessibility

A brightness setting that keeps threats visible, captions for calls and growls with a direction, and a meter for warmth that uses an icon and a number.

## First three updates

1. Week 1: tune the night where runs most often end, fix stuck creatures.
2. Week 3: one new map site and one threat that changes habits.
3. Week 6: a second map or season with its own rules.

## Checklist for a designer

- [ ] The first night is survivable without instructions.
- [ ] Every night adds a decision, not only health.
- [ ] A solo player can progress.
- [ ] Death ends in a short summary and a reward.
- [ ] The creature is your own.
