---
name: roblox-cleaning-satisfying
description: Build cleaning, washing, tidying and other satisfying games with a server dirt grid, fair brush checks, completion feedback, tools and upgrades. Use for power washing, pool, room and ASMR style games.
license: MIT
metadata:
  category: games-puzzle-story
---

# Cleaning and satisfying games

The player turns mess into order and can see exactly how much is left. No enemy and no timer are needed. What must be right is the feel: the edge between dirty and clean, the sound under the tool and the last patch disappearing.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Sorting jobs, tool design, progression and controls are in `references/design.md`.

## Core loop

1. Arrive at a mess.
2. Sweep, spray, scrub or pick up. The change is immediate.
3. Watch a percentage or meter climb.
4. Finish the last bit with a helper highlight.
5. Celebrate with a before and after look.
6. Get paid, upgrade the tool and take a bigger mess.

A first job should take one to three minutes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Surface washing | Clean lines through grime | Brush feel and sound |
| Pick up and sell | Clearing huge amounts | Carry capacity and crowd of items |
| Sort and restock | Everything in its place | Finding the right spot quickly |
| Object care | Restoring one odd thing | Stages of tools on a close camera |
| Squishy and ASMR | Touch and sound | Deformation, audio variety |

## Build order

1. One dirty floor and one tool. Is it pleasant with no rewards?
2. Percentage, last patch helper and finish moment.
3. Server grid and pay (`roblox-economy-balance`).
4. Three tool upgrades that change the stroke.
5. Several jobs with their own surfaces.
6. Co-op cleaning, then a collection of finds.

## The key system

The dirty surface is a grid of numbers on the server. The client says where its tool is pointing. The server checks reach, rate and stroke speed, removes dirt and reports only the cells that changed. The surface is one flat anchored part named `DirtyFloor`, seen from above.

```luau
-- ServerScriptService/Scrub.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Tool = { radius: number, power: number }
type Stroke = { at: number, position: Vector3 }

local CELL, DIRT, RATE, MAX_SPEED, REACH = 1, 100, 0.08, 60, 18
local TOOLS: { Tool } = {
	{ radius = 1.5, power = 40 },
	{ radius = 2.5, power = 55 },
	{ radius = 4, power = 100 },
}

local floor = workspace:WaitForChild("DirtyFloor") :: BasePart
local columns, rows = math.floor(floor.Size.X / CELL), math.floor(floor.Size.Z / CELL)

local remote = Instance.new("RemoteEvent")
remote.Name = "Scrub"
remote.Parent = ReplicatedStorage

local dirt: { number } = table.create(columns * rows, DIRT)
local remaining = columns * rows
local last: { [Player]: Stroke } = {}

local function scrub(player: Player, point: Vector3, tool: Tool)
	local localPoint = floor.CFrame:PointToObjectSpace(point)
	local x = (localPoint.X + floor.Size.X / 2) / CELL
	local z = (localPoint.Z + floor.Size.Z / 2) / CELL
	local reach = tool.radius / CELL
	local changed: { number } = {} -- pairs of index, value
	local cleared = 0
	for column = math.max(0, math.floor(x - reach)), math.min(columns - 1, math.floor(x + reach)) do
		for row = math.max(0, math.floor(z - reach)), math.min(rows - 1, math.floor(z + reach)) do
			local dx, dz = column + 0.5 - x, row + 0.5 - z
			local index = row * columns + column + 1
			if dirt[index] > 0 and dx * dx + dz * dz <= reach * reach then
				dirt[index] = math.max(0, dirt[index] - tool.power)
				if dirt[index] == 0 then
					cleared += 1
				end
				table.insert(changed, index)
				table.insert(changed, dirt[index])
			end
		end
	end
	if #changed == 0 then
		return
	end
	remaining -= cleared
	player:SetAttribute("Coins", (tonumber(player:GetAttribute("Coins")) or 0) + cleared)
	remote:FireAllClients("Cells", changed, 1 - remaining / #dirt)
	if remaining == 0 then
		remote:FireAllClients("Done")
		task.delay(6, function()
			for index = 1, #dirt do
				dirt[index] = DIRT
			end
			remaining = #dirt
			remote:FireAllClients("Reset")
		end)
	end
end

remote.OnServerEvent:Connect(function(player: Player, point: unknown)
	if typeof(point) ~= "Vector3" or point ~= point then
		return
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") or (root.Position - point).Magnitude > REACH then
		return
	end
	if math.abs(floor.CFrame:PointToObjectSpace(point).Y - floor.Size.Y / 2) > 1 then
		return
	end
	local now = os.clock()
	local previous = last[player]
	if previous then
		local elapsed = now - previous.at
		local jumped = elapsed < 0.5 and (point - previous.position).Magnitude > MAX_SPEED * elapsed
		if elapsed < RATE or jumped then
			return
		end
	end
	last[player] = { at = now, position = point }
	local level = math.clamp(math.floor(tonumber(player:GetAttribute("ToolLevel")) or 1), 1, #TOOLS)
	scrub(player, point, TOOLS[level])
end)

Players.PlayerRemoving:Connect(function(player)
	last[player] = nil
end)
```

Coins come only from cells that reach zero, so scrubbing a clean spot pays nothing. A player who joins late needs the current grid once. Send it when their client asks.

Draw dirt on the client. Simple tiles work for small floors. Larger surfaces need a painted image, for which check the current editable image documentation and limits.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Stroke messages | About 10 per second |
| Cell size | 1 stud, larger for big yards |
| Passes to clean a cell with tool one | 3 |
| First job length | 90 s |
| First upgrade | End of the first job |
| Last patch highlight | At 95 percent done |

## Map and interface

- Make dirty and clean differ strongly in color and shine.
- Put the meter at the top and the tool at the bottom. Nothing else in the middle.
- Start the player facing the mess with the tool already in hand.
- Keep the finished result on screen for a few seconds.

## Money

Passes seen on these games are unlimited water, wider or golden tools, bigger bags, auto sell, more speed, finder tools and effects. `references/games.md` lists real prices. Sell looks and comfort. A tool that finishes a job in one swipe removes the reason to play.

## Common mistakes

- Hunting for one invisible speck to reach 100 percent.
- One sound on a loop.
- Upgrades that only raise pay.
- A full grid resent every stroke.
- Gross close-ups that do not suit all ages. Body and skin care themes need careful review against the content rules.

## Test before launch

- Send points far away, under the floor and hundreds per second.
- Clean with four players at once and count the pay.
- Play ten minutes with sound on. Is anything grating?
- Check the frame rate on an older phone during the biggest job.

## Related skills

`roblox-vfx`, `roblox-audio`, `roblox-editable-assets`, `roblox-network-optimization`, `roblox-player-data`, `roblox-content-policy`

## Official docs

- [Audio](https://create.roblox.com/docs/audio)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)
