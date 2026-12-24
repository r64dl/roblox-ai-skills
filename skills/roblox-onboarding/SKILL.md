---
name: roblox-onboarding
description: Design the first five minutes so new players understand, win early and stay. Use when many players leave quickly or when building a tutorial.
license: MIT
metadata:
  category: design
---

# Onboarding

## Timeline

| Time | The player should |
| --- | --- |
| 0 to 10 s | Be in the world and moving. No menus or long intro |
| 10 to 30 s | Do the main action once and get a reward |
| 1 to 2 min | Buy or unlock the first thing |
| 3 to 5 min | Complete one full loop and see the next goal |
| End | Know why to return |

## Teach by doing

- One idea at a time, when it is needed. Say it in up to seven words, with an arrow or a beam.
- Let the level teach: a gap that needs a jump, a glowing thing to touch.
- Block nothing that the player already knows how to do. Always allow skipping.
- Show controls for the current input device.
- Starting currency should exactly afford the first upgrade.

```luau
-- Server: steps finish because of game events, never because of a client message
local STEPS = { "Collect", "Sell", "Upgrade" }
local HINTS: { [string]: string } = {
	Collect = "Touch 3 coins",
	Sell = "Follow the arrow to sell",
	Upgrade = "Buy a faster backpack",
}

local function start(player: Player, saved: number)
	player:SetAttribute("TutorialStep", saved)
	player:SetAttribute("TutorialHint", HINTS[STEPS[saved]])
end

local function report(player: Player, event: string)
	local step = player:GetAttribute("TutorialStep")
	if typeof(step) == "number" and STEPS[step] == event then
		start(player, step + 1) -- also save it, and log the funnel step
	end
end

print(report)
```

The client draws the hint, arrow and highlight from the attributes. Save the step, so a rejoin does not restart it.

## Loading

Replace the default screen from `ReplicatedFirst` if needed, but let players in as soon as the spawn area is ready. Preload only what is seen in the first minute, never the entire game.

## Finding the leak

Log each step as an onboarding funnel. Fix the largest drop first. Then watch five new people play without helping: where they stop, the game is unclear, not the player.

## Common mistakes

A wall of text, a group or like request on join, shop pop-ups in the first minute, spawning in an empty square with six paths, and stronger players attacking beginners.

## Related skills

`roblox-game-design`, `roblox-analytics`, `roblox-dialogue`

## Official docs

- [Onboarding](https://create.roblox.com/docs/production/game-design/onboarding)
- [Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)
- [Loading screens](https://create.roblox.com/docs/players/loading-screens)
