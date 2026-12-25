---
name: roblox-concert-event
description: Build a live concert, award show or brand event with a show timeline synced for every viewer, crowd energy, replays and safe hosting. Use for virtual tours, festivals or seasonal events.
license: MIT
metadata:
  category: games-media-social
---

# Concerts and events

An event is a shared moment with a start time. Everyone should see the drop, the lights and the confetti together, including the person who joined late or lags.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Cue sheets, hosting tools and capacity are in `references/design.md`.

Use your own performers and music, or get written permission. A tour or brand theme without a license can be removed. See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Core loop

1. Arrive early, see a countdown, find a spot.
2. Explore a pre-show area: photo wall, small game, free glow item.
3. The show runs in acts, each with a visible change to the world.
4. The crowd affects something: cheer meter, vote, final encore.
5. Leave with a keepsake such as a badge, and learn when the next show is.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Repeating show | Never missing it | Schedule and replay |
| One-time live event | Being there | Capacity and rehearsal |
| Player-hosted venue | Running the stage | Host panel and permissions |
| Play-along concert | Making the music | Latency handling |
| Award or voting hub | Having a say | Fair, simple votes |

## Build order

1. A stage, one song and five cues driven by the clock.
2. Late join: enter at the two minute mark and see the right state.
3. Countdown, schedule board and repeat loop.
4. Cheer meter and keepsake badge (`roblox-badges`).
5. Host controls, then camera shots and effects (`roblox-cinematic-vfx`).
6. A full rehearsal with a filled server.

## The key system

The server owns one number: when the show started. Clients work out where they are from the shared server clock and run their own effects. The server also owns crowd energy, so a few spammers cannot fill it.

```luau
-- ServerScriptService/Show.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SHOW_LENGTH, GAP = 240, 120
local ENCORE_AT = 210
local CHEER_EVERY = 1.0 -- one counted cheer per player per second

local state = Instance.new("Folder")
state.Name = "ShowState"
state:SetAttribute("StartsAt", workspace:GetServerTimeNow() + GAP)
state:SetAttribute("Energy", 0)
state:SetAttribute("Encore", false)
state.Parent = ReplicatedStorage

local cheer = Instance.new("RemoteEvent")
cheer.Name = "Cheer"
cheer.Parent = ReplicatedStorage

local lastCheer: { [Player]: number } = {}
local cheers = 0

local function showTime(): number
	return workspace:GetServerTimeNow() - (state:GetAttribute("StartsAt") :: number)
end

cheer.OnServerEvent:Connect(function(player: Player)
	local t = showTime()
	if t < 0 or t > SHOW_LENGTH then
		return
	end
	local now = os.clock()
	if now - (lastCheer[player] or 0) < CHEER_EVERY then
		return
	end
	lastCheer[player] = now
	cheers += 1
end)

Players.PlayerRemoving:Connect(function(player)
	lastCheer[player] = nil
end)

local function goal(): number
	-- half of the crowd cheering through 60 seconds fills the meter
	return math.max(1, #Players:GetPlayers()) * 30
end

local encoreDecided = false
while true do
	task.wait(0.5)
	local t = showTime()
	if t >= 0 and t <= SHOW_LENGTH then
		local energy = math.clamp(cheers / goal(), 0, 1)
		-- never let the bar fall when more people join
		state:SetAttribute("Energy", math.max(energy, state:GetAttribute("Energy") :: number))
		if t >= ENCORE_AT and not encoreDecided then
			encoreDecided = true
			state:SetAttribute("Encore", (state:GetAttribute("Energy") :: number) >= 1)
		end
	elseif t > SHOW_LENGTH + 10 then
		cheers = 0
		encoreDecided = false
		table.clear(lastCheer)
		state:SetAttribute("Energy", 0)
		state:SetAttribute("Encore", false)
		state:SetAttribute("StartsAt", workspace:GetServerTimeNow() + GAP)
	end
end
```

Clients read `StartsAt`, set the song position to the elapsed time and run every cue whose time has passed. The cue runner is in `references/design.md`.

For one show across all servers, set `StartsAt` from a fixed Unix timestamp in shared config instead of the server's start, since each server boots at a different moment.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Show length | 6 to 12 minutes; 4 for a repeating hangout |
| Countdown | 2 to 5 minutes, with things to do |
| New visual idea | Every 20 to 40 s |
| Interactive moment | One per act |
| Repeat | Every 30 or 60 minutes on the clock |
| Viewers per server | 30 to 60, tested on phones |

## Map and interface

- Spawn behind the crowd facing the stage, with no walls in the way.
- Show the start time in the player's local time and as a countdown.
- A small schedule, a cheer button, a camera toggle and a hide-interface button are enough.
- Keep a barrier and audience height limits so tall avatars or emotes do not block others, or offer a toggle to hide nearby players.

## Money

Passes seen in this type sell hosting controls, lyrics display, walk speed, emotes and hairstyles, plus effect or cheer boosts in play-along games. Sell glow items, seats with a nicer view that do not ruin others', and replays of extras. Keep the show itself free. Never imply a purchase meets or messages a real performer.

## Common mistakes

- Effects fired once by remote, so late joiners see a dark stage.
- A live date with no replay for other time zones.
- No rehearsal at full capacity.
- Strobing lights with no warning or setting.
- Giving hosting tools to anyone who buys them on public servers without the power to remove them.
- Unlicensed music.

## Test before launch

- Join at every act, and during the gap.
- Run the show twice in a row and check nothing piles up.
- A low-end phone at the biggest effect.
- Cheer spam from one client changes nothing extra.
- Mute all sound and confirm the event still makes sense.

## Related skills

`roblox-cinematic-vfx`, `roblox-audio`, `roblox-live-ops`, `roblox-cross-server-messaging`, `roblox-badges`, `roblox-notifications`, `roblox-performance`

## Official docs

- [Experience events](https://create.roblox.com/docs/production/promotion/experience-events)
- [Liveops planning](https://create.roblox.com/docs/production/game-design/liveops-planning)
- [Audio assets](https://create.roblox.com/docs/audio/assets)
