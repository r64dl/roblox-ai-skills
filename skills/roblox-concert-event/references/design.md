# Concerts and events: deeper design

## Cue sheet

Write the show as data. Each cue has a time, an action and, if it changes something lasting, a way to jump straight to the end result.

```luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

export type Cue = { at: number, run: (late: boolean) -> () }

local function start(cues: { Cue })
	local state = ReplicatedStorage:WaitForChild("ShowState")
	local nextIndex = 1
	local showStart = 0
	table.sort(cues, function(a, b)
		return a.at < b.at
	end)

	return RunService.RenderStepped:Connect(function()
		local startsAt = state:GetAttribute("StartsAt")
		if typeof(startsAt) ~= "number" then
			return
		end
		if startsAt ~= showStart then
			showStart = startsAt
			nextIndex = 1
		end
		local t = workspace:GetServerTimeNow() - startsAt
		while cues[nextIndex] and cues[nextIndex].at <= t do
			local cue = cues[nextIndex]
			nextIndex += 1
			cue.run(t - cue.at > 1) -- late means apply the state, skip the burst
		end
	end)
end

return start
```

A cue such as raising a platform snaps to the raised position when late. A confetti burst does nothing when late. Reset the stage when `StartsAt` changes.

Start music by setting the sound's `TimePosition` to the elapsed time, then check now and again and correct only if the drift is over about a quarter second. Constant correction stutters.

## Act plan

| Act | Time share | What changes | Crowd part |
| --- | --- | --- | --- |
| Opening | 15% | Blackout, one spotlight | Wave lights |
| Build | 25% | Stage pieces rise | Clap on beat |
| World shift | 30% | Sky, floor and weather change | Float or fly |
| Quiet song | 15% | Small lights everywhere | Pick a color |
| Finale | 15% | Everything returns, bigger | Encore vote |

The world shift is what people screenshot and talk about. Spend most of your art budget there.

## Hosting tools

For player-run shows, give roles: owner, host, performer, audience. The server checks the role on every cue request. Hosts trigger only listed effects with a cooldown, and cannot type on the big screen without filtering. The server owner or private server owner can remove a host. Never offer a free asset id box for audio or images, because it invites abuse.

## Voting and awards

One vote per account per category, saved in a data store, editable until close. Show nominees in random order per viewer so the first slot has no advantage. Do not show running totals if that would let a crowd pile on.

## Capacity and schedule

- Announce times with an experience event and in your community.
- For a live date, offer several showings across time zones.
- Each server runs its own copy. Use cross-server messaging only for announcements and totals.
- If demand is high, a lobby place can send groups to show servers with teleports. Handle teleport failure by retrying and explaining.

## Performance

- Effects, lasers and crowd figures are client-side.
- Turn on streaming only after checking that the stage stays loaded.
- Set a quality switch that halves particles and turns off dynamic shadows.
- Avoid hundreds of parts tweened each frame. Move one model, or use beams and textures.

## Rehearsal tool

Give yourself a developer-only command that sets `StartsAt` so the show is already at any chosen second. Checking the finale then takes seconds instead of a full run. Guard it with a user id list on the server, and remove the client button from the public build. While rehearsing, watch memory between two runs: effects, sounds and connections created by cues should return to the starting level after each reset. Keep a list of created objects and destroy them all when `StartsAt` changes.

## If something breaks on the day

Prepare a plain fallback. If the song fails to load, hold the countdown and show a message instead of running a silent show. Keep the next start time in one config value that you can change without publishing, and tell players in the game what changed. Close new joins to a show server only if you can send people somewhere useful.

## Controls and accessibility

All actions need one large button on touch and a face button on gamepad. Provide subtitles for spoken lines, a warning before flashing segments, a reduced flashing mode that swaps strobes for slow color fades, and a calm camera option that disables shakes.

## After the show

Grant the badge to anyone present for most of the runtime, measured on the server. Open a photo stage with the final set. Keep a replay running for a week, then rotate. Ask one question in a feedback board with fixed choices.

## First three updates

1. Fix what rehearsal and the first showing revealed, mostly loading and audio drift.
2. A second song and a seasonal stage skin.
3. Player-hosted slots on private servers.

## Checklist

- [ ] Rights cleared for music, names and images.
- [ ] A late joiner sees the correct stage.
- [ ] The next start time is visible at all times.
- [ ] Flashing has a warning and a setting.
- [ ] A full server rehearsal passed on phones.
