---
name: roblox-voxel-sandbox
description: Build a block building sandbox with a voxel grid, placing and breaking, chunked saving, plots or worlds and permissions. Use for block builders, pixel islands, build battles or mine-and-build games.
license: MIT
metadata:
  category: games-building-vehicles
---

# Block building sandboxes

Blocks on a grid are the easiest creative tool there is. The design job is to make placing feel instant, keep worlds safe from other people and keep thousands of blocks cheap.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. Pick a block.
2. Aim at a face and place, or break.
3. See the shape grow and fix it.
4. Gather or unlock new blocks.
5. Show the build to someone.
6. Come back tomorrow and find it still there.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Plot builder | A personal canvas | Block variety and undo |
| Private worlds | A place kept with friends | Saving and permissions |
| Mine and craft | Gathering and surviving | World generation and tools |
| Build battle | Beating a theme and clock | Fair voting and fast tools |
| Working machines | Builds that move | Part physics (`roblox-build-and-ride`) |

Do not copy the look, textures, creatures or name of the famous block game. Make your own palette and world. See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Build order

1. A grid, one block, place and break with a preview cube.
2. Server storage keyed by cell, with limits.
3. Plots and owner-only editing.
4. A hotbar, 30 blocks and undo.
5. Saving per chunk (`roblox-datastores`).
6. Friends, then themes, terrain or survival.

## The key system

The world is a table from cell to block id. Parts are only a picture of that table. The server checks the block, the bounds, the reach and the rate before changing it.

```luau
-- ServerScriptService/Voxels.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local SIZE, HALF, HEIGHT, REACH, LIMIT = 4, 16, 48, 30, 4000
local COLORS: { Color3 } = { Color3.fromRGB(90, 160, 80), Color3.fromRGB(150, 110, 75), Color3.fromRGB(135, 140, 150) }

type Plot = { origin: Vector3, blocks: { [string]: number }, parts: { [string]: Part }, count: number, tokens: number, last: number }
local plots: { [Player]: Plot } = {}
local slots: { [number]: Player } = {}

local remote = Instance.new("RemoteEvent")
remote.Name = "Voxel"
remote.Parent = ReplicatedStorage

local function setBlock(plot: Plot, key: string, cell: Vector3, id: number)
	local old = plot.parts[key]
	if old then
		old:Destroy()
		plot.parts[key] = nil
		plot.blocks[key] = nil
		plot.count -= 1
	end
	if id == 0 then
		return
	end
	local part = Instance.new("Part")
	part.Anchored = true
	part.Size = Vector3.one * SIZE
	part.Position = plot.origin + cell * SIZE
	part.Color = COLORS[id]
	part.Parent = workspace
	plot.parts[key] = part
	plot.blocks[key] = id
	plot.count += 1
end

remote.OnServerEvent:Connect(function(player: Player, cell: unknown, id: unknown)
	local plot = plots[player]
	if not plot or typeof(cell) ~= "Vector3" or typeof(id) ~= "number" then
		return
	end
	if cell ~= cell or cell ~= cell:Floor() or (id ~= 0 and not COLORS[id]) then
		return
	end
	if math.abs(cell.X) > HALF or math.abs(cell.Z) > HALF or cell.Y < 0 or cell.Y >= HEIGHT then
		return
	end
	local now = os.clock()
	plot.tokens = math.min(20, plot.tokens + (now - plot.last) * 10)
	plot.last = now
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if plot.tokens < 1 or not root or not root:IsA("BasePart") then
		return
	end
	if (root.Position - (plot.origin + cell * SIZE)).Magnitude > REACH then
		return
	end
	local key = `{cell.X},{cell.Y},{cell.Z}`
	if id ~= 0 and not plot.blocks[key] and plot.count >= LIMIT then
		return
	end
	plot.tokens -= 1
	setBlock(plot, key, cell, id)
end)

local function added(player: Player)
	local slot = 1
	while slots[slot] do
		slot += 1
	end
	slots[slot] = player
	plots[player] = { origin = Vector3.new(slot * 200, 2, 0), blocks = {}, parts = {}, count = 0, tokens = 20, last = os.clock() }
	player:SetAttribute("PlotOrigin", plots[player].origin)
end
Players.PlayerAdded:Connect(added)
for _, player in Players:GetPlayers() do
	added(player)
end

Players.PlayerRemoving:Connect(function(player)
	local plot = plots[player]
	if plot then
		for _, part in plot.parts do
			part:Destroy()
		end
		plots[player] = nil
	end
	for slot, owner in slots do
		if owner == player then
			slots[slot] = nil
		end
	end
end)
```

The client shows the block at once and removes it if the server does not confirm. Save `blocks` before clearing a plot in a real game.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Block size | 4 studs |
| Plot | 32 by 32 cells, 48 high |
| Blocks per plot | 4,000 until you have measured phones |
| Edit rate | 10 a second with a burst of 20 |
| Chunk | 16 by 16 columns |
| Starting blocks | 20 to 40, more unlocked by play |
| Autosave | Changed chunks every 60 to 120 seconds |

## Map and interface

- A hotbar with number keys, a searchable picker and a recent row.
- A preview cube that is clearly red when placing is not allowed.
- Undo, redo and a one-tap break mode on touch.
- A teleport home button and a visit list.
- Spawn facing a finished example build.

## Money

Passes here often sell premium blocks, building kits, bigger limits, extra save slots, pets and tools such as fill. `references/games.md` lists prices. Keep plain blocks free. Sell prank items only if the owner of the plot can switch them off.

## Common mistakes

- One save key holding the whole world until it no longer fits.
- Anyone able to edit anyone's build.
- Unlimited signs or pictures with no moderation.
- Fill tools that place thousands of parts in one frame.
- Block ids that are renumbered in an update, which scrambles old builds.

## Test before launch

- Send fractions, NaN, huge cells and unknown ids.
- Spam edits from two clients and watch server memory.
- Fill a plot to the limit and rejoin on a phone.
- Shut down the server while building and check the save.
- Try to trap another player inside blocks.

## Related skills

`roblox-building`, `roblox-placement-system`, `roblox-datastores`, `roblox-procedural-generation`, `roblox-streaming`, `roblox-text-filtering`, `roblox-creative-building`

## Official docs

- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Parts](https://create.roblox.com/docs/parts)
