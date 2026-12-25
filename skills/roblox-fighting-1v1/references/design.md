# One against one fighting: deeper design

## Match data

Keep style numbers in one table. A style changes how the triangle feels without breaking it.

```luau
export type Style = {
	id: string,
	jabWindupScale: number,
	heavyDamageScale: number,
	staminaRegen: number,
	walkSpeed: number,
}

export type Record = { rating: number, wins: number, losses: number }

local K = 32

local function updateRating(winner: Record, loser: Record)
	local expected = 1 / (1 + 10 ^ ((loser.rating - winner.rating) / 400))
	local change = math.floor(K * (1 - expected) + 0.5)
	winner.rating += change
	loser.rating = math.max(0, loser.rating - change)
	winner.wins += 1
	loser.losses += 1
end

return { updateRating = updateRating }
```

This is a widely used rating method. Do not rate matches against bots, private server matches, or rounds that ended within a few seconds because someone left on purpose. Still record the leave.

## Four styles worth shipping

| Style | Strength | Weakness |
| --- | --- | --- |
| Outfighter | Longer reach, fast jab | Weak heavy |
| Slugger | Big heavy | Slow windup and walk |
| Swarmer | Cheap punches, fast regeneration | Short reach |
| Counter fighter | Larger counter bonus | Lower base damage |

Every style needs a way to beat every other. Track the win rate of each pairing (`roblox-analytics`) and adjust the worst one first.

## Defense depth without more buttons

- **Perfect guard**: guard raised within 0.15 s before impact costs the attacker stamina. Judge it on the server using when the guard message arrived, and be generous.
- **Slip**: a short side dodge on a direction plus dash input, with a recovery so it can be baited.
- **Guard break**: at zero stamina the guard drops for one second. It punishes turtling.

Add these one at a time, only after the base triangle is fun.

## Knockdowns and rounds

A knockdown is a pause that creates a comeback story. At zero health, start a count of ten. The downed player taps in time to fill a bar and stands with less maximum health. A third knockdown in one round ends it. Keep the whole count under eight real seconds.

## Matchmaking and waiting

- Pads in a gym are easy to understand and let friends choose each other.
- A queue button with cross-server search helps small games (`roblox-teleport-matchmaking`).
- Offer a bot after 30 seconds, and say clearly that it is a bot.
- Rematch needs both players to press it.
- Widen the rating range slowly while someone waits.

Protect new players: match their first five fights against bots or other new players.

## Training and solo content

A heavy bag that counts combos, a mitt drill that calls punches, and a sparring bot with settings. The bot is also the best test tool you have: give it a jab only mode, a feint heavy mode and a random mode.

## Spectators

Waiting players should watch. Put seats around the ring, show names and ratings on a screen, and allow cheering with emotes. Keep spectators outside an invisible wall, and never let anything they do affect the fight.

## Server size

A gym of 10 to 20 with two to four rings keeps matches and an audience. A queue-only game can use small servers per match, with a larger lobby place.

## Performance traps

- Updating health bars by firing a remote every frame. Attributes on change are enough.
- A crowd of animated characters. Use still models and move only a few.
- Ragdoll knockouts that leave parts colliding with the next round.

## Controls

| Action | Keyboard and mouse | Touch | Gamepad |
| --- | --- | --- | --- |
| Jab | Left click | Big right button | X |
| Heavy | Right click | Button above | Y |
| Feint | Cancel key while winding | Tap heavy again | B |
| Guard | Hold F | Hold left of jab | Left trigger |
| Slip | Q with a direction | Swipe | A with stick |

Lock the camera onto the opponent by default so movement means closer, farther and circle.

## Accessibility

Tells need a pose and a sound, not only a glow. Offer a slower practice speed, reduced shake, and larger buttons. Hold-to-guard should have a toggle option.

## First three updates

1. Week 1: tune jab and heavy from match data, add knockdown animations.
2. Week 3: a third and fourth style plus a training drill.
3. Week 6: ranked seasons with a cosmetic reward and a soft rating reset.

## Checklist

- [ ] Each basic choice has an answer.
- [ ] Ranked fights use equal stats.
- [ ] A leaver gets a loss and the other player a win.
- [ ] A match starts within 30 seconds, even on a quiet day.
- [ ] Results explain what decided the fight.
- [ ] Fighters, gloves and ring carry no real brand or real person's likeness.
