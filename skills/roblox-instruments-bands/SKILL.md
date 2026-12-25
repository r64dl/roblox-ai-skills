---
name: roblox-instruments-bands
description: Build playable instruments, band stages and orchestras with seats, live note relay between players, pitch from samples, sheet guides, conducting and audience features. Use for piano halls, band simulators, marching bands and karaoke rooms.
license: MIT
metadata:
  category: games-media-social
---

# Instruments, bands and orchestras

People come to perform and to be heard. The instrument must answer instantly, a friend across the stage must hear something close to what you played, and someone should be able to sit down and listen.

`references/games.md` lists real games with links, prices and thumbnail notes. `references/design.md` covers instrument data, sheets, ensemble timing, moderation, controls and updates.

Sound and songs have owners. Record or license your own samples, and only offer songs you have permission to include.

## Core loop

1. Walk up to an instrument and sit or equip it.
2. Play freely, or follow a guided song.
3. Others join with other instruments.
4. Perform for an audience.
5. Get applause, save a recording of the notes, learn a harder piece.
6. Unlock finishes, stages and effects.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Piano hall | Real playing and showing off | Response and range |
| Band | Each friend has a part | Ensemble timing |
| Orchestra or marching band | Belonging to something big | Guidance and conducting |
| Music career | Growing from street to stage | Goals between songs |
| Karaoke | Singing along with friends | Licensed tracks and queue |

## Build order

1. One instrument that sounds good to the player pressing keys.
2. Relay notes so others hear it in the right place.
3. Seats and a second instrument.
4. A guided mode with highlighted notes.
5. A stage, curtain and audience actions.
6. Saved favorites (`roblox-player-data`), more instruments.

## The key system

Play your own note at once on your device. Send only the note number to the server, which checks that you hold that instrument, limits the rate and passes it to players close enough to hear. Audio stays on clients.

```luau
-- ServerScriptService/Instruments.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local CollectionService = game:GetService("CollectionService")

type Seat = { instrument: BasePart, tokens: number, refilledAt: number }

local LOW, HIGH, RATE, BURST, HEARING, CLAIM_RANGE = 36, 96, 20, 12, 120, 8

local remote = Instance.new("RemoteEvent")
remote.Name = "Note"
remote.Parent = ReplicatedStorage

local seats: { [Player]: Seat } = {}

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function leave(player: Player)
	local seat = seats[player]
	if seat then
		seats[player] = nil
		if seat.instrument:GetAttribute("Player") == player.UserId then
			seat.instrument:SetAttribute("Player", nil)
		end
	end
end

local function claim(player: Player, instrument: BasePart)
	local root = rootOf(player)
	if not root or not CollectionService:HasTag(instrument, "Instrument") then
		return
	end
	if instrument:GetAttribute("Player") or (instrument.Position - root.Position).Magnitude > CLAIM_RANGE then
		return
	end
	leave(player)
	instrument:SetAttribute("Player", player.UserId)
	seats[player] = { instrument = instrument, tokens = BURST, refilledAt = os.clock() }
end

local function relay(player: Player, note: number, down: boolean)
	local seat = seats[player]
	local root = rootOf(player)
	if not seat or not root or note % 1 ~= 0 or note < LOW or note > HIGH then
		return
	end
	local instrument = seat.instrument
	if not instrument:IsDescendantOf(workspace) or (instrument.Position - root.Position).Magnitude > CLAIM_RANGE then
		leave(player)
		return
	end
	if down then
		local now = os.clock()
		seat.tokens = math.min(BURST, seat.tokens + (now - seat.refilledAt) * RATE)
		seat.refilledAt = now
		if seat.tokens < 1 then
			return
		end
		seat.tokens -= 1
	end
	for _, listener in Players:GetPlayers() do
		local ear = rootOf(listener)
		if listener ~= player and ear and (ear.Position - instrument.Position).Magnitude <= HEARING then
			remote:FireClient(listener, instrument, note, down, player.UserId)
		end
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown, down: unknown)
	if action == "Claim" and typeof(value) == "Instance" and value:IsA("BasePart") then
		claim(player, value)
	elseif action == "Leave" then
		leave(player)
	elseif action == "Play" and typeof(value) == "number" and value == value and typeof(down) == "boolean" then
		relay(player, value, down)
	end
end)

Players.PlayerAdded:Connect(function(player)
	player.CharacterRemoving:Connect(function()
		leave(player)
	end)
end)
Players.PlayerRemoving:Connect(leave)
```

Note releases are not rate limited, so a held note can always stop. Limit how often the whole remote is processed as well (`roblox-secure-remotes`). On each client, keep one `Sound` per recorded sample, clone it for each note and set `PlaybackSpeed` to `2 ^ ((note - sampleNote) / 12)`. Record a sample every few notes so none is stretched far. Fade on release instead of stopping sharply, and give each listener a mute option per performer.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Samples per instrument | One every 3 to 6 semitones |
| Note rate limit | 20 per second with a burst of 12 |
| Hearing range | 120 studs |
| Voices at once per client | Cap at about 32, drop the oldest |
| Guided first song | 20 to 30 seconds |
| Server size | 20 to 40 |

## Map and interface

- Separate practice rooms from the main stage so sounds do not fight.
- The keyboard overlay must be large, labeled and closable.
- Seats for listeners facing the stage.
- Show who is playing what above each instrument.

## Money

Games checked here sell song packs, note and hand effects, extra instruments, entrance effects, novelty chairs, uniforms, saved song slots, autoplay helpers and free camera. Sell flair and convenience. If autoplay exists, mark it so listeners know, and keep it away from any reward.

## Common mistakes

- Waiting for the server before the player hears their own note.
- Sending audio or whole sheets every frame.
- One sample pitched across the whole keyboard.
- Loud throwables and sound spam that drown performers.
- A guide that assumes a keyboard.

## Test before launch

- Spam notes, send notes without a seat and out of range.
- Die, leave and unseat while holding a chord.
- Play two instruments together on two devices with delay.
- Fill a room and count active sounds.

## Related skills

`roblox-audio`, `roblox-input`, `roblox-secure-remotes`, `roblox-social-features`, `roblox-text-filtering`, `roblox-ui-design`

## Official docs

- [Audio assets](https://create.roblox.com/docs/audio/assets)
- [Audio objects](https://create.roblox.com/docs/audio/objects)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
