---
name: roblox-movie-animation-makers
description: Build an in-game movie or animation maker with actors, keyframes, a timeline, playback, safe captions and sharing. Use for video editors, meme animation places or director games.
license: MIT
metadata:
  category: games-media-social
---

# Movie and animation makers

The player arrives with a joke or a story in their head. Your job is to get it on screen before they give up. A first clip in two minutes matters more than a hundred tools.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data format, playback, sharing and moderation are in `references/design.md`.

Ship your own characters, sets, sounds and dances. Do not offer libraries built from shows, films or other people's memes and music. See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Core loop

1. Pick a set and place actors.
2. Pose or choose an action, and set a moment on the timeline.
3. Add a camera move, a line of text and a sound.
4. Press play, laugh, fix.
5. Show it to the server, then watch what others made.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Full editor | Making anything | Undo, timeline, saving |
| Template scenes | Starring in a ready bit | A great template list |
| Clip recorder | Performing live | Recording limits and replay |
| Watch together | A shared theater | Queue and moderation |
| Studio tycoon | Running a film company | Choices that change results |

## Build order

1. One actor, two keyframes, play button.
2. Server-owned project data with limits.
3. Camera keyframes (`roblox-camera`) and captions.
4. Save slots (`roblox-datastores`).
5. A theater that plays one project for everyone.
6. Sharing with report and block tools before any public gallery.

## The key system

The server holds the project. The client asks to add or change a keyframe, and the server enforces actor counts, time range, stage bounds and a rate limit. Playback is then a pure function of the data.

```luau
-- ServerScriptService/Scenes.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Key = { time: number, cframe: CFrame }
type Project = { actors: { { Key } } }

local MAX_ACTORS, MAX_KEYS, MAX_SECONDS = 6, 60, 60
local STAGE_RADIUS, RATE = 60, 0.1

local remote = Instance.new("RemoteFunction")
remote.Name = "Scene"
remote.Parent = ReplicatedStorage

local projects: { [Player]: Project } = {}
local lastEdit: { [Player]: number } = {}

local function setKey(keys: { Key }, time: number, cframe: CFrame): boolean
	for _, key in keys do
		if math.abs(key.time - time) < 0.05 then
			key.cframe = cframe
			return true
		end
	end
	if #keys >= MAX_KEYS then
		return false
	end
	table.insert(keys, { time = time, cframe = cframe })
	table.sort(keys, function(a, b)
		return a.time < b.time
	end)
	return true
end

remote.OnServerInvoke = function(player: Player, action: unknown, actor: unknown, time: unknown, cframe: unknown): unknown
	local now = os.clock()
	if now - (lastEdit[player] or 0) < RATE then
		return false
	end
	lastEdit[player] = now

	local project = projects[player]
	if not project then
		project = { actors = {} }
		projects[player] = project
	end

	if action == "AddActor" then
		if #project.actors >= MAX_ACTORS then
			return false
		end
		table.insert(project.actors, {})
		return #project.actors
	elseif action == "Get" then
		return project
	end

	if typeof(actor) ~= "number" or typeof(time) ~= "number" or time ~= time then
		return false
	end
	local keys = project.actors[actor]
	if not keys or time < 0 or time > MAX_SECONDS then
		return false
	end
	if action == "SetKey" and typeof(cframe) == "CFrame" then
		local offset = cframe.Position.Magnitude -- positions are relative to the stage origin
		if offset ~= offset or offset > STAGE_RADIUS then
			return false
		end
		local look = cframe.LookVector
		if look ~= look then
			return false
		end
		return setKey(keys, math.round(time * 10) / 10, cframe:Orthonormalize())
	elseif action == "ClearKeys" then
		table.clear(keys)
		return true
	end
	return false
end

Players.PlayerRemoving:Connect(function(player)
	projects[player] = nil
	lastEdit[player] = nil
end)
```

Store transforms relative to a stage origin so a saved scene plays on any stage copy. The playback function is in `references/design.md`.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Time to first playable clip | Under 2 minutes |
| Actors per scene | 6 |
| Keyframes per actor | 60 |
| Clip length | 15 to 60 s |
| Time grid | 0.1 s |
| Save slots, free | 3 to 5 |
| Caption length | 80 characters |

## Map and interface

- A lobby of theaters and empty stages, one stage per creator.
- The timeline sits at the bottom, actor list at one side, a large Play button.
- Offer templates first and a blank stage second.
- On phones use big keyframe markers and a zoom on the timeline.

## Money

Passes seen here sell more actors, longer films, extra animation packs, green screen, watermark removal, director mode and prop packs. Charge for breadth, not for the ability to finish and save a clip. If a viewer reward or tip is offered, follow Roblox purchase rules and keep likes unbuyable.

## Common mistakes

- No undo.
- Captions shown to others without filtering.
- A public gallery with no report button.
- Saving whole instances instead of small data.
- Twenty buttons on screen for a first-time user.

## Test before launch

- Send keys with huge times, far positions and nonsense values.
- Save at the limit, rejoin and load.
- Play a scene while its creator leaves.
- Build a clip on a phone from start to share.

## Related skills

`roblox-camera`, `roblox-cutscenes`, `roblox-animation`, `roblox-cframe-math`, `roblox-text-filtering`, `roblox-moderation-bans`, `roblox-datastores`

## Official docs

- [Using animations](https://create.roblox.com/docs/animation/using)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores)
