# Superheroes: deeper design

## Power data

A power is a verb. Write the verb first, then the numbers.

```luau
export type Power = {
	id: string,
	verb: "Lift" | "Fly" | "Freeze" | "Shield" | "Dash" | "Heal",
	cost: number,
	cooldown: number,
	range: number,
	solves: { string },
}

local function canSolve(power: Power, problem: string): boolean
	return table.find(power.solves, problem) ~= nil
end

return { canSolve = canSolve }
```

Give each city problem at least two powers that solve it, so no hero is locked out and teams still feel useful together.

| Problem | Solved by |
| --- | --- |
| Fire | Freeze, or lifting a water tank |
| Falling sign | Lift, or a shield over people |
| Trapped civilian | Lift debris, or dash in and carry |
| Runaway tram | Push from the front, or freeze the rails |
| Rogue machine | Any attack, with a weak point |

## Original heroes

Start from a theme you like, such as weather, gardening or clockwork. Give a silhouette, two colors, one movement style and one signature pose. A gardener who grows vine bridges is memorable and yours.

## Flight

Flight is movement the player's device controls, so make it smooth locally with a `LinearVelocity` constraint and check it on the server.

- Spend energy while rising or boosting, not while gliding, so landing is a choice.
- Compare distance moved over half a second with the allowed top speed and pull back large violations.
- Block flight indoors and in duel areas with zones.
- Tilt the body with speed and widen the field of view slightly. These two cues sell speed.

## City events

Run one director on the server. It picks an event near players but not on top of them, avoids repeating the last two, scales by the number of players and gives credit to everyone who helped.

| Size | Heroes | Reward |
| --- | --- | --- |
| Small call | 1 | Renown, a few times a minute |
| District event | 2 to 4 | Renown and a suit token |
| City threat | Whole server | A badge and a cosmetic |

Civilians should be simple models that wait, cheer and walk away. Never show them hurt. A failed rescue can be a comic tumble and a retry.

## Progression

Renown unlocks power slots, then variants of powers. Variants should trade: a longer freeze with a narrower cone. Add suit parts, trails and a base locker. Save only ids.

## Hero against hero

If you allow fights, keep them opt in with arenas or a visible flag. Each power needs a counter and a limit on how long it can hold someone. A second grab on the same player within a few seconds should fail.

## Social play

Team-up moves reward standing together: one lifts, one freezes. A shared headquarters shows other players' suits. Roleplay servers with secret identities need filtered name input and report tools (`roblox-text-filtering`).

## Performance traps

- Debris from every event left forever. Reset events by cloning fresh models.
- Server-side tweens for flight trails and auras.
- Unanchored city props everywhere. Keep them anchored until an event releases them.

## The first five minutes

Start the player already holding a power, on a rooftop, with something glowing nearby to use it on. Offer a choice between three starter heroes with very different movement, and let them switch freely for the first session. A first rescue that cannot fail teaches the event arrow and the reward. Save the choice, the unlocks and the suit colors, and nothing about where loose city props ended up.

## Controls

| Action | Keyboard and mouse | Touch | Gamepad |
| --- | --- | --- | --- |
| Power | Click or 1 to 4 | Four buttons | Triggers and bumpers |
| Flight | Double jump, camera steers | Fly button, stick steers | Double A |
| Grab | Aim and click | Tap the object | Right trigger |

Highlight the object that will be grabbed before the press. It matters most on phones.

## Accessibility

Events have a sound and an arrow, not color only. Offer reduced flashes, less shake and a steady camera for flight, which can make some players dizzy.

## Content

Comic-book action without blood suits the widest audience. See `roblox-content-policy`.

## First three updates

1. Week 1: tune energy and fix places where flight gets stuck.
2. Week 3: one new power that solves existing problems in a new way.
3. Week 6: a city threat with a new district.

## Checklist

- [ ] The first power is fun with no objective.
- [ ] A new player helps in an event within two minutes.
- [ ] Every event can be done by one hero or many.
- [ ] No hero, name or logo is borrowed.
- [ ] Held objects are always released.
