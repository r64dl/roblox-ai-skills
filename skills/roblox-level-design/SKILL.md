---
name: roblox-level-design
description: Lay out Roblox maps that guide players, suit the camera and work for the genre. Use when planning a map, or when players get lost, bored or camp one spot.
license: MIT
metadata:
  category: world
---

# Level design

## Process

1. State the job of the space: teach, fight, trade, explore, show off.
2. Draw a top-down sketch with spawn, goal and the path between.
3. Block it out with plain grey parts and play it. Fix distances and sightlines now.
4. Only then add art, starting with landmarks.

Default walk speed is 16 studs per second, so 160 studs is a 10-second walk. Keep the first interesting thing within 10 seconds of spawn.

## Guiding without signs

- **Landmark**: one tall shape visible from everywhere.
- **Light and color**: players walk toward bright, warm and moving things. Reserve one accent color for "you can use this".
- **Framing**: point doorways at the next goal.
- **Leading lines**: paths, fences, rivers, rows of lamps.
- **Loops**: routes that return to the hub beat dead ends.

## By type

| Map | Aim for |
| --- | --- |
| Lobby | Everything visible from spawn. Small enough to feel busy with 10 players |
| Arena | Three routes between any two areas, no spot covering all of them, several spawn points |
| Obby | One new idea per section: introduce, repeat, combine |
| Tycoon | Upgrades grow outward, so progress shows from afar |
| Open world | A point of interest every 15 to 20 seconds of travel |
| Horror | Narrow view, short sightlines, a safe room to release tension |

## Roblox specifics

- Low ceilings and tight corners push the camera into the character's back.
- Players will jump on everything. Decide whether roofs are allowed, and block or reward them.
- Many players are on phones, so jumps need generous margins. Default jump height is 7.2 studs. Keep required gaps under about 10 studs early on.
- Put a kill height below the map (`Workspace.FallenPartsDestroyHeight`), or a floor that returns players.
- Watch five new players without helping them. Fix the spot where they stop.

## Related skills

`roblox-building`, `roblox-game-design`, `roblox-lighting`, `roblox-hero-landmarks`, `roblox-art-direction`

## Official docs

- [Design games on Roblox](https://create.roblox.com/docs/production/game-design)
- [Design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox)
