---
name: roblox-drawing-coloring
description: Build drawing, copying, color-by-number and color-matching games with a server-owned canvas, fair accuracy scoring, safe sharing and duels. Use for copy the picture, draw from memory, flag painting or coloring books.
license: MIT
metadata:
  category: games-party
---

# Drawing, copying and coloring

Anyone can color a square, and everyone likes to compare. These games pair a small creative act with an instant, visible judgment: a percentage, a vote or a finished picture.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Pictures, color mixing, voting and controls are in `references/design.md`.

## Core loop

1. Show the target or the prompt.
2. Paint under a gentle clock.
3. Reveal both canvases side by side.
4. Score or vote, with the difference highlighted.
5. Win a brush, a frame or a gallery spot.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Copy duel | Beating a rival | Scoring people agree with |
| Memory drawing | Surprising yourself | Study and hide timing |
| Color mixing | A good eye | Mixer feel |
| Color by number | Calm completion | Big libraries and saving |
| Prompt and vote | Laughing at each other | Moderation |

Draw your own target pictures. Do not use brand logos, characters or memes that belong to others ([IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)).

## Safety comes first

Free drawing lets a player draw anything and show it to strangers. Prefer a small grid, a fixed palette, a clear target and automatic scoring. If you show free drawings to others, add reporting, hide reported art at once, keep it within the current match and read `roblox-content-policy`.

## Build order

1. A 16 by 16 grid, eight colors, one target.
2. Server scoring and the side-by-side reveal.
3. Tables for two with a clock (`roblox-round-system`).
4. Twenty pictures sorted by difficulty.
5. Saved streaks, unlocked brushes and a gallery (`roblox-player-data`).
6. Memory mode, then group voting.

## The key system

The server keeps each canvas as a list of palette numbers and accepts only small batches of paint. Because it holds the pixels itself, it can score them without trusting anyone.

```luau
-- ServerScriptService/Canvas.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Canvas = { cells: { number }, target: { number }, endsAt: number, tokens: number, refilled: number }

local SIZE, COLORS, BATCH, PER_SECOND = 16, 8, 32, 120
local BLANK = 1

local remote = Instance.new("RemoteEvent")
remote.Name = "Canvas"
remote.Parent = ReplicatedStorage

local canvases: { [Player]: Canvas } = {}

local function score(canvas: Canvas): number
	local painted, painting, backed, blankRight = 0, 0, 0, 0
	for i, want in canvas.target do
		local have = canvas.cells[i]
		if want ~= BLANK then
			painting += 1
			if have == want then
				painted += 1
			end
		else
			backed += 1
			if have == BLANK then
				blankRight += 1
			end
		end
	end
	-- Score the picture and the background apart, so an empty canvas earns nothing.
	local shape = painted / math.max(painting, 1)
	local clean = blankRight / math.max(backed, 1)
	return math.floor(shape * (0.7 + 0.3 * clean) * 1000) / 10
end

local function finish(player: Player)
	local canvas = canvases[player]
	if not canvas then
		return
	end
	canvases[player] = nil
	local result = score(canvas)
	player:SetAttribute("LastScore", result)
	remote:FireClient(player, "Result", result, canvas.target)
end

local function begin(player: Player, target: { number }, seconds: number)
	assert(#target == SIZE * SIZE, "wrong target size")
	local cells = table.create(SIZE * SIZE, BLANK)
	local now = os.clock()
	local canvas: Canvas = { cells = cells, target = target, endsAt = now + seconds, tokens = PER_SECOND, refilled = now }
	canvases[player] = canvas
	remote:FireClient(player, "Start", target, seconds)
	task.delay(seconds, function()
		if canvases[player] == canvas then
			finish(player)
		end
	end)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, list: unknown, color: unknown)
	local canvas = canvases[player]
	if not canvas or os.clock() > canvas.endsAt then
		return
	end
	if action == "Done" then
		finish(player)
		return
	end
	if action ~= "Paint" or typeof(list) ~= "table" or typeof(color) ~= "number" then
		return
	end
	if color ~= math.floor(color) or color < 1 or color > COLORS then
		return
	end
	local now = os.clock()
	canvas.tokens = math.min(canvas.tokens + (now - canvas.refilled) * PER_SECOND, SIZE * SIZE)
	canvas.refilled = now
	local cells = list :: { unknown }
	for i = 1, math.min(#cells, BATCH) do
		local index = cells[i]
		if canvas.tokens < 1 then
			return
		end
		if typeof(index) == "number" and index == math.floor(index) and index >= 1 and index <= SIZE * SIZE then
			canvas.cells[index] = color
			canvas.tokens -= 1
		end
	end
end)

local practice = table.create(SIZE * SIZE, BLANK)
for row = 4, 12 do
	for column = 4, 12 do
		practice[(row - 1) * SIZE + column] = 2
	end
end

Players.PlayerAdded:Connect(function(player)
	task.wait(5)
	if player.Parent == Players then
		begin(player, practice, 45)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	canvases[player] = nil
end)
```

The client necessarily sees the target in copy mode, so a script can paint it perfectly. Keep rewards modest, and for memory mode send the target only during the study time and ask the client to discard it.

## Starting numbers

Starting points to test.

| Thing | Start with |
| --- | --- |
| Grid | 16 by 16 for duels, 32 by 32 for calm play |
| Palette | 6 to 10 clearly different colors |
| Round | 45 to 90 s |
| Memory study time | 5 to 10 s |
| First picture | Three colors, beatable in 30 s |
| Pictures at launch | 40 or more |

## Map and interface

- The canvas fills most of the screen. The target sits beside it.
- Show each player's progress, not their pixels, until the reveal.
- A finished picture should be hung somewhere visible.

## Money

Listings sell fill tools, brushes, peeking, double wins, chairs, gestures and ink. See `references/games.md`. Tools that see the rival canvas or finish cells for you decide duels, so keep them for solo play.

## Common mistakes

- Sending one remote for every painted pixel.
- Scoring that rewards leaving the canvas empty.
- Colors that look alike on phones.
- Free art shown server-wide with no report button.
- Long waits for a slow opponent.

## Test before launch

- Paint with a finger on the smallest phone.
- Send huge lists, decimals and negative numbers.
- Leave mid-round. The rival must still finish.
- Check that people agree with the scores on ten pairs.

## Related skills

`roblox-round-system`, `roblox-ui-layout`, `roblox-secure-remotes`, `roblox-content-policy`, `roblox-player-data`, `roblox-editable-assets`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
