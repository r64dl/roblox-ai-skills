---
name: roblox-horror
description: Build horror with atmosphere, stalking monsters, chases, hiding, puzzles and well-paced scares. Use for scary or suspense games.
license: MIT
metadata:
  category: genres
---

# Horror

## Tension curve

Calm, unease, threat, peak, release. A game at maximum fear all the time stops being scary. Give a safe room after every peak.

## Tools, by strength

1. **Sound**: distant footsteps, sudden silence, a breath behind the player. Most of horror is audio.
2. **Darkness with a weak light**: a flashlight that narrows vision and runs down.
3. **Uncertainty**: something moved while they looked away.
4. **Vulnerability**: slow doors, limited stamina, nowhere obvious to hide.
5. **Jump scares**: rare, and earned by build-up. Two or three per hour.

## Monster director

Do not let the monster simply chase the nearest player. A director tracks a tension value and decides when it may appear.

```luau
--!strict
type Director = { tension: number, restUntil: number }

local function update(director: Director, dt: number, now: number, nearestDistance: number, seen: boolean): string
	local gain = if seen then 0.25 elseif nearestDistance < 40 then 0.08 else -0.05
	director.tension = math.clamp(director.tension + gain * dt, 0, 1)
	if director.tension >= 1 then
		director.tension = 0.4
		director.restUntil = now + 45 -- the player has had enough, so back off
	end
	if now < director.restUntil then
		return "Retreat"
	elseif director.tension < 0.3 then
		return "Hint" -- noises, shadows, no direct contact
	end
	return "Stalk"
end

print(update({ tension = 0, restUntil = 0 }, 1, 0, 100, false))
```

**Moves only when nobody looks**: each client reports whether the monster is on screen and unobstructed. The server freezes it if any living player sees it, and also checks this itself with look direction and a raycast.

## Chases

Loud cue at the start, a clear route with light, obstacles to slide or vault, and a definite end. The monster should be slightly faster on straights and slower at corners. Lasting 20 to 40 seconds is enough.

## Multiplayer

Friends make it less scary, so split them: tasks in different places, proximity voice, a downed state that needs rescue.

## Responsibility

Answer the content questionnaire honestly about fear, blood and violence. It decides which ages can play. Add a flashing-light option, avoid realistic gore and self-harm themes, and never use real tragedies.

## Go deeper

Forty real games with numbers and links are in `references/games.md`. For one exact style, open: `roblox-monster-chase-horror`, `roblox-anomaly`, `roblox-liminal-backrooms`, `roblox-bunker-paranoia`, `roblox-killer-vs-survivors`, `roblox-night-survival`, `roblox-story-games`.

## Related skills

`roblox-lighting`, `roblox-audio`, `roblox-enemy-ai`, `roblox-content-policy`, `roblox-prop-kits`, `roblox-creature-design`

## Official docs

- [Global lighting](https://create.roblox.com/docs/environment/lighting)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
