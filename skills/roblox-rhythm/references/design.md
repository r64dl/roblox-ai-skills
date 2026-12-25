# Rhythm games: deeper design

## Chart format

Write charts in beats, convert to seconds once, and let a chart survive a tempo correction.

```luau
export type Note = { beat: number, lane: number, hold: number? }
export type Chart = { songId: string, bpm: number, offset: number, lanes: number, notes: { Note } }

export type TimedNote = { time: number, lane: number, release: number? }

local function timed(chart: Chart): { TimedNote }
	local secondsPerBeat = 60 / chart.bpm
	local out: { TimedNote } = {}
	for _, note in chart.notes do
		local time = chart.offset + note.beat * secondsPerBeat
		local release = if note.hold then time + note.hold * secondsPerBeat else nil
		table.insert(out, { time = time, lane = note.lane, release = release })
	end
	table.sort(out, function(a: TimedNote, b: TimedNote): boolean
		return a.time < b.time
	end)
	return out
end

return { timed = timed }
```

## Making a chart tool

Record taps while the song plays, snap them to quarter or eighth beats, then edit by hand. A tool that takes one evening to build saves weeks. Test each chart at half speed.

| Difficulty | Uses |
| --- | --- |
| Easy | Strong beats only, one lane at a time |
| Normal | Melody, a few pairs, short holds |
| Hard | Eighth notes, pairs and streams |
| Expert | Everything, but still something you can learn |

A good chart mirrors the music: repeated phrases get repeated patterns.

## Calibration

Offer two settings. Audio offset changes judgment: play a steady click, ask the player to tap twenty times, and use the middle value of the differences. Visual offset moves only the notes. Save both, and offer them again when a player changes device.

## Scoring and grades

Show accuracy as a percentage, the largest combo and a letter grade. Weight score so accuracy matters more than combo, or one late slip ruins a good run. A clear mark for a full combo gives a strong long-term goal.

## Holds and misses

A hold needs a press and a release. Judge the release loosely. Count a miss when a note passes the good window, and show it. Offer a no-fail option, since being thrown out of a favorite song feels harsh.

## Note battles

Both players get the same chart and the same start time. Each device judges its own notes, and the other player's score arrives a few times a second for the tug-of-war bar. Let spectators see both fields. Do not let sabotage effects cover notes in ranked play.

## Music and rights

Upload only audio you created or are licensed to use, or choose tracks from the Creator Store. Read the current audio upload rules in the docs before planning a song list, and keep a written record of each permission (`roblox-audio`). User-made charts need reporting and review, and any typed titles need filtering (`roblox-text-filtering`).

## Content plan and progression

Release two or three songs every week or two. Group them into packs by mood. Progression can unlock skins, stages and titles. Do not lock the songs a player needs to improve. A daily featured song with its own leaderboard brings people back.

## Social play

Lobbies of 20 to 30 with small stages, so others can watch a hard run. Emotes during results. A crew total for a weekly song is a gentle shared goal.

## Performance traps

- Creating a new frame for every note. Pool a small set and reuse them.
- Updating notes far off screen.
- Heavy 3D effects behind the field on phones.
- Loading every song at join. Preload only the chosen one before the countdown.

## Controls

| Device | Lanes |
| --- | --- |
| Keyboard | D F J K by default, fully rebindable |
| Touch | Large zones along the bottom, multi-touch |
| Gamepad | Directions on the left, face buttons on the right |

Use input events, not GUI button clicks, for lanes, and act on press. Test chords on each device.

## Accessibility

Lanes differ by position and shape, not only color. Offer note speed, background dim, reduced flashes and a warning for any flashing chart. A vibration or visual beat helps players who hear less.

## First three updates

1. Week 1: fix offsets and any chart players call unfair.
2. Week 3: a song pack and a practice mode with loop and slow speed.
3. Week 6: battles or weekly leaderboards.

## Checklist

- [ ] The first song starts within 30 seconds of joining.
- [ ] A calibrated player feels perfects as exact.
- [ ] Retry takes one press.
- [ ] Every track has a recorded permission.
- [ ] Scores are computed by the server.
