# Parkour and movement games: deeper design

## A move as data and a check

Give every move an entry test, a motion and an exit. Keep one active move at a time in a client state machine.

```luau
export type Move = "ground" | "air" | "slide" | "wallrun" | "vault" | "ledge"
export type Tuning = { minSpeed: number, duration: number, cooldown: number }

local TUNING: { [Move]: Tuning } = {
	ground = { minSpeed = 0, duration = 0, cooldown = 0 },
	air = { minSpeed = 0, duration = 0, cooldown = 0 },
	slide = { minSpeed = 18, duration = 0.8, cooldown = 0.4 },
	wallrun = { minSpeed = 18, duration = 1.2, cooldown = 0.2 },
	vault = { minSpeed = 10, duration = 0.35, cooldown = 0.1 },
	ledge = { minSpeed = 0, duration = 3, cooldown = 0.3 },
}

-- Returns the wall's normal when there is a runnable wall beside the root part.
local function findWall(root: BasePart, params: RaycastParams): Vector3?
	for _, side in { -1, 1 } do
		local hit = workspace:Raycast(root.Position, root.CFrame.RightVector * side * 3, params)
		if hit and math.abs(hit.Normal.Y) < 0.2 and hit.Instance:HasTag("Runnable") then
			return hit.Normal
		end
	end
	return nil
end

return { tuning = TUNING, findWall = findWall }
```

While wall running, move along the direction of travel projected onto the wall, pull gently toward it and reduce gravity. Do not allow the same wall twice without touching ground, or players will climb forever.

## Vault and ledge

Cast forward at knee height. If something is there, cast down from above and ahead of it. A top between 2 and 5 studs is a vault; higher but within reach is a ledge grab. Check there is room for the character on top before moving them.

## Momentum rules

- Keep horizontal speed through a move unless the move says otherwise.
- A landing from height costs speed; rolling in time keeps it.
- Sprint builds up, so a mistake has a price that is felt and short.

Write these as a few numbers in one module. You will change them for weeks.

## Route design

| Line | Who | Features |
| --- | --- | --- |
| Green | New players | Wide gaps of 8 studs, rails, no wall runs |
| Blue | Regulars | Wall runs and vault chains |
| Black | Experts | Tight landings and a risky shortcut |

All three share the finish. Seeing an expert take the short way is free advertising for practice.

## Tutorial line

Teach each move with geometry that only that move solves: a low pipe asks for a slide, a waist-high wall for a vault, a gap with a painted wall beside it for a wall run. Show the button once, in the world, at the moment it is needed. Let a failed attempt drop the player onto a ramp that returns them in three seconds, so practice feels free. Do not lock the city behind the tutorial; returning players and curious ones should be able to walk past it.

## Ghosts

Record position ten times a second on the client during a run and send it only when the server reports a new best. Validate on the server: check the count against the run time, cap the size and reject jumps that break the speed budget. Play ghosts locally by interpolating between samples (`roblox-datastores` for storage limits).

## Tag variant

Hunters need a small speed edge or a tool, never both. Check tags on the server with distance, and allow a few extra studs for delay. Give a caught runner a new job at once (see `roblox-tag-and-chase`).

## Progression

Unlock moves in the order the city needs them, within the first half hour. After that, unlock only looks. A rank based on route times matters more to players than a level number.

## Server size and social play

Ten to twenty on a city map. Turn off character collisions. Allow players to invite others to race any route and to watch a friend's run.

## Performance

Parkour cities are large. Use instance streaming with care: fast players outrun loading, so keep route floors in persistent models (`roblox-streaming`). Reuse building meshes, keep collision boxes simple and separate from visual detail, and limit raycasts to a few per frame.

## Touch, gamepad and access

Three buttons are enough: jump, slide, restart. Jump also vaults and grabs automatically. On touch, add auto sprint. Offer a field of view slider, a setting for camera tilt and head bob, and hold-or-toggle choices. First-person height can cause discomfort, so offer third person.

## First three updates

1. Tune detection using where runs fail most.
2. A new district with one new surface type.
3. Ghost racing and weekly routes.

## Checklist

- [ ] Every surface type behaves the same everywhere.
- [ ] A new player completes the tutorial line without text walls.
- [ ] Restart is one button.
- [ ] Boards accept only server-timed, ungeared runs.
- [ ] Camera effects can be turned off.
