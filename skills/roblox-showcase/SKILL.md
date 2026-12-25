---
name: roblox-showcase
description: Build a showcase or atmosphere world that people explore for its beauty, mood or craft, with viewpoints, secrets, photo tools and smooth performance. Use for scenic places, museums or walkthroughs.
license: MIT
metadata:
  category: games-media-social
---

# Showcases and atmosphere worlds

A showcase has no enemy and often no score. The reward is being somewhere. That only works if the place loads fast, runs smoothly and keeps giving the eye something new as the player walks.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Area planning, lighting budget and tools are in `references/design.md`.

To build game showcase screens such as item pedestals and reveal cameras instead, see `roblox-showcase-ui`.

## Core loop

1. Arrive at a composed first view.
2. See something in the distance and walk to it.
3. Find a detail, a viewpoint or a small interaction along the way.
4. Stop, sit or take a picture.
5. Notice the journal has gaps, and look for what was missed.

## Pick a version

| Version | What the visitor loves | Must be excellent |
| --- | --- | --- |
| Scenic district | A mood to stroll in | Lighting, sound and small details |
| Liminal walk | Unease and curiosity | Pacing and audio |
| Real landmark study | Seeing a place well made | Accuracy and respect |
| Gallery or museum | Looking closely | Layout, labels, frame rate |
| Working machines | Trying mechanisms | Reliable interaction |
| Visual experiment | An effect never seen | Clear controls and a comfort setting |

A real place, culture or building deserves care. Research it, and avoid copying someone else's build or a company's characters.

## Build order

1. Block the walk with gray parts and time it.
2. Finish one small corner to full quality. It sets the standard and the budget.
3. Lighting pass (`roblox-lighting`) before adding more models.
4. Sound zones (`roblox-audio`).
5. Viewpoints, journal and photo mode.
6. Test on a phone, then expand area by area with streaming (`roblox-streaming`).

## The key system

A journal turns wandering into purpose. The server checks that the visitor really stood at a spot and lingered for a moment before writing it down, so nobody collects the list by teleporting through it.

```luau
-- ServerScriptService/Viewpoints.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

-- invisible anchored parts, each with a unique string attribute "Spot"
local spots = workspace:WaitForChild("Viewpoints")
local found = Instance.new("RemoteEvent")
found.Name = "ViewpointFound"
found.Parent = ReplicatedStorage

local DWELL, TICK = 3, 0.5
local MAX_STEP = 40 -- studs per tick; larger means a teleport

type Visit = { journal: { [string]: boolean }, spot: string?, time: number, last: Vector3? }
local visits: { [Player]: Visit } = {}

local function inside(part: BasePart, position: Vector3): boolean
	local offset = part.CFrame:PointToObjectSpace(position)
	local half = part.Size / 2
	return math.abs(offset.X) <= half.X and math.abs(offset.Y) <= half.Y and math.abs(offset.Z) <= half.Z
end

local function spotAt(position: Vector3): string?
	for _, part in spots:GetChildren() do
		local name = part:GetAttribute("Spot")
		if part:IsA("BasePart") and typeof(name) == "string" and inside(part, position) then
			return name
		end
	end
	return nil
end

local function add(player: Player)
	visits[player] = { journal = {}, spot = nil, time = 0, last = nil }
end

local function step(player: Player, visit: Visit)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		visit.spot, visit.time, visit.last = nil, 0, nil
		return
	end
	local position = root.Position
	local jumped = visit.last ~= nil and (position - visit.last).Magnitude > MAX_STEP
	visit.last = position
	local name = spotAt(position)
	if jumped or name == nil or name ~= visit.spot then
		visit.spot, visit.time = name, 0
		return
	end
	if visit.journal[name] then
		return
	end
	visit.time += TICK
	if visit.time >= DWELL then
		visit.journal[name] = true
		player:SetAttribute("Found", (tonumber(player:GetAttribute("Found")) or 0) + 1)
		found:FireClient(player, name)
	end
end

Players.PlayerAdded:Connect(add)
Players.PlayerRemoving:Connect(function(player)
	visits[player] = nil
end)
for _, player in Players:GetPlayers() do
	add(player)
end

while true do
	task.wait(TICK)
	for player, visit in visits do
		step(player, visit)
	end
end
```

Load and save the `journal` with your data module (`roblox-player-data`), keyed by the spot name, and keep names stable between updates. If the game has legitimate fast travel, clear `last` when you move someone.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First walk, end to end | 8 to 15 minutes |
| Something new in view | Every 15 to 25 s of walking |
| Viewpoints | 8 to 20 |
| Hidden secrets | 3 to 6, hinted |
| Dwell to record | 3 s |
| Load before first view | Under 15 s on a phone |
| Server size | 10 to 30 |

## Map and interface

- Spawn facing the best long view.
- Use landmarks, light and paths to lead, not arrows.
- Keep the interface almost empty: journal, photo mode, settings.
- Add seats at the good views. People stay where they can sit.
- Block unfinished edges with natural barriers.

## Money

Showcases usually sell little: a lantern or headlamp, a free camera, a decorative wand or a supporter pass. Sell comfort and toys, never the view itself. `references/games.md` shows real prices. A donation developer product with a visible thank you also fits.

## Common mistakes

- Thousands of unique parts and textures that crash phones.
- Darkness so deep that low-brightness screens show nothing.
- One huge map with nothing to do between landmarks.
- Looping audio with an obvious seam.
- Surprise jumps or flashes in a place labeled relaxing.

## Test before launch

- Join on the weakest phone you can find and walk every area.
- Turn graphics to the lowest level and check the mood survives.
- Ask a newcomer where they would go first.
- Fall off every edge and respawn somewhere sensible.

## Related skills

`roblox-lighting`, `roblox-building`, `roblox-art-direction`, `roblox-streaming`, `roblox-performance`, `roblox-audio`, `roblox-hero-landmarks`

## Official docs

- [Lighting](https://create.roblox.com/docs/environment/lighting)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
