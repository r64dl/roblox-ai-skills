# Tactical shooters: deeper design

## Capture points

Objectives pull teams together. Count players of each side inside an area and move a progress value on the server.

```luau
export type Point = { owner: string?, progress: number, side: string? }

local function step(point: Point, counts: { [string]: number }, delta: number)
	local leader: string? = nil
	local best, tie = 0, false
	for side, count in counts do
		if count > best then
			leader, best, tie = side, count, false
		elseif count == best then
			tie = true
		end
	end
	if not leader or tie or leader == point.owner then
		return
	end
	if point.side ~= leader then
		point.side, point.progress = leader, 0
	end
	point.progress += delta * math.min(best, 3) / 20
	if point.progress >= 1 then
		point.owner, point.progress = leader, 0
	end
end

return { step = step }
```

Cap the speed bonus so a whole team on one point is not the only tactic.

## Classes

| Class | Only this class can | Gives up |
| --- | --- | --- |
| Medic | Revive quickly | Range |
| Support | Drop ammo | Speed |
| Scout | Mark enemies for the squad | Armor |
| Engineer | Build cover, repair vehicles | Magazine size |

## Suppression and contact

Near misses can shake the view slightly and muffle sound for a moment. Keep it brief and offer a setting. Preset squad pings such as move, hold, enemy and help work across languages.

## Co-op raids

Suspects should hide, surrender, flee or resist, chosen by the server with a shout command raising the chance to surrender. Reward arrests and rescues above defeats and penalize harming bystanders. Randomize positions each run. Pathfind rarely and check sight with raycasts a few times a second (`roblox-enemy-ai`, `roblox-npc-pathfinding`).

## Mission flow for small squads

A good raid has four beats. A short briefing shows the site from above with two or three entry doors. The approach is quiet, so the squad can agree on a plan. The breach is loud and fast, with suspects reacting to how the team entered. The sweep is slow again, checking rooms and escorting people out. End with a report card listing rescues, arrests, revives and mistakes, and let the squad retry the same layout with new positions. Keep a mission between 5 and 10 minutes so that a failed run does not sting for long.

## Progression

Experience for objectives, revives and resupply unlocks classes, camo and patches of your own design. Unlock attachments that change handling with a trade-off, never plain damage.

## Spawning in large battles

Offer the base, a captured point and a squad leader who is out of combat. Disable a spawn while enemies are near it.

## Communication without voice

Not every player talks. Give a ping button that marks what the crosshair touches, with the word and an icon chosen by context: door, enemy, teammate down, ammo. Show the downed marker through walls to squad mates only, with the seconds left. A short radio wheel with preset lines lets a squad leader order a hold or a push. Rate limit all of it on the server so nobody can flood the screen.

## Tone

Keep nations and factions invented. No gore, no executions, no dismemberment. War themes affect the content rating, so answer the questionnaire accurately and update it when you add vehicles with explosions or harsher effects.

## Server size and performance

Raids suit 4 to 8, battles 24 to 40 or more. Vehicles, destructible cover and many rays are the costs. Limit debris, restore destroyed walls between rounds and use streaming on wide maps.

## Devices and accessibility

Touch players need lean, crouch and reload buttons placed around the thumbs, plus optional auto sprint. Gamepad puts pings on the directional pad. Mark squads with shapes, add subtitles for orders and offer shake reduction.

## Balancing lethality

Test how long a careless player lasts in the open and how long a careful one lasts behind cover. The first should be a few seconds, the second much longer. If defenders win nearly every round, add an approach or a smoke tool before changing weapon damage, and check the numbers again after a week of play.

Log who is revived and by whom, because a class that never revives may be standing too far back.

## First three updates

1. Netcode and spawn fixes from player reports.
2. A second map with a different shape of fight.
3. A commander or squad leader tool.

## Checklist

- [ ] A downed player always sees a timer and a way out.
- [ ] The objective is readable from the first spawn.
- [ ] Teamwork earns as much score as eliminations.
- [ ] Free loadouts can win.
- [ ] Factions, insignia and maps are original.
