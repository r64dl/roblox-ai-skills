---
name: roblox-roleplay-hangout
description: Build a hangout or voice chat place with cozy gathering spots, private rooms with owner controls, shared activities and strong safety tools. Use for chill spots, lounges, voice games or social towns.
license: MIT
metadata:
  category: games-media-social
---

# Hangouts and social places

People stay for other people. The map's job is to give strangers an easy reason to sit near each other, and to give everyone a quick way out when a conversation turns bad.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Activities, voice and moderation are in `references/design.md`.

For towns with families, jobs and houses, see `roblox-town-roleplay`. This skill covers places built around talking.

## Core loop

1. Arrive where others can be seen and heard.
2. Drift to a spot: fire, couch, stage, game table.
3. Do something small that starts talk: a question card, a duet, a silly prompt.
4. Make it personal with an outfit, a seat or a room.
5. Meet again because the place is comfortable and predictable.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Cozy lounge | Quiet company | Seats, sound and light |
| Voice game | Laughing at each other | Turn order and mute controls |
| Social town | Acting out daily life | Props and homes |
| Room hosting | Having your own corner | Owner tools |
| Stage and audience | Performing | Queue and cheers |

## Build order

1. One small warm space that feels full with six people.
2. Seats in circles that face each other.
3. One shared activity.
4. Safety: rooms with removal, block respect, report instructions.
5. Outfit and emotes (`roblox-avatar-appearance`, `roblox-dance-emotes`).
6. Voice support with a complete text alternative.

Do not build dating mechanics, matchmaking by looks or private rooms sold as a way to be alone with strangers. Keep the place suitable for all ages and read `roblox-content-policy`. Bedrooms, bathrooms and similar scenes attract misuse, so leave them out of public social places.

## The key system

A room a player can claim gives them control without giving them power over the whole server. The server decides who is inside the room's area, who may stay, and moves only those the owner is allowed to remove.

```luau
-- ServerScriptService/Rooms.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

-- workspace.Rooms: models with an anchored "Area" box and an "Exit" part outside it
local rooms = workspace:WaitForChild("Rooms")
local remote = Instance.new("RemoteEvent")
remote.Name = "Room"
remote.Parent = ReplicatedStorage

type Claim = { owner: Player, removed: { [number]: boolean } }
local claims: { [Model]: Claim } = {}
local lastAction: { [Player]: number } = {}

local function insideArea(room: Model, player: Player): boolean
	local area = room:FindFirstChild("Area")
	local character = player.Character
	if not area or not area:IsA("BasePart") or not character then
		return false
	end
	local offset = area.CFrame:PointToObjectSpace(character:GetPivot().Position)
	local half = area.Size / 2
	return math.abs(offset.X) <= half.X and math.abs(offset.Y) <= half.Y and math.abs(offset.Z) <= half.Z
end

local function eject(room: Model, player: Player)
	local exit = room:FindFirstChild("Exit")
	local character = player.Character
	if exit and exit:IsA("BasePart") and character then
		local humanoid = character:FindFirstChildOfClass("Humanoid")
		if humanoid then
			humanoid.Sit = false
		end
		character:PivotTo(exit.CFrame + Vector3.new(0, 3, 0))
	end
end

local function ownedRoom(player: Player): Model?
	for room, claim in claims do
		if claim.owner == player then
			return room
		end
	end
	return nil
end

local function release(room: Model)
	claims[room] = nil
	room:SetAttribute("OwnerId", nil)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, target: unknown)
	local now = os.clock()
	if now - (lastAction[player] or 0) < 0.5 or typeof(target) ~= "Instance" then
		return
	end
	lastAction[player] = now

	if action == "Claim" and target:IsA("Model") and target.Parent == rooms then
		if not claims[target] and not ownedRoom(player) and insideArea(target, player) then
			claims[target] = { owner = player, removed = {} }
			target:SetAttribute("OwnerId", player.UserId)
		end
	elseif action == "Remove" and target:IsA("Player") and target ~= player then
		local room = ownedRoom(player)
		if room and insideArea(room, target) then
			claims[room].removed[target.UserId] = true
			eject(room, target)
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	local room = ownedRoom(player)
	if room then
		release(room)
	end
	lastAction[player] = nil
end)

while true do
	task.wait(0.5)
	for room, claim in claims do
		for _, player in Players:GetPlayers() do
			if claim.removed[player.UserId] and insideArea(room, player) then
				eject(room, player)
			end
		end
	end
end
```

The removal list is keyed by user id, so rejoining does not clear it while the claim lasts.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Server size | 15 to 30 |
| Seats | 1.5 per player, in groups of 4 to 8 |
| Gathering spots | 4 to 6 |
| Walk between spots | Under 15 s |
| Room actions cooldown | 0.5 s |
| Activity round | 1 to 3 minutes |

## Map and interface

- Spawn beside the busiest spot.
- Use warm light, soft sound and low walls so people can see groups before joining.
- Keep buttons few: emote, sit, activity, safety.
- Put a Safety button one tap away with mute, leave room and how to report.

## Money

Cosmetic items sell here: outfits, seats or props for your room, radios with approved music, titles and room themes. `references/games.md` lists seen prices. Never sell the ability to bother others, to see private things or to stay in a room against its owner.

## Common mistakes

- A huge map where nobody finds anybody.
- Player-entered audio or image ids.
- Signs or bios shown without filtering.
- Voice as the only way to play.
- Room owners who can trap or fling people.

## Test before launch

- Claim, leave, rejoin and claim again.
- Remove a seated player.
- Try to remove someone outside your room.
- Join with voice off and take part in every activity.
- Watch six strangers: does anyone talk within two minutes?

## Related skills

`roblox-social-features`, `roblox-chat`, `roblox-moderation-bans`, `roblox-content-policy`, `roblox-text-filtering`, `roblox-audio`

## Official docs

- [Voice chat](https://create.roblox.com/docs/chat/voice-chat)
- [In-experience text chat](https://create.roblox.com/docs/chat/in-experience-text-chat)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
