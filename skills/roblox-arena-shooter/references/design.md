# Arena shooters: deeper design

## Weapon roles

```luau
export type Weapon = {
	damage: number,
	head: number,
	perSecond: number,
	clip: number,
	reload: number,
	range: number,
}

local WEAPONS: { [string]: Weapon } = {
	Rifle = { damage = 18, head = 1.5, perSecond = 8, clip = 30, reload = 1.8, range = 250 },
	Scatter = { damage = 70, head = 1.2, perSecond = 1.2, clip = 5, reload = 2.2, range = 30 },
	Pulse = { damage = 40, head = 2, perSecond = 2.5, clip = 10, reload = 1.4, range = 180 },
}

local function secondsToDefeat(weapon: Weapon, health: number): number
	local shots = math.ceil(health / weapon.damage)
	return (shots - 1) / weapon.perSecond
end

return { list = WEAPONS, secondsToDefeat = secondsToDefeat }
```

Compare weapons on time to defeat at their best range, then give each a weakness at another range. Keep the list short until each one is picked by someone.

## Movement

Slide, jump from slide and wall run are popular. Run movement on the client for response, and have the server watch for impossible speed with room for lag (`roblox-network-ownership`, `roblox-movement-abilities`). Build maps after the movement is final, because gap sizes depend on it.

## Map recipe

Make a small map: cross it in about 6 to 8 seconds. Mix one open middle, one tight route and one high spot with two ways up. Label areas with color and a large shape so players can call them out. Destructible cover is exciting but needs a full reset between rounds.

## Rounds and rank

Duels need a lobby with pads, a short countdown, equal loadouts and a rematch button. Rank with a simple rating that moves more when the result is surprising, and count a leaver as a loss only after they had a chance to reconnect. Keep new players with new players, using bots if the queue is empty, and label bots honestly.

## Feedback that feels fair

Players accept defeat when they understand it. Play a distinct sound and marker for a body hit, a head hit and a defeat. Point an arrow toward incoming damage. After a defeat, show who did it, with which weapon, from how far and how much health they had left. Give footsteps and reloads clear audio with a short range, and mirror those cues visually. Let the winner's effect be visible but brief, so it never hides the next target. Keep damage numbers optional.

## Cheating

The server checks fire rate, ammo, reload time, origin near the shooter and a clear line. It keeps a short history of positions for lag compensation. Statistics such as headshot share flag accounts for review, not for instant bans (`roblox-anti-cheat`, `roblox-moderation-bans`).

## Tone and content

Bright, toy like effects suit a wide audience. Avoid blood and realistic injury unless you accept the higher content rating, and answer the questionnaire to match.

## Progression that keeps duels fair

Give experience for playing and a little more for winning. Levels unlock skins, titles, finishers and new weapons that are sidegrades. Daily goals that ask for a different weapon or mode spread players out and teach them the game. Ranked play should use a fixed or fully unlocked loadout, so a new account and an old one hold the same tools.

## Server size and performance

Eight to sixteen players in one arena. Effects add up: pool tracers, impact marks and sounds, cap their number and replicate only the shot, not the particles. Test on an old phone at full server.

## Controls

Touch needs a fire button on both sides, drag to look and optional automatic fire when on target, kept equal across touch players. Gamepad needs sensitivity, dead zone and mild aim help. Offer field of view, shake off, colorblind team colors and visual cues for footsteps.

## First match for a new player

Protect the first experience. Put newcomers in a small match with others who are also new, give the plainest weapon with a forgiving fire rate and show three hints at most: move, aim, reload. A practice corner with targets that fall over lets them test controls without pressure. After the match, show one thing they did well, such as accuracy or an assist, before the scoreboard. Watch how many first time players start a second match, and if few do, look at how long they survived after spawning.

## First three updates

1. Spawn and weapon tuning from real match data.
2. One new map and a gun game mode.
3. A ranked season with cosmetic rewards.

## Checklist

- [ ] First shot within 20 seconds of joining.
- [ ] No spawn is visible from a common camping spot.
- [ ] Every weapon is earnable.
- [ ] Damage is decided on the server.
- [ ] Weapon names and skins are original.
