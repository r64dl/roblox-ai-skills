# One hunter against survivors: deeper design

## Roles as data

```luau
export type Ability = { id: string, cooldown: number, duration: number }

export type Hunter = {
	id: string,
	walkSpeed: number,
	reach: number,
	reveal: Ability,
	power: Ability,
}

export type Survivor = { id: string, ability: Ability }

local function ready(lastUsed: number, ability: Ability, now: number): boolean
	return now - lastUsed >= ability.cooldown
end

return { ready = ready }
```

The server keeps the last use time of every ability. The client shows the countdown but does not own it.

## Picking the hunter

Random choice feels unfair when someone plays hunter twice and another never does. Keep a number per player that rises each round they survive as a non-hunter, and pick with those numbers as weights. Reset it after their turn. Let players opt out. If you sell extra chance, apply it as a small bonus and state the exact effect.

## Balance levers

| Problem | Lever |
| --- | --- |
| Hunter always wins | Shorter repairs, more loops, longer swing cooldown |
| Survivors always win | Fewer exits, progress that slowly drains when left, a reveal pulse |
| Early quits after a down | Faster rescues, self-recovery once per round |
| Hunter camps | Rescue gets faster while the hunter stays close |
| Survivors hide forever | Objectives required, hunter senses grow with time |

Change one lever at a time and compare win rates by player count. A map that is fair with five survivors may be hopeless with three, so scale objective count with the starting team.

## Ability design

Good survivor abilities buy time or information: a short dash, a decoy sound, a heal, a view of the hunter through one wall. Good hunter abilities find or cut off: footprints, a blocked window, a thrown item with a visible wind-up. Every ability needs a tell, so the other side can react. Avoid stuns longer than two seconds.

## Maps

Sketch each map as rooms and links before building. Mark:

- Objective spots, more than are needed, with a random pick each round.
- Loop areas, spread so no objective is perfectly safe.
- Hiding places that the hunter can open.
- Exits far apart.
- One landmark per wing so callouts make sense.

Start with two maps. Players learn a map quickly, and learned maps make better chases than many shallow ones.

## Computer hunter variant

With an AI hunter, use clear states: patrol, investigate a noise, chase, search the last seen spot. Make it forget after a few seconds without sight. Telegraph the state through sound so players can learn it (`roblox-enemy-ai`, `roblox-npc-pathfinding`).

## Progression

Pay for useful acts: repair share, rescues, chase time survived, downs as hunter. A small reward for just playing keeps new players. Unlock characters through play, with cosmetics on top. Daily challenges should ask for teamwork more than wins.

## Server size and social play

Servers of 6 to 12 give one match with a few spectators. Larger lobbies can queue into separate match places. Proximity or team voice can add fear but check the platform's current voice rules, and give a ping wheel for players without it. Make reporting easy, and never let the eliminated feed positions to the living in text.

## Performance

- Dark maps still cost lights. Use few shadow casting lights.
- Play breathing, heartbeat and music on each client from distance, not from server sounds.
- Clean up every effect and connection between rounds (`roblox-events-cleanup`).

## The end of a round

The last minute should feel different. When the exit opens, change the music, light the doors and give the hunter one clear tool for the finale, such as a short reveal. A lone last survivor needs another way out, for example a hidden hatch, or the round ends as a formality. Show a result screen with what each person did, so a survivor who was caught early but finished two repairs still feels useful.

## Touch and gamepad

Hunter: one large attack button and one ability button, both clear of the camera drag area. Survivor: sprint toggle, interact hold, ability. On gamepad, attack on the right trigger, interact on X, ping on the right bumper.

## Accessibility

Captions or direction icons for hunter sounds, an option to reduce shake and flashing, readable states without red and green alone, and a toggle instead of hold for repairs.

## First three updates

1. Week 1: balance from win rates, close map exploits and hiding spots inside walls.
2. Week 3: one hunter with a new kind of pressure.
3. Week 6: a map, a survivor and a seasonal cosmetic set.

## Checklist for a designer

- [ ] A chase can last 30 seconds with good play.
- [ ] Both sides win often enough to want another round.
- [ ] Nothing sold decides a chase.
- [ ] Every ability has a warning.
- [ ] A downed player still has a choice to make.
