# Hunting: deeper design

## Species as personalities

Species should differ in how they are found and approached, not only in price and health.

| Species idea | Sense that matters | How you beat it |
| --- | --- | --- |
| Deer | Smell and hearing | Stay downwind, move when it feeds |
| Wild hog | Smell, weak sight | Approach fast but from the right side |
| Turkey | Very sharp sight | Hide still and call it in |
| Duck | Sight from above | Wait in a blind |
| Predator | Comes to you | Watch your back |

```luau
export type Species = {
	name: string,
	sight: number,
	hearing: number,
	smell: number,
	runSpeed: number,
	herd: { min: number, max: number },
	activeHours: { from: number, to: number },
	baseValue: number,
}

export type Trophy = {
	species: string,
	weight: number,
	points: number,
	variant: string?,
	clean: boolean,
	takenAt: number,
}

local function score(species: Species, trophy: Trophy): number
	local variant = if trophy.variant then 3 else 1
	local care = if trophy.clean then 1.25 else 1
	return math.floor(species.baseValue * (1 + trophy.points / 10) * variant * care)
end

return score
```

Roll weight and points when the animal spawns, so a player can judge it through binoculars and choose to wait for a better one. That choice is the heart of the genre.

## Tracks and trails

The server drops a small record whenever an animal moves a set distance. Clients draw only the records near them.

```luau
export type Track = { position: Vector3, heading: Vector3, species: string, at: number, blood: boolean }

local tracks: { Track } = {}
local LIMIT, LIFE = 600, 300

local function addTrack(track: Track)
	table.insert(tracks, track)
	while #tracks > LIMIT or (tracks[1] and track.at - tracks[1].at > LIFE) do
		table.remove(tracks, 1)
	end
end

return addTrack
```

Fresh prints look sharp and old ones faded. A skill upgrade can show age in words. Wounded animals slow down and bed down after a while, so a patient follower is rewarded and nobody is left with an endless chase.

## Shot placement

Weld invisible hit zones to the animal and check which one the server ray struck. A vital zone drops it, the body wounds it, a leg slows it. Bullet drop is optional. If you add it, show a range finder and teach it.

For ownership, a simple rule is that the first hit claims the animal, and hunting partners in the same party share the payment.

## Companions

A dog can point at the nearest fresh trail, fetch birds and follow blood. Give two commands, not ten. A falcon variant turns the shot into a flight the player steers or times, which suits younger audiences and desert or meadow settings. See `roblox-pets`.

## Pacing a trip

Think of one outing as fifteen minutes with a start, a find and a return. Near the lodge, make signs common and animals calm, so beginners get an early success. Farther out, make animals warier and richer. When a player has seen nothing for several minutes, nudge the world instead of spawning something beside them: a distant call or a fresh trail in the right direction. A trip should end with a walk or drive home where the result is shown off.

## Content plan

- Launch: one valley with forest, field and water, four species, three weapons, a lodge.
- Every new area brings one new sense or method, such as calls, decoys or boats.
- Long goals: a species book with best records, a trophy wall, rare variants.
- Short goals: ranch contracts such as three hogs before nightfall.

## Server size and social play

Six to twelve players keeps the woods quiet. Make parties share wind and noise information. A shared lodge where trophies hang is where strangers talk. Guns should not damage players, and ideally cannot be raised inside safe areas.

## Performance

- Simulate only animals near a player at full rate, and update far ones every few seconds.
- Use instance streaming on large maps and keep foliage as cheap meshes (`roblox-streaming`).
- Cast sight rays only for players already inside sight range.
- Animate animals on the client.

## Controls

Provide crouch, aim, binoculars and call on big touch buttons, with a slow aim mode for scopes. On gamepad, use a stick click for crouch and triggers for aim and fire, with lower sensitivity while scoped.

## Accessibility

Show important calls as a directional icon for players without sound. Show wind as an arrow with words, and blood trails with shape as well as color.

## First three updates

1. Week 1: tune alarm numbers from how often players reach a shot.
2. Week 3: one species with a new method, plus a dog command.
3. Week 6: a second region and a weekend record competition (`roblox-leaderboards`).

## Checklist

- [ ] A new player sees an animal within three minutes.
- [ ] Players can say why an animal fled.
- [ ] Animals, ammo and rewards are server owned.
- [ ] A missed or poor shot still leads to something.
- [ ] Nothing gory, and the maturity questionnaire is answered truthfully (`roblox-content-policy`).
