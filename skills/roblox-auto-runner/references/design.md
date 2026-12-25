# Auto runners and rhythm dash: deeper design

## Level data on a beat grid

Author levels in beats, not studs. Then changing the speed or song keeps every obstacle on the music.

```luau
export type Kind = "spike" | "block" | "pad" | "orb" | "gravity" | "end"
export type Item = { beat: number, kind: Kind, height: number? }
export type Level = { name: string, bpm: number, speed: number, offset: number, items: { Item } }

local function studsAt(level: Level, beat: number): number
	return (level.offset + beat * 60 / level.bpm) * level.speed
end

local FirstSteps: Level = {
	name = "FirstSteps",
	bpm = 120,
	speed = 30,
	offset = 0.2,
	items = {
		{ beat = 4, kind = "spike" },
		{ beat = 6, kind = "spike" },
		{ beat = 8, kind = "block", height = 4 },
		{ beat = 64, kind = "end" },
	},
}

return { level = FirstSteps, studsAt = studsAt }
```

`offset` is the silence before the first beat of your audio file. Measure it once per song.

## The client runner

Drive the character from the same clock as the server's run, and set forward position from time, not from accumulated frame steps. A small jump function with your own gravity keeps the arc identical on every device.

```luau
export type Body = { y: number, velocity: number, grounded: boolean }

local GRAVITY, JUMP = 150, 38

local function advance(body: Body, dt: number, wantsJump: boolean, floor: number)
	if wantsJump and body.grounded then
		body.velocity, body.grounded = JUMP, false
	end
	body.velocity -= GRAVITY * dt
	body.y += body.velocity * dt
	if body.y <= floor then
		body.y, body.velocity, body.grounded = floor, 0, true
	end
end

return advance
```

Step this at a fixed 1/120 second inside your render loop, carrying leftover time to the next frame. Then write the result to the character: set the root part's `CFrame` from elapsed time and `body.y`, and zero its velocity so physics does not fight you. Keep the root unanchored, because the server only receives movement from parts the client owns and simulates. An anchored part moved on the client stays where it was for everyone else.

## Lane runner variant

Three lanes, four actions: left, right, jump, slide. Build the track from chunks of equal length. Tag each chunk with its entry and exit lanes that are free, and only chain chunks where they match. That one rule removes impossible combinations. Recycle old chunks instead of creating new ones, and move the world origin back to zero in very long endless runs to avoid jitter far from the center.

## Practice mode

Let players place a marker and restart from it. Practice runs never count for clears. It turns a wall into a set of small problems, and it is the best teaching tool this genre has.

## Difficulty and content

| Tier | Actions per second | New idea |
| --- | --- | --- |
| Easy | 0.5 to 1 | Jumps and blocks |
| Normal | 1 to 1.5 | Jump pads |
| Hard | 1.5 to 2.5 | Air orbs, speed changes |
| Expert | 2.5 and up | Flying or gravity sections |

Introduce a mechanic in a safe spot, repeat it, then combine it. Ship four levels at launch and one new level every week or two.

## Player-made levels

Require the creator to clear a level before publishing it. Filter level names and any text through Roblox text filtering, store levels as item lists with a hard cap on item count, and give players a report button. Never run code from level data. Saving shared levels needs data store budget planning (`roblox-datastores`).

## Server size and social play

Twelve to twenty players, each in their own run. Show others as faded shapes without collision, or hide them entirely. A side-by-side race every few minutes gives strangers a reason to compare.

## Performance

- Build only the part of the level near the camera, and pool obstacles.
- Do hit detection on the client with simple box overlaps from the item list, not `Touched`.
- Preload the song and effects before the countdown.
- Avoid large transparent layers, which cost the most on phones.

## Touch, gamepad and access

Tap anywhere to jump; holding repeats. On gamepad use the bottom face button, with the same buffer. Offer reduced flashing, a high-contrast hazard mode, a setting to stop background pulsing and a visual beat bar so players without sound can still keep time. Add an audio delay slider, because wireless headphones arrive late.

## First three updates

1. Fix the sections where most attempts end far above the level average.
2. Add practice markers, a calibration screen and one level.
3. Add weekly race boards with verified runs only.

## Checklist

- [ ] Retry takes less than a second.
- [ ] The first jump is on a clear beat.
- [ ] Jumps behave the same at 30 and 240 frames per second.
- [ ] Every chunk pairing is passable.
- [ ] All music is licensed for your use.
