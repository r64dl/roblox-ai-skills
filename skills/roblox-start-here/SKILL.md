---
name: roblox-start-here
description: Route a Roblox game request to the right skills and set the default engineering rules. Use at the start of any Roblox or Luau task, or when it is unclear which Roblox skill applies.
license: MIT
metadata:
  category: foundations
---

# Start here

Use this as the entry point, then load only the skills the task needs.

## Before writing code

1. Find out what already exists. Read the place's scripts, or the repo's `default.project.json`, before adding systems. Match the framework, naming and data library already in use.
2. Decide which machine owns each piece of state. Money, inventory, damage and progress belong to the server. Camera, input, UI and cosmetic effects belong to the client.
3. Name the smallest playable slice and build that first. A shop with one item that saves correctly beats ten items that do not.
4. Ask only about choices that change the game (genre, monetization, multiplayer scope). Choose technical defaults yourself and say what you chose.

## Default rules

- Start scripts with `--!strict` unless the codebase does otherwise.
- Get services with `game:GetService("Name")`, once, at the top of the file.
- Use `task.wait`, `task.spawn`, `task.delay`, `task.defer`. Never use `wait`, `spawn` or `delay`.
- Set every property before setting `Parent`. Do not use the second argument of `Instance.new`.
- Wrap every method ending in `Async` in `pcall`, and handle the failure rather than only printing it.
- Validate every argument a client sends.
- Disconnect or destroy whatever you create when its owner goes away.
- Never invent asset IDs, product IDs or API members. Leave a named constant to fill in, or look the member up.

## Pick skills by request

| The user wants | Load |
| --- | --- |
| Something saved between sessions | `roblox-player-data`, `roblox-datastores` |
| Client and server talking | `roblox-client-server`, `roblox-secure-remotes` |
| A menu, HUD or shop screen | `roblox-ui-layout`, `roblox-ui-animation`, `roblox-cross-platform` |
| Swords, guns or spells | `roblox-melee-combat`, `roblox-guns-hitscan`, `roblox-projectiles`, `roblox-abilities` |
| Enemies or NPCs | `roblox-npc-pathfinding`, `roblox-enemy-ai` |
| To sell something | `roblox-developer-products`, `roblox-game-passes`, `roblox-subscriptions` |
| A whole game, or help with an idea | `roblox-game-types`, which leads to a skill for each of 136 types of game |
| Similar games, prices or genre numbers | `roblox-game-finder`, `roblox-genre-benchmarks` |
| Less lag | `roblox-performance`, `roblox-memory-leaks`, `roblox-streaming` |
| More players | `roblox-game-design`, `roblox-onboarding`, `roblox-analytics`, `roblox-discovery` |
| To ship | `roblox-publishing`, `roblox-content-policy`, `roblox-testing` |
| An exact property or method | `roblox-engine-api` |

## Say where code goes

Every script you hand over needs three things: its type (`Script`, `LocalScript` or `ModuleScript`), its container (such as `ServerScriptService`), and any instances it expects to find. Code without a location is the most common reason a beginner reports that "it doesn't work".

## Related skills

`roblox-project-structure`, `roblox-secure-remotes`, `roblox-player-data`, `roblox-engine-api`

## Official docs

- [Scripting](https://create.roblox.com/docs/scripting)
- [Client-server runtime](https://create.roblox.com/docs/projects/client-server)
