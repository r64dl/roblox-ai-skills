# Battlegrounds: deeper design

## Move data

Describe each skill as data and let one server function run it. Then balance changes are number edits, and a new fighter is mostly animation work.

```luau
export type Move = {
	id: string,
	windup: number,
	active: number,
	recovery: number,
	cooldown: number,
	damage: number,
	reach: Vector3,
	breaksBlock: boolean,
	ragdoll: boolean,
}

export type FighterDef = {
	id: string,
	health: number,
	walkSpeed: number,
	moves: { Move },
	ultimate: { Move },
}

local function totalTime(move: Move): number
	return move.windup + move.active + move.recovery
end

local function damagePerSecond(move: Move): number
	return move.damage / math.max(totalTime(move), move.cooldown)
end

return { totalTime = totalTime, damagePerSecond = damagePerSecond }
```

Print damage per second for every move and look for outliers. Then play, because reach and windup matter more than the average.

## The triangle that keeps fights interesting

| Choice | Beats | Loses to |
| --- | --- | --- |
| Light combo | Slow skills | Block |
| Block | Lights | Guard-breaking skill, hits from behind |
| Guard breaker | Block | A quick light during its windup |
| Dash | Slow windups | Waiting and punishing its end |

If one choice has no loser, the genre collapses into that button. Give each fighter at least one guard breaker with a clear color flash and sound.

## Hit feedback

- Freeze the two animations for 0.05 to 0.1 s on heavy hits. Do it on the client only.
- Show a flash on the victim, a short camera shake for the two involved, and nothing for bystanders.
- Play the attacker's swing at once on their device, then add the impact when the server confirms. Waiting for the server to start the swing feels broken.
- Scale sound with the move. The fourth light hit should sound different from the first three.

## Ragdoll and knockback

Knockback is a short impulse on the victim. The victim's device normally simulates their character, so send them the direction and let their client apply it, then let the server verify that they moved roughly that far. See `roblox-network-ownership` and `roblox-ragdoll`. While ragdolled, a player cannot be hit again, which gives a natural pause and a fair restart.

## Ultimate design

- Fill from damage dealt and, more slowly, damage taken, so a losing player still gets a turn.
- Give it a one-second transformation during which the user cannot be hit and cannot hit.
- Replace the four skills with four bigger ones. Do not only raise damage.
- End it with a visible fade so others know when to strike back.
- Reset the meter on death, or keep a quarter of it to soften a bad streak.

## Characters and content

Start with two or three fighters that answer different wishes: a rusher with short reach, a zoner with a thrown object, a grappler who is slow but breaks guards. Write each one a single sentence, such as "a street drummer whose hits stack rhythm bonuses". If two sentences sound alike, cut one.

For each new fighter budget: an idle pose, a run, four light hits, eight skill animations, one transformation and a sound set. That list, not code, is what decides your update pace.

## Progression

Kills should unlock cosmetics and titles more than power. A simple track works: emotes at 25 kills, a kill effect at 100, a color set at 250. Count an assist for damage in the last 10 seconds. Ignore kills on the same victim more than three times in a few minutes, which stops farming between friends.

## Server size and social play

Twelve to twenty players keeps a fight always nearby. Add a duel corner where two players consent to a fair fight that others can watch. Let private server owners toggle cooldowns for practice, but never let private server stats feed public leaderboards.

## Performance traps

- Destruction debris made of real parts on the server. Spawn it on each client, cap it and remove it within seconds.
- One loop per player per frame for hit checks. Check only during the active window.
- Particle emitters left enabled after a move ends.
- Loading every fighter's animations at join. Load the chosen one.

## Touch and gamepad

| Action | Touch | Gamepad |
| --- | --- | --- |
| Light | Large button under the right thumb | Right trigger |
| Block | Hold button beside it | Left bumper |
| Dash or escape | Button above, changes icon when ragdolled | B |
| Skills | Arc of four | Face and bumper buttons |
| Ultimate | Separate, glows when full | Click right stick |

Add soft aim assist that turns the character a little toward the nearest target in front when attacking. Phone players cannot turn as precisely. See `roblox-input`.

## Accessibility

Offer a setting to reduce camera shake and screen flashes. Mark guard breakers with a shape and sound, not only red. Keep skill names on buttons readable at phone size.

## Content rating

Fighting games need an honest answer in the content questionnaire, especially about blood and realism. Cartoon impacts without blood keep your audience widest. See `roblox-content-policy`.

## First three updates

1. Week 1: fix the strongest combo, add a dummy setting and report a few balance numbers to players.
2. Week 3: one new fighter with a different plan from the rest.
3. Week 6: a ranked duel queue or a seasonal cosmetic track.

## Checklist

- [ ] Every attack has a tell that a new player can learn.
- [ ] Every combo has an exit.
- [ ] The server rejects attacks in the wrong state.
- [ ] A phone player can block, escape and use all four skills.
- [ ] No pass adds damage, health or range.
- [ ] Characters, names and arena are your own.
