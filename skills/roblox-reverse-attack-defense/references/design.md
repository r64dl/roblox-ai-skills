# Reverse defense, lanes and sieges: deeper design

## Levels as data

A fortress is a short table, so you can add dozens without new code and test them in bulk.

```luau
export type TowerSpot = { kind: string, at: number }
export type Fortress = {
	name: string,
	teaches: string,
	pathLength: number,
	gate: number,
	towers: { TowerSpot },
	par: number, -- energy a good player needs
}

local function stars(level: Fortress, spent: number): number
	if spent <= level.par then
		return 3
	elseif spent <= level.par * 1.3 then
		return 2
	end
	return 1
end

return { stars = stars }
```

Stars for spending less energy give a reason to replay old levels with new units.

## Unit and tower pairs

| Tower | Punishes | Beaten by |
| --- | --- | --- |
| Arrow tower, fast and weak | Runners alone | Armor |
| Cannon, slow and heavy | One big unit alone | Several cheap units to waste shots |
| Splash | Clumps | Spacing deployments apart |
| Slow field | Rams | A support that cleanses or a tank that absorbs fire first |
| Blocker garrison | Straight rushes | A unit that fights back |
| Healing shrine | Weak chip damage | A burst sent all at once |

Note how several answers are about timing and not about owning a rarer unit. Keep it that way.

## Lane battler variant

Both sides deploy, and units stop to fight the first enemy in reach. The state is one list per side on a single line, still cheap on the server. Add a rising energy rate in the last minute so matches end. Against bots, give the bot a scripted deploy list per stage, which is easy to tune and fair to learn.

## Player siege variant

Players are the attackers and walk the field themselves. Then you need:

- Staged objectives: cross the ditch, break the gate, take the courtyard.
- Forward spawns that unlock with each stage, so the walk back stays short.
- Jobs that do not need aim: carry ladders, push the ram, heal, repair.
- A fixed timer for defenders to survive.

Validate every hit on the server (`roblox-melee-combat`, `roblox-projectiles`), and rotate sides between rounds. Avoid real atrocities and hateful symbols when using history, and prefer invented banners and kingdoms.

## Player-built defenses

Let players arrange towers with a point budget that grows with base level. Before a layout can be attacked, its owner must beat it with a test squad, which blocks impossible designs. Store spots on a grid. When a raid resolves, take loot with a single atomic update and grant a shield.

## Progression

1. Win levels to earn coins and new units.
2. Upgrade units in small steps, around 10 percent each.
3. A skill tree that adds rules, such as runners dodging the first shot, is more interesting than flat damage.
4. Weekly fortress with a board ranked by least energy spent (`roblox-leaderboards`).

## Content plan

Launch with 5 units, 4 towers and 20 fortresses in two themes. Introduce one new thing every third level. Level 10 and level 20 are boss forts with a moving part, such as a gate that closes on a rhythm.

## Server size and social play

Solo attacks can run in a shared lobby server, since each battle is only a few tables. Co-op attacks give each player their own energy and squad slot colors. Show friends' best spend beside each level. Sieges with walking players need 16 to 30.

## Performance

- Keep units as data. Clients predict motion from distance and speed, then correct.
- Send deploys and deaths as events once unit counts grow.
- One projectile effect pool per tower type.
- Limit damage text and camera shake.

## Touch and gamepad

Deploy buttons along the bottom edge, large enough for thumbs, with a queue on hold. On gamepad, map slots to the face buttons and bumpers. Offer a pause and half speed in solo play.

## Accessibility

Give units clear silhouettes and different footstep sounds, mark tower ranges with a pattern as well as a color, and let players turn off flashing impacts.

## First three updates

1. Week 1: nerf the winning spam squad, ease the level where most players quit.
2. Week 3: ten fortresses, one tower and the unit that answers it.
3. Week 6: player-built forts with friendly challenges before real raids.

## Checklist for a designer

- [ ] Every level can be beaten with units already earned by then.
- [ ] No single unit solves more than a few levels.
- [ ] A loss shows where it happened.
- [ ] Rewards are decided and saved by the server.
- [ ] Attacking is fun to watch with the sound on.
