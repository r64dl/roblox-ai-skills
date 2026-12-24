---
name: roblox-notifications
description: Bring players back with event reminders, update announcements and personal notifications, without spam. Use for returning players, RSVP prompts or notification text.
license: MIT
metadata:
  category: marketing
---

# Notifications

Three tools. Each one reaches only players who agreed to it:

| Tool | Reaches | Use for |
| --- | --- | --- |
| **Event** with Notify Me | People who pressed it | A date worth remembering |
| **Update announcement** | Opted-in players. 60 characters, once every 3 days | New content |
| **Experience notification** | One opted-in user of 13 or older. At most one a day | Something about **them** |

## What to send

A notification must be personal and lead to something to do now:

| Weak | Strong |
| --- | --- |
| Come back and play! | Your bakery oven is ready to upgrade |
| Big sale now | Sam just beat your time on Canyon Run |
| We miss you | 2 wins left for the weekly chest |

Not allowed: adverts dressed as news, false time pressure, promises of free things with a hidden condition, or anything that tricks someone into buying. Never lock play behind turning notifications on.

Roblox sends less to games whose messages people ignore. One a week that people open beats one a day.

## Ask at the right moment

After a win or when a timer starts: "Shall we tell you when it is ready?" Not on the first visit. This script offers a reminder for the next event, from a button the player presses:

```luau
--!strict
-- LocalScript under a TextButton
local SocialService = game:GetService("SocialService")
local button = script.Parent :: TextButton

local function nextEvent(): any?
	local ok, events = pcall(function()
		return SocialService:GetUpcomingExperienceEventsAsync()
	end)
	if not ok then
		return nil
	end
	for _, event in events do
		if not event.HasStarted then
			return event -- sorted, so this is the soonest
		end
	end
	return nil
end

local event = nextEvent()
button.Visible = event ~= nil and event.UserRsvpStatus ~= Enum.RsvpStatus.Going
if event then
	button.Text = `Remind me: {event.DisplayTitle}`
end

local busy = false
button.Activated:Connect(function()
	if busy or not event then
		return
	end
	busy = true
	local ok, status = pcall(function()
		return SocialService:PromptRsvpToEventAsync(event.Id)
	end)
	if ok and status == Enum.RsvpStatus.Going then
		button.Visible = false
	end
	busy = false
end)
```

## Sending personal notifications

- The game needs at least 100 visits and must not be under moderation.
- Create the text on Creator Hub, then call the Open Cloud notifications API from the server with a key in the secrets store. See `roblox-http-secrets` and `roblox-open-cloud-api`.
- You can schedule one for later, such as when a building is finished. Save its id, and **cancel** it if the player comes back earlier.
- Add launch data, so that the player lands at the right place.

## Event page

- A picture of its own, not the normal thumbnail.
- Title with the activity: "Lava Boss Weekend", not "Update 14".
- Publish it 1 to 2 weeks before. 1,000 reminders and a start within 7 days are needed for the trending events chart.
- Say in the game that it is coming: a poster, a countdown, a locked gate.

## Bring back people who left

1. Find why they left: end of content, a hard wall, or no friends.
2. Fix that.
3. Tell them the thing that changed, not "we miss you".
4. Greet them: what is new in three lines, a small gift, and an easy first goal. Do not punish the time away.

## Measure

Opens, joins, and how long they stayed. If many turn notifications off after a message, stop that message.

## Related skills

`roblox-live-ops`, `roblox-daily-rewards`, `roblox-launch-campaign`, `roblox-http-secrets`

## Official docs

- [Experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications)
- [Experience events and updates](https://create.roblox.com/docs/production/promotion/experience-events)
- [Deep links](https://create.roblox.com/docs/production/promotion/deeplinks)
