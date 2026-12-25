# Sword fighting: deeper design

## Weapon table

Every weapon should change how you stand, not only how much you hurt.

```luau
export type Weapon = {
	id: string,
	reach: number,
	windup: number,
	recovery: number,
	damage: number,
	walkSpeed: number,
	lunge: number,
}

local WEAPONS: { [string]: Weapon } = {
	Shortblade = { id = "Shortblade", reach = 5, windup = 0.15, recovery = 0.2, damage = 18, walkSpeed = 18, lunge = 0 },
	Longsword = { id = "Longsword", reach = 6.5, windup = 0.22, recovery = 0.3, damage = 28, walkSpeed = 16, lunge = 3 },
	Greatblade = { id = "Greatblade", reach = 8, windup = 0.45, recovery = 0.55, damage = 50, walkSpeed = 14, lunge = 0 },
	Spear = { id = "Spear", reach = 9.5, windup = 0.3, recovery = 0.45, damage = 24, walkSpeed = 15, lunge = 5 },
}

local function threatRange(weapon: Weapon): number
	return weapon.reach + weapon.lunge + weapon.walkSpeed * weapon.windup
end

return { WEAPONS = WEAPONS, threatRange = threatRange }
```

`threatRange` estimates how far away a weapon is dangerous. If one weapon has the longest range and the highest damage per second, it is the only weapon anyone will carry.

## Lunge and clash

A lunge is a short forward burst at the end of a windup. It gives the patient player a way to catch a retreating one, and a long recovery when it misses. Apply the movement on the attacker's device and have the server check that the distance stayed within the weapon's number.

A clash happens when two active windows overlap and both are in reach and facing each other. Cancel both, push each back two studs, and play one loud sound. It feels generous and prevents unexplained trades.

## Aiming the side

| Input | Side chosen |
| --- | --- |
| Mouse moved left or right before clicking | That side |
| Mouse moved up | High |
| Touch swipe on the attack button | Direction of the swipe |
| Gamepad right stick while pressing attack | Stick direction |
| No direction | Alternate left and right |

For young audiences, ship a simple mode where any parry blocks any side, and use direction only in ranked duels.

## Growing sword variant

The blade gets longer while you survive and resets when you fall. It creates a leader everyone wants to catch.

- Cap the length, or the leader covers the map.
- Make longer swords slower to recover.
- Show the leader on the minimap or with a tall marker.
- Scale the server reach with the same function that scales the model.

## Adventure variant

If enemies are computer controlled, give each a windup color and sound that players can parry. Use `roblox-enemy-ai` for behavior, roll drops on the server (`roblox-loot-tables`), and save owned blades (`roblox-inventory`). Keep arena stats separate from adventure stats.

## Arena plan

| Area | Purpose |
| --- | --- |
| Spawn hall | Safety, weapon racks, cosmetics |
| Flat courtyard | Learning and fair duels |
| Bridges | Forced close fights |
| Tower or hill | A goal to hold for bonus points |
| Duel ring | Opt-in one against one with watchers |

## Progression and social

Score points for defeats and assists, with a bonus for ending a long streak. Unlock blades at point totals. Show the current streak over heads. Teams of two or three colors add purpose in larger servers. Servers of 16 to 30 suit free-for-all maps, and fewer suits duels.

## Performance traps

- Running hit samples for players who are not swinging.
- Trails and particles on every idle sword.
- Server tweening of sword parts. Animate on clients.
- Keeping connections from old characters alive (`roblox-memory-leaks`).

## Controls

Hold the camera behind the shoulder with shift lock available, and give phone players a lock button that keeps facing the nearest opponent. Place attack and parry where one thumb can reach both.

## Accessibility and content

Signal sides with arrows and sounds as well as animation. Offer reduced flashes. Keep hits bloodless unless you have answered the content questionnaire to match, and see `roblox-content-policy`.

## First three updates

1. Week 1: tune reach and parry from player reports, add a training dummy that swings.
2. Week 3: one new weapon type and a duel ring queue.
3. Week 6: a second map and a season of blade skins.

## Checklist

- [ ] Standing just out of reach is safe.
- [ ] Every swing can be seen coming.
- [ ] A successful parry is obvious to both players.
- [ ] No sword for sale beats a free one in the arena.
- [ ] Spawns cannot be camped.
