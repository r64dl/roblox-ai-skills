# Hand movement games: deeper design

## Screen controls

Most players will not have a headset, so give them arms too. Map input to the same idea of anchoring and pushing.

| Device | Hands | Grab | Look |
| --- | --- | --- | --- |
| Mouse | Cursor aims the reach point | Left and right buttons are the two hands | Right drag or shift lock |
| Touch | Tap and drag on each half | Hold to grip, flick to launch | Two finger or side drag |
| Gamepad | Right stick aims | Triggers are the hands | Right stick when not gripping |

A simple screen version: when a hand button is held, raycast from the camera to a climbable surface within arm length, and on release add velocity opposite to the drag. Keep the top speed the same as VR so lobbies stay fair, and measure who wins.

## Tuning as data

```luau
export type Surface = "rough" | "smooth" | "bouncy"

export type Feel = { grip: number, launch: number }

local SURFACES: { [string]: Feel } = {
	rough = { grip = 1, launch = 1 },
	smooth = { grip = 0.4, launch = 0.9 },
	bouncy = { grip = 1, launch = 1.3 },
}

local function feelOf(name: unknown): Feel
	if name == "smooth" or name == "bouncy" then
		return SURFACES[name :: string]
	end
	return SURFACES.rough
end

return { feelOf = feelOf }
```

Read the surface name from an attribute on the part. Smooth surfaces where hands slide and bouncy ones that fling make routes interesting without new rules.

## Showing other players

The character you see should match what that player does. Built in avatar gestures move the arms of VR avatars for others. A custom ape rig needs its hand positions sent several times a second over an `UnreliableRemoteEvent`, clamped on the server to arm length, then smoothed on each client. Long custom arms should not collide with other players.

## Arenas

Design loops with at least two ways around, one high and one low. Each arena needs a place where a skilled chaser can cut the corner and a place where a skilled runner can lose them. Avoid dead ends except as a deliberate risk with treasure. Keep ledges thick so hands do not pass through at speed.

## Modes

- Tag, with infection for larger groups.
- Monster facility: a computer creature that hears landing noise, while players hide or gather.
- Loot run: a carried item occupies one hand, so climbing gets harder. That one rule makes strong choices.
- Races and climbs with checkpoints and ghost times (`roblox-leaderboards`).

## Progression

Fur colors, patterns and hats from play time, round wins and hidden spots. Show off on a mirror near spawn. Avoid power upgrades; skill is the progression.

## Server size and social play

Six to twelve keeps chases readable. Voice and gestures drive these games, and they attract young players, so plan moderation: rely on platform voice settings, add block and report panels in the world, let private server owners remove guests and keep emotes clean (`roblox-moderation-bans`).

## Performance

- Standalone headsets draw the scene twice. Keep draw calls and transparency low.
- Turn on instance streaming for big maps.
- Do movement work on render or simulation events, not on waits.
- Keep raycasts and overlap checks few per frame.

## Comfort while being thrown

Self caused motion is easier to take than motion done to you. Bounce pads, monster grabs and moving platforms should be rare, short and announced. When a player is caught, fade the view, move them and fade back instead of swinging the camera. After a respawn, drop all anchors and zero the velocity so the first frame does not launch them.

Test edge cases with a real headset: a hand that starts inside a wall, tracking that drops for a second, a controller put down on a table and a player who physically walks away from where the game thinks they stand. Each of these can create a huge push in one frame, so clamp the velocity and ignore hand jumps that are larger than an arm could move.

## Accessibility

A teleport or assisted movement option in casual servers, seated mode with a height adjust button, vignette left on, turning in steps and captions for monster sounds. Remind players to clear space around them.

## First three updates

1. Week 1: movement fixes from headset and screen testers.
2. Week 3: a second arena and infection mode.
3. Week 6: a climbing challenge with times.

## Checklist for a designer

- [ ] Movement alone is fun for five minutes.
- [ ] Screen players can climb the same walls.
- [ ] Nothing moves the camera on its own.
- [ ] Tags are decided by the server.
- [ ] The animal and art are your own.
