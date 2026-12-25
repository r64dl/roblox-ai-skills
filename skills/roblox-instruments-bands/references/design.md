# Instruments and bands: deeper design

## Instrument data

```luau
export type Sample = { note: number, soundId: string }
export type Instrument = { id: string, low: number, high: number, sustain: boolean, samples: { Sample } }

local function nearest(instrument: Instrument, note: number): (Sample?, number)
	local best: Sample? = nil
	local distance = math.huge
	for _, sample in instrument.samples do
		local gap = math.abs(sample.note - note)
		if gap < distance then
			best, distance = sample, gap
		end
	end
	local speed = if best then 2 ^ ((note - best.note) / 12) else 1
	return best, speed
end

return { nearest = nearest }
```

Plucked and struck instruments decay alone. Bowed and blown ones need a looped middle section and a fade on release. Drums are separate one-shot sounds with no pitching.

## Playing together

Notes from others arrive late, so two players cannot lock in perfectly by ear. Three remedies:

- **Shared song clock**: the leader picks a piece, everyone gets a start time from `workspace:GetServerTimeNow()` and follows the same highlighted notes. Each hears the backing on time and their own part instantly.
- **Scheduled relay**: stamp each note with the server time and have listeners play it a fixed 0.25 s later. Spacing stays even instead of jittery.
- **Conductor**: one player sets tempo with taps, and the guide follows the taps.

Start with the second, because it improves free play too.

## Sheets and guides

Store a sheet as a list of beat, note and length. Show falling bars or highlighted keys. A wait mode that pauses until the right key is pressed helps beginners most. Offer loop, restart and slow. Let players write and save private sheets, and filter any title they share.

## Parts for an ensemble

Arrange each song with easy and full parts. A triangle part with four hits lets a brand new player join an orchestra and matter. Show empty chairs and what part each plays. Fill missing parts with quiet computer playback that steps aside when a person sits down.

## Performance and audience

Curtain, spotlight and a program board. Audience buttons: applaud, cheer, hold up a light. A tip button must follow Roblox rules for purchases, so read `roblox-developer-products` first.

## Karaoke

Use only licensed backing tracks. Highlight lyrics from timestamps, run a fair queue with a skip vote, and keep voice features to what the platform provides. Lyrics and song names typed by players must be filtered.

## Moderation

A music space attracts noise. Give everyone per-player mute, a volume slider for performers and effects separately, limits on throwables and a way to report. Room owners can lock instruments to friends. Melodies can be used to imitate offensive content, so keep reporting easy.

## Progression

Count notes played in guided songs, not idle mashing. Unlock finishes, effects, stage themes and harder pieces. Daily featured song. Do not reward autoplay.

## Server size

Halls work at 20 to 40 with several stages spaced beyond hearing range. Small private rooms suit practice.

## The first visit

A newcomer may know no music at all. Put one glowing instrument near spawn with a four-note tune that plays in wait mode, so the first press is right and the second follows. Then point to the stage where others are playing and show how to join a part. Keep the free play keyboard one button away for people who already know what they want. Remember the last instrument they chose, so a returning player can sit down and play at once.

## Performance traps

- Never destroying cloned sounds. Remove each when it ends.
- Preloading every instrument at join. Load on claim and nearby.
- Note particles from every player at full rate.
- A key overlay rebuilt on each press.

## Controls

| Device | Playing |
| --- | --- |
| Keyboard | Two rows as two octaves, shift for sharps |
| Touch | Scrollable keys with multi-touch, or big chord pads |
| Gamepad | Scale degrees on face buttons, triggers change octave |

A chord or scale mode where no note sounds wrong makes phones and gamepads enjoyable.

## Accessibility

Highlight keys with a shape and number as well as color. Offer a visual pulse for the beat, note names, larger keys and a left-handed layout.

## First three updates

1. Week 1: fix stuck notes and mix loud instruments.
2. Week 3: one new instrument and five easy songs.
3. Week 6: ensemble mode with a conductor.

## Checklist

- [ ] Your own note sounds the moment you press.
- [ ] Stopping, dying or leaving silences held notes.
- [ ] A beginner can play a tune in the first two minutes.
- [ ] Every sample and song has a recorded permission.
- [ ] Listeners can mute anyone.
