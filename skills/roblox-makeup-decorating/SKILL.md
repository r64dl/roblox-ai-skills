---
name: roblox-makeup-decorating
description: Build makeup, nail, cake, lunch box or room decorating contests with a layered paint canvas, server-checked strokes, undo, themes, judging and client commissions. Use for creative styling and decorate games.
license: MIT
metadata:
  category: games-roleplay
---

# Makeup and decorating contests

These games give a blank thing and a theme, then let a player make it theirs. The pleasure is touch: color appearing under a finger, a frosting swirl, a lamp snapping into place.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Tools, scoring and placement are in `references/design.md`.

## Core loop

1. Receive a theme or a client wish.
2. Paint, place or arrange within a time limit.
3. Reveal with a turn of the camera.
4. Get rated by players or checked against the wish.
5. Earn coins and unlock colors, tools or pieces.

The first stroke should happen within ten seconds of joining.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Face or nail studio | Fine detail | Brush feel, skin tones |
| Cake or bento | Small cute objects | Stamps and textures |
| Room contest | Arranging a space | Placement and recolor |
| Client jobs | Solving a wish | Clear requests, reactions |
| Duel copy | Matching a picture | Fair accuracy score |

## Build order

1. One canvas, three colors, undo. Is painting nice with a mouse and a thumb?
2. Replicate finished work to others.
3. Themes, reveal and rating.
4. Layers, stamps and more shades.
5. Saved unlocks and a gallery (`roblox-player-data`).
6. Client jobs or a shop.

## The key system

The client draws instantly, then sends the finished stroke as points on a square from 0 to 1. The server checks shape, palette, size and budget before keeping it, so no one can flood the server or draw off the canvas.

```luau
-- ServerScriptService/Canvas.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Stroke = { layer: number, color: number, size: number, points: { Vector2 } }

local PALETTE_SIZE, LAYERS = 24, 4
local MAX_STROKES, MAX_POINTS = 150, 40

local remote = Instance.new("RemoteEvent")
remote.Name = "Canvas"
remote.Parent = ReplicatedStorage

local art: { [Player]: { Stroke } } = {}
local budget: { [Player]: { tokens: number, at: number } } = {}

local function allow(player: Player): boolean
	local now = os.clock()
	local bucket: { tokens: number, at: number } = budget[player] or { tokens = 10, at = now }
	bucket.tokens = math.min(bucket.tokens + (now - bucket.at) * 5, 10)
	bucket.at = now
	budget[player] = bucket
	if bucket.tokens < 1 then
		return false
	end
	bucket.tokens -= 1
	return true
end

local function whole(value: unknown, high: number): number?
	if typeof(value) == "number" and value % 1 == 0 and value >= 1 and value <= high then
		return value
	end
	return nil
end

local function readPoints(raw: unknown): { Vector2 }?
	if typeof(raw) ~= "table" then
		return nil
	end
	local list = raw :: { unknown }
	local count = #list
	if count < 1 or count > MAX_POINTS then
		return nil
	end
	local points: { Vector2 } = {}
	for index = 1, count do
		local point = list[index]
		if typeof(point) ~= "Vector2" or point ~= point then
			return nil
		end
		if point.X < 0 or point.X > 1 or point.Y < 0 or point.Y > 1 then
			return nil
		end
		points[index] = point
	end
	return points
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, data: unknown)
	if not player:GetAttribute("CanPaint") or not allow(player) then
		return
	end
	local strokes = art[player] or {}
	art[player] = strokes
	if action == "Undo" then
		table.remove(strokes)
	elseif action == "Stroke" and typeof(data) == "table" and #strokes < MAX_STROKES then
		local input = data :: { [string]: unknown }
		local layer = whole(input.layer, LAYERS)
		local color = whole(input.color, PALETTE_SIZE)
		local size = whole(input.size, 10)
		local points = readPoints(input.points)
		if layer and color and size and points then
			table.insert(strokes, { layer = layer, color = color, size = size, points = points })
		end
	end
end)

local reveal = Instance.new("BindableEvent")
reveal.Name = "Reveal"
reveal.Parent = script
reveal.Event:Connect(function(player: Player)
	player:SetAttribute("CanPaint", false)
	remote:FireAllClients("Show", player, art[player] or {})
end)

Players.PlayerRemoving:Connect(function(player)
	art[player], budget[player] = nil, nil
end)
```

Your round script sets `CanPaint`, clears old art and fires `Reveal`. Clients rebuild the picture by drawing layers in order, then strokes in order. For smooth painting on a mesh, look at `EditableImage` and read its current limits and permissions first (`roblox-editable-assets`).

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Creation time | 3 to 5 minutes |
| Free colors | 24, including a wide range of skin tones |
| Brush sizes | 5 |
| Strokes per work | 150 |
| First unlock | After 1 round |

## Map and interface

- Put the canvas in the middle and tools along the edges, leaving room for a thumb.
- Always offer undo and clear.
- Reveal works as large as possible, one at a time, with names shown after rating.

## Money

Listed games sell extra layers, more closet or item slots, color pickers, themed decor sets, double coins and VIP. Keep a full basic palette and every skin tone free. Selling undo or layers needed to finish a theme feels unfair.

## Common mistakes

- Sending a remote for every mouse movement.
- Accepting free text stamps with no filter.
- A theme judged only by who bought the most items.
- Few skin tones, or a single face shape.
- Stamps that copy cartoon characters or brands.

## Test before launch

- Send 1,000 points, a point at 2, a string color and 100 strokes at once.
- Undo with nothing drawn.
- Paint on a phone with the palette open.
- Reveal a full 150 stroke work to a full server.

## Related skills

`roblox-editable-assets`, `roblox-placement-system`, `roblox-ui-layout`, `roblox-dress-up`, `roblox-round-system`, `roblox-content-policy`

## Official docs

- [EditableImage](https://create.roblox.com/docs/reference/engine/classes/EditableImage)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
