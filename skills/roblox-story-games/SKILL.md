---
name: roblox-story-games
description: Build chapter based story games with a server director, party objectives, group choices, cutscene beats, checkpoints and multiple endings. Use for co-op stories, mystery chapters and family adventure episodes.
license: MIT
metadata:
  category: games-puzzle-story
---

# Story games

A group walks into an ordinary place and something goes wrong. Players are not watching the story, they are doing it: carry the wood, hide, choose who to trust. A chapter is a chain of short jobs with surprises between them.

Invent your own villain, cast and places. Do not retell a film, show or another game; see the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Scene data, endings, content planning and controls are in `references/design.md`.

## Core loop

1. Gather a party and start the chapter.
2. A short scene sets up one clear job.
3. Do the job together.
4. Something changes: a scare, a joke, a choice.
5. Checkpoint, then the next beat.
6. A finale, an ending card and a reason to replay.

Change what players are doing every one to three minutes. A first chapter runs 15 to 25 minutes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Night of survival | Tension with friends | Pacing of calm and danger |
| Comedy errand | Silly characters | Writing and animation |
| Mystery chapters | Theories | Clues that pay off later |
| Family or school drama | Role and choice | Characters with wants |
| Chase and puzzle | Escaping one hunter | Fair routes and item puzzles |

## Build order

1. Write the chapter as a list of beats, one line each.
2. A director script that runs beats with gray rooms.
3. Checkpoints and late leavers handled.
4. Characters, dialogue and cameras (`roblox-dialogue`, `roblox-cutscenes`).
5. One choice that changes the finale.
6. Lobby, party teleport and badges for endings.

## The key system

One server director holds the chapter state. Each beat is a goal or a vote, and only the director advances. Scripts in the world report progress through a `BindableEvent`, so puzzles stay separate from the story.

```luau
-- ServerScriptService/Director.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Beat = { id: string, text: string, need: number?, choices: { string }?, next: { [string]: string } }

local BEATS: { [string]: Beat } = {
	wood = { id = "wood", text = "Bring firewood inside", need = 4, next = { done = "door" } },
	door = { id = "door", text = "Someone is knocking", choices = { "Open", "Hide" }, next = { Open = "guest", Hide = "attic" } },
	guest = { id = "guest", text = "Make the guest a meal", need = 3, next = { done = "finish" } },
	attic = { id = "attic", text = "Find the attic key", need = 1, next = { done = "finish" } },
}
local VOTE_TIME = 15

local remote = Instance.new("RemoteEvent")
remote.Name = "Story"
remote.Parent = ReplicatedStorage
local progress = Instance.new("BindableEvent")
progress.Name = "Progress" -- puzzle scripts call progress:Fire(beatId, amount)
progress.Parent = script

local current: Beat? = nil
local serial, done = 0, 0
local votes: { [Player]: string } = {}

local function enter(id: string)
	serial += 1
	done = 0
	table.clear(votes)
	current = BEATS[id]
	local beat = current
	if not beat then
		remote:FireAllClients("Ending", id)
		return
	end
	remote:FireAllClients("Beat", beat.id, beat.text, beat.need, beat.choices)
end

local function closeVote(at: number)
	local beat = current
	local choices = beat and beat.choices
	if not beat or not choices or serial ~= at then
		return
	end
	local tally: { [string]: number } = {}
	for _, choice in votes do
		tally[choice] = (tally[choice] or 0) + 1
	end
	local winner = choices[1] -- ties and silence take the first option
	for _, choice in choices do
		if (tally[choice] or 0) > (tally[winner] or 0) then
			winner = choice
		end
	end
	remote:FireAllClients("Chosen", winner)
	enter(beat.next[winner])
end

progress.Event:Connect(function(beatId: string, amount: number)
	local beat = current
	if not beat or beat.id ~= beatId or not beat.need then
		return
	end
	done = math.min(done + amount, beat.need)
	remote:FireAllClients("Count", done, beat.need)
	if done >= beat.need then
		enter(beat.next.done)
	end
end)

local function everyoneVoted(): boolean
	for _, player in Players:GetPlayers() do
		if not votes[player] then
			return false
		end
	end
	return next(votes) ~= nil
end

local voteTimer = 0
remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	local beat = current
	if action == "Sync" then
		if beat then
			remote:FireClient(player, "Beat", beat.id, beat.text, beat.need, beat.choices)
			remote:FireClient(player, "Count", done, beat.need)
		end
		return
	end
	local choices = beat and beat.choices
	if action ~= "Vote" or not beat or not choices or typeof(value) ~= "string" or not table.find(choices, value) then
		return
	end
	votes[player] = value
	local at = serial
	if voteTimer ~= at then
		voteTimer = at
		task.delay(VOTE_TIME, closeVote, at)
	end
	if everyoneVoted() then
		closeVote(at)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	votes[player] = nil
end)

task.delay(10, enter, "wood") -- in a real game, start when the party has loaded
```

This runs one story per server, which suits a reserved server per party. The vote timer starts with the first vote, so add a fallback if nobody taps at all. When the last voter leaves, close the vote from your leaving code.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Chapter length | 15 to 25 min |
| Beats per chapter | 8 to 12 |
| Unskippable scene | Under 15 s |
| Vote time | 15 s |
| Party size | 1 to 8 |
| First action after joining | Within 30 s |

## Map and interface

- One hub building that the story reshapes is cheaper than many maps.
- Always show the current job as one short line with a count.
- Mark targets softly after a player wanders for a while.
- Subtitles for every spoken line.

## Money

Passes seen on story games are classes or roles with a starting advantage, tools such as flashlights and medical kits, pets, emotes, chapter skips and extra lives. `references/games.md` lists real prices. Sell roles that add a different way to help, not ones that make others useless. Free players must reach every ending.

## Common mistakes

- Long talking while eight players jump around.
- One player able to do the whole chapter alone.
- A death that leaves someone watching for ten minutes.
- No checkpoint, so one disconnect ruins the night.
- A choice that changes nothing.

## Test before launch

- Finish with one player and with a full party.
- Leave during a vote, a scene and the finale.
- Join late and check the objective appears.
- Ask testers to retell the story. If they cannot, simplify.

## Related skills

`roblox-dialogue`, `roblox-cutscenes`, `roblox-teleport-matchmaking`, `roblox-round-system`, `roblox-enemy-ai`, `roblox-horror`, `roblox-content-policy`

## Official docs

- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
- [Teleport between places](https://create.roblox.com/docs/projects/teleport)
- [Bindable events](https://create.roblox.com/docs/scripting/events/bindable)
