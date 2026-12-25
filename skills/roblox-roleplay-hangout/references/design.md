# Hangouts: deeper design

## Activities that start talk

| Activity | Players | Why it works |
| --- | --- | --- |
| Question cards | 2 to 8 | Gives shy people a line |
| Copy the sound | 2 to 10 | Laughing is shared, scores are light |
| Draw and guess | 3 to 8 | Works without voice |
| Campfire story, one line each | 3 to 8 | Turns make room for everyone |
| Duet or karaoke | 1 to 2 and audience | Creates listeners |

Write your own questions. Keep them away from age, location, school, contact details and relationships. A card such as favorite breakfast is safe; where do you live is not.

## A turn circle

Turn order is the piece every activity reuses. Seats give you the list.

```luau
export type Circle = { seats: { Seat }, turn: number }

local Players = game:GetService("Players")

local function playerIn(seat: Seat): Player?
	local occupant = seat.Occupant
	local model = occupant and occupant.Parent
	return if model and model:IsA("Model") then Players:GetPlayerFromCharacter(model) else nil
end

local function nextTurn(circle: Circle): Player?
	for step = 1, #circle.seats do
		local index = (circle.turn + step - 1) % #circle.seats + 1
		local player = playerIn(circle.seats[index])
		if player then
			circle.turn = index
			return player
		end
	end
	return nil
end

return nextTurn
```

Start a turn timer of 20 to 30 seconds, let the player pass, and end the turn at once if they stand or leave.

## Voice

Voice is available only to some players and depends on their account and your game settings. Check the current requirements in the docs before promising it. Design every activity so text and emotes work too. Spatial voice rewards small separate spots with soft distance, so place groups far enough apart that they do not talk over each other. Show how to mute a person.

## Safety and moderation

- Use the standard chat so filtering and blocking already work.
- Filter anything else players type, such as room names, for those who read it.
- Do not log or show private data, and do not build friend-finding by personal facts.
- Give room owners remove, not ban, and give your trusted moderators server removal through permission checks on the server.
- Offer a short reason list when someone reports inside your own systems, and tell players to use the Roblox report tool for abuse.
- Set your content maturity answers honestly, especially if voice or user creation is central.

## Making it theirs

Room themes, placeable cushions and lamps from a fixed catalog (`roblox-placement-system`), saved layouts, titles earned by hosting activities. Avoid ranking popularity. Reward showing up and joining activities.

## Seats and space

Seats shape conversation more than any menu. Circles of four to six work best, benches in a line work for watching a stage, and a few single seats at the edge let a shy visitor listen without joining. Leave walking room behind each seat so nobody has to climb over others. If seats fill up, let players place a temporary cushion from a small fixed stock near their spot, removed when they stand.

## Room rules

Decide and show what a room owner controls: music from your approved list, lights, decorations and who must leave. Decide what they never control: chat, another player's avatar or the world outside. Release the claim when the owner has been outside for a couple of minutes, so empty rooms do not stay locked. Keep every room visible through windows or open walls, which discourages misuse and makes moderation easier.

## Server size and performance

Keep servers small enough to feel like a place, not a crowd. Music runs per spot with rolloff. Fires and fairy lights are client effects with few real lights. Test memory with a full server of detailed avatars.

## Controls and accessibility

One tap to sit and stand, a big emote button, radial menu on gamepad. Add captions for scripted audio, a text path for every voice activity, adjustable volume per category and readable chat contrast.

## What to measure

Count how many new players sit within two minutes, how many take a turn in an activity and how many return during the next week. A spot nobody uses is usually too far from spawn, too dark or facing a wall. Move it before building another one.

## First three updates

1. Seat and lighting fixes, plus two more card sets.
2. A new gathering spot with its own activity.
3. Room decorating and a weekly open mic with a queue.

## Checklist

- [ ] No mechanic depends on voice.
- [ ] No prompt asks for personal information.
- [ ] Owners can remove, and nobody can trap.
- [ ] Every custom text passes filtering.
- [ ] A new player finds a group within a minute.
