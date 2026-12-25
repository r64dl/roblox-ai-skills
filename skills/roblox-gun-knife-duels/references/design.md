# Knife, gun and showdown duels: deeper design

## The thrown knife

A blade with travel time rewards prediction and gives the target a chance to dodge. Fly it on the server in short ray steps and draw it on clients.

```luau
export type Blade = { position: Vector3, velocity: Vector3, age: number, ignore: { Instance } }

local function stepBlade(blade: Blade, dt: number): (boolean, BasePart?)
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = blade.ignore
	local move = blade.velocity * dt
	local hit = workspace:Spherecast(blade.position, 0.6, move, params)
	blade.age += dt
	if hit then
		return true, hit.Instance
	end
	blade.position += move
	return blade.age > 3, nil
end

return stepBlade
```

Remove every blade when a round ends, so a late throw cannot score in the next one.

## Fairness under lag

A player with delay sees the opponent where they were a moment ago. The simple server ray favors the target. If playtests show shots that should have hit, keep a half second history of positions and check the shot against the past, capped at about 250 ms. Never accept a hit position from the client. See `roblox-server-authority`.

## Skin data

```luau
export type Skin = {
	id: string,
	weapon: "Knife" | "Gun",
	rarity: string,
	price: number?,
	effect: string?,
}

export type Loadout = { knife: string, gun: string }

local function owns(inventory: { [string]: number }, id: string): boolean
	return (inventory[id] or 0) > 0
end

return owns
```

The server checks ownership before equipping. Keep every skin the same size in the hand.

## Team duels

For 2v2 and up, block team damage, show allies with an outline and let fallen players watch their team. A party leader's pad choice should pull the whole party. Fill missing places only if everyone agrees, and end a match cleanly when one side is empty.

## Quick draw variant

In a quick draw, both players hold still until a signal. The server picks a random delay from 2 to 5 seconds, then sends the signal and records when each shot arrives. A shot before the signal loses the round. Because delay differs between players, compare each player's reaction with the time the signal reached their own screen only as far as the server can measure it, and call very close results a draw. Keep the signal clear: a bell, a flash on a lamp post and a word on screen. This mode needs no movement controls, so it works well for new players and for touch screens.

## Ranks and rewards

Rank should move more for beating a stronger player. Stop farming: give much less for repeat matches against the same person in a short time, and nothing for rounds where one side never moved. Win streaks can put a marker over a player's head that invites challenges.

## Arena design

Build arenas around one question each. A long hall asks whether you can aim. A room with two pillars asks whether you can time a peek. A raised walkway asks whether you will trade height for exposure. Keep spawns out of each other's line of sight so the round starts with a choice, and keep cover large and plain, because clutter makes hits feel unfair. Watch which side wins more often in each arena, and fix or remove any that leans clearly.

## Content plan

- Launch: four arenas, both weapons, twenty skins, ranks and a daily task.
- Arenas differ by cover and height, not only color.
- Limited modes keep it fresh: one bullet each, knives only, low gravity.

## Lobby and social play

Large servers of 30 or more keep opponents available, with several arenas visible from the lobby so people watch and pick rivals. Let spectators follow a match. Add rematch, decline and friend-only challenges, so nobody is chased into duels.

## Performance

- Disable collisions and shadows on skin effects.
- Cap particles for expensive skins, and draw them only for players near that arena.
- Reuse tracer parts.

## Controls

On touch, place fire and throw as two large buttons above the jump button, and support aiming by dragging anywhere on the right half. On gamepad, right trigger fires, left trigger throws and a face button swaps. Slight aim assist on touch and gamepad is fair if it is the same for everyone using that input.

## Accessibility and maturity

Add an outline color setting for opponents and a countdown that is both shown and heard. Keep defeats bloodless, such as a fall or a fade. Weapon games still need honest answers in the maturity questionnaire (`roblox-content-policy`). Invent your own characters and weapon designs.

## First three updates

1. Week 1: hit fairness, spawn and cover fixes.
2. Week 3: a new arena set and a spectate camera.
3. Week 6: ranked season with a cosmetic reward.

## Checklist

- [ ] From joining to first duel takes under 20 seconds.
- [ ] Each death shows where the shot came from.
- [ ] Attacks outside a live round are ignored.
- [ ] Skins change looks only.
