# Zombie and wave shooters: deeper design

## Enemy roles

A good horde is a puzzle made of simple pieces. Each role asks the team for a different answer.

| Role | Behavior | Answer it demands |
| --- | --- | --- |
| Walker | Slow, many | Aim and ammo discipline |
| Runner | Fast, weak | Attention behind you |
| Brute | Slow, tough, breaks walls | Focused fire |
| Spitter | Stops at range | Moving, leaving cover |
| Screamer | Speeds up others | Target priority |
| Boss | Telegraphed big attacks | Spreading out |

Give each one a silhouette and a sound that can be told apart without color. Introduce one new role at a time, alone first.

```luau
export type EnemyDef = {
	name: string,
	cost: number,
	health: number,
	speed: number,
	damage: number,
	attackGap: number,
	reward: number,
	fromWave: number,
}

export type WeaponDef = {
	damage: number,
	fireGap: number,
	magazine: number,
	reload: number,
	price: number,
}

export type RunState = {
	wave: number,
	cash: { [number]: number },
	owned: { [number]: { [string]: boolean } },
	doors: { [string]: boolean },
}

return nil
```

## Moving the horde

Pathfinding for every enemy each second will stall the server. Use layers:

1. If there is a clear line to the target, move straight at it.
2. Otherwise compute a path, at most once per second per enemy, spread across frames.
3. On open maps, bake a grid of directions toward the players once and let all enemies read it.

Set server network ownership on enemy root parts so a nearby client cannot take control of them. Pick targets by distance with a little stickiness, or enemies will jitter between two players.

```luau
local function retarget(current: Vector3?, candidates: { Vector3 }, from: Vector3): Vector3?
	local best = current
	local bestScore = if current then (current - from).Magnitude * 0.75 else math.huge
	for _, position in candidates do
		local score = (position - from).Magnitude
		if score < bestScore then
			best, bestScore = position, score
		end
	end
	return best
end

return retarget
```

## Downs and revives

A downed player crawls or stays put with a visible timer. A teammate holds a `ProximityPrompt`, and the server checks distance for the whole hold. Cancel if the helper is hit hard or moves away. Solo players need something too, such as one self-revive per run that is bought during a break.

## The between-wave economy

Money should force a choice. If a team can buy everything by wave 8, the run is over in all but name.

- Pay for kills, plus a flat bonus to everyone when the wave ends, so healers and builders are not starved.
- Price ammo so that wasteful fire hurts a little.
- Doors to new areas are team purchases that open better guns and new attack routes together.
- Let players drop cash to friends.

Keep run cash separate from saved currency. Saved currency buys unlocks such as a starting weapon or class, never a head start so large that early waves become empty.

## Content plan

- Launch: one map with three areas, four enemy roles, eight guns, one boss.
- Each area should change the fight: a long street for rifles, a tight basement for shotguns, a roof with drops.
- Secrets that take several players, such as two switches at once, give veterans a reason to return.
- Difficulty tiers reuse a map with new mixes rather than only more health.

## Server size and social play

Four to eight players gives each person a job. Large arenas with twenty or more work when the spectacle is the point, but split them into several doors so people are not shooting over shoulders. Scale the budget by living players, and recheck it when someone leaves. Late joiners arrive at the next break with some catch-up cash.

## Performance

- Cap the number alive and queue the rest. A queue feels endless without costing anything.
- Strip enemy models: few parts, no unneeded humanoid states, one shared animation set.
- Play animations and blood or hit effects on clients only.
- Remove corpses after a couple of seconds, and pool models if cloning shows up in the profiler.
- Send one compact state update for the wave, not a remote for every enemy.

## Controls

On touch, a large fire button on the right with a second one on the left, gentle aim assist, and automatic reload at empty. On gamepad, right trigger fires, left aims, and a face button revives. Keep interaction prompts away from the fire button so a revive is never fired by mistake.

## Accessibility and maturity

Offer reduced flashing and camera shake, a larger hit marker, and subtitles or icons for warning sounds. Cartoon enemies and little gore widen your audience. Answer the maturity questionnaire truthfully (`roblox-content-policy`).

## First three updates

1. Week 1: balance from the wave where most runs end, stuck enemy fixes, two guns.
2. Week 3: a second map with one new enemy role.
3. Week 6: a timed event boss and a cosmetic reward track.

## Checklist

- [ ] First enemy falls within 20 seconds of joining.
- [ ] Every wave ends, even if an enemy gets stuck.
- [ ] Damage, ammo and cash live on the server.
- [ ] A downed player always has something to watch or do.
- [ ] Wave 10 asks for a different tactic than wave 3.
