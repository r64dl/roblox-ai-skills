---
name: roblox-live-ops
description: Plan updates, events, seasons and content calendars, and run them safely on a live game. Use after launch or when players stop returning.
license: MIT
metadata:
  category: publishing
---

# Live ops

## Rhythm

| Every | Do |
| --- | --- |
| Week | One small addition on an existing system: an item, map or quest, plus fixes |
| 2 to 4 weeks | A limited event with its own goal and reward |
| 2 to 3 months | A large feature or season |

A pace you can keep matters more than size. Finish three updates before announcing the first.

## Timed events without a publish

```luau
type Event = { id: string, starts: number, ends: number } -- Unix seconds, UTC
local EVENTS: { Event } = {
	{ id = "WinterFestival", starts = 1798070400, ends = 1799280000 },
}

local function activeEvent(now: number): Event?
	for _, event in EVENTS do
		if now >= event.starts and now < event.ends then
			return event
		end
	end
	return nil
end

task.spawn(function()
	local previous: string? = nil
	while true do
		local event = activeEvent(os.time())
		local id = event and event.id
		if id ~= previous then
			previous = id
			workspace:SetAttribute("Event", id) -- systems react to this
			workspace:SetAttribute("EventEndsAt", event and event.ends)
		end
		task.wait(5)
	end
end)
```

Load the list from `ConfigService`, so dates can be changed live. Start hooks must also work in servers that begin in the middle of the event.

## Event recipe

One clear activity, a currency that expires, a small shop with one star reward an average player can reach in 60% of the time, and a visible change in the lobby. Convert leftover currency at the end.

## Before each update

- Feature switch for everything new, so it can be turned off without publishing.
- Test old saves.
- A changelog in plain words, and fresh thumbnails.
- Watch the numbers for an hour, then compare day 1 and day 7 after a week.

## After

Keep what raised retention, drop what did not, and write it down. Bring successful events back every year. Fix the top complaint before adding the next feature. Protect your own time: no launches before exams or holidays.

## Related skills

`roblox-configs-experiments`, `roblox-battle-pass`, `roblox-analytics`, `roblox-publishing`, `roblox-launch-campaign`, `roblox-notifications`

## Official docs

- [LiveOps essentials](https://create.roblox.com/docs/production/game-design/liveops-essentials)
- [LiveOps planning](https://create.roblox.com/docs/production/game-design/liveops-planning)
- [Content updates](https://create.roblox.com/docs/production/game-design/content-updates)
- [Experience events and updates](https://create.roblox.com/docs/production/promotion/experience-events)
