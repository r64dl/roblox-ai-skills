# Fame careers: deeper design

## Career data

Keep a career as a few numbers and a list of milestones. Looks and names are separate so you can rework one without touching the other.

```luau
export type Career = {
	version: number,
	stage: "audition" | "trainee" | "debuted",
	skills: { dance: number, voice: number, charm: number },
	fans: number,
	energy: number,
	songs: { [string]: { plays: number, best: number } },
	nameIndex: { number },
}

export type Venue = { name: string, fansNeeded: number, beats: number, spacing: number, payout: number }

local VENUES: { Venue } = {
	{ name = "Street corner", fansNeeded = 0, beats = 16, spacing = 0.8, payout = 1 },
	{ name = "School hall", fansNeeded = 200, beats = 20, spacing = 0.75, payout = 1.6 },
	{ name = "City theater", fansNeeded = 1200, beats = 28, spacing = 0.65, payout = 2.5 },
	{ name = "Arena", fansNeeded = 8000, beats = 40, spacing = 0.6, payout = 4 },
}

local function bestVenue(fans: number): Venue
	local chosen = VENUES[1]
	for _, venue in VENUES do
		if fans >= venue.fansNeeded then
			chosen = venue
		end
	end
	return chosen
end

return bestVenue
```

A stage name built from two word lists, stored as `nameIndex`, needs no filtering and looks good on posters.

## Training that is worth playing

| Skill | Small game | Effect on stage |
| --- | --- | --- |
| Dance | Repeat a pose pattern | Wider timing windows |
| Voice | Hold and release to follow a pitch line | More fans per good beat |
| Charm | Pick the right wave, wink or bow for the crowd | Bonus at song end |

Skills should help but never replace playing. A trained player with sloppy timing should lose to a fresh player with clean timing on the same stage.

Energy can limit how much training counts each day. If you use it, let players keep performing for fun at zero energy.

## Group performances

A group of players shares one routine with different poses on each part. Score each player separately, then add a bonus for how many were on beat together. Do not punish the whole group for one new member. Let players choose who joins, with a clear leave button. Build the routine once on the server and send the same start time to all members.

## Audience and applause

Fill seats with simple client-side figures. Their reaction follows the live score: still, bouncing, lights up. Real players in the audience can send cheers, rate limited on the server, which add atmosphere rather than currency so friends cannot farm each other.

## The creator variant

A video or music tycoon replaces arrows with choices: topic, sound and effort. Each upload earns over time and fades, so the player keeps making more. Show why a video did well, such as a trending topic on a board that changes each in-game day. Hidden random success feels unfair.

## Content plan

- 6 original songs at launch, each 45 to 90 seconds for shows.
- 4 venues, 3 teachers with distinct voices and lines (`roblox-dialogue`).
- 40 outfit pieces earned by venues and goals.
- A story beat at each venue: a first poster, a first fan letter written by you, a tour bus.

## Progression

Fans are permanent. A weekly chart resets so new players can appear. After the arena, offer a second career path or a comeback with a new concept, which keeps cosmetics and grants a badge.

## Teachers and story

Give three teachers clear, kind personalities: one who counts beats, one who talks about feeling and one who jokes. Their feedback should name the thing to fix, using the run data: early presses, late presses or one pose that keeps failing. That turns a percentage into a lesson.

## Server, safety and performance

Twenty to thirty players fills an audience. Fan interaction should be public and simple. Do not build private messaging, gifting that pressures players, or ranking of players' looks. Stage lights and confetti run on the client. Cap moving lights and offer a reduced flashing setting.

## Controls and accessibility

- Touch: four large pose buttons, two per thumb.
- Gamepad: face buttons match the four poses.
- Keyboard: D, F, J, K with rebinding.
- Offer an assist mode with slower beats, shapes as well as colors on arrows, and a visual metronome.

## First three updates

1. Week 1: timing calibration setting and two songs.
2. Week 3: groups of up to five and a dorm to decorate.
3. Week 6: a scheduled talent show with audience voting by category.

## Checklist

- [ ] Every name, song and outfit is original or licensed.
- [ ] The server scores all beats.
- [ ] A first-time player reaches a stage in minutes.
- [ ] Typed text is filtered for each viewer.
- [ ] Losing a show still gives some fans and a tip.
