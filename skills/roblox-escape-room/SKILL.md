---
name: roblox-escape-room
description: Build escape rooms with chained puzzles, clues, keypads and locks, per-party room copies, hints and timers, all checked by the server. Use for themed rooms, endless room series and co-op puzzle escapes.
license: MIT
metadata:
  category: games-puzzle-story
---

# Escape rooms

An escape room is a set of locked questions in one place. The reward is the moment a player connects two things they saw apart: the painting and the clock, the book and the lever. Good rooms are hard to solve and easy to understand once solved.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Puzzle design, data and controls are in `references/design.md`.

## Core loop

1. Enter with a party and read the story in one or two lines.
2. Search: open, turn, read and pick up.
3. Connect a clue to a lock.
4. The room changes: a drawer, a light, a new door.
5. Escape, see the time and hints used, and choose the next room.

A first room should take 5 to 12 minutes, with something solved in the first minute.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Themed rooms with a hub | A full story per room | Art direction and clue logic |
| Long room series | Momentum | Variety, checkpoints, saved stage |
| Two player rooms | Needing each other | Split information and partner matching |
| Horror escape | Pressure | Fair scares and clear puzzles under stress |
| Competitive timed | Speed records | Randomized codes and honest timing |

## Build order

1. One room in gray boxes with three puzzles on paper first.
2. Server checks for each lock.
3. Randomized answers so a video cannot solve it.
4. Hints, timer and results.
5. Room copies so many parties can play.
6. Art, sound, a second room and a hub.

## The key system

Each party gets its own copy of the room and its own code. The clue digits are written into the copy by the server, and the lock is judged only by the server. The template lives in `ServerStorage` with three parts named `Clue1` to `Clue3`, each holding a `SurfaceGui` with a `TextLabel`, plus `Keypad` with a `ProximityPrompt` and a part named `Door`.

```luau
-- ServerScriptService/EscapeRoom.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")

type Room = { model: Model, code: string, party: { [Player]: boolean }, startedAt: number, solved: boolean, lastTry: { [Player]: number } }

local TRY_GAP, REACH, SPACING = 2, 12, 300
local template = ServerStorage:WaitForChild("RoomTemplate") :: Model
local rng = Random.new()
local remote = Instance.new("RemoteEvent")
remote.Name = "Keypad"
remote.Parent = ReplicatedStorage

local roomOf: { [Player]: Room } = {}
local slots: { [number]: Room } = {}

local function keypadOf(room: Room): BasePart?
	local part = room.model:FindFirstChild("Keypad")
	return if part and part:IsA("BasePart") then part else nil
end

local function near(player: Player, part: BasePart): boolean
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return root ~= nil and root:IsA("BasePart") and (root.Position - part.Position).Magnitude <= REACH
end

local function openRoom(party: { Player })
	local slot = 1
	while slots[slot] do
		slot += 1
	end
	local model = template:Clone()
	model:PivotTo(CFrame.new(slot * SPACING, 200, 0))
	local digits: { string } = {}
	for index = 1, 3 do
		digits[index] = tostring(rng:NextInteger(0, 9))
		local clue = model:FindFirstChild(`Clue{index}`)
		local label = clue and clue:FindFirstChildWhichIsA("TextLabel", true)
		if label then
			label.Text = digits[index]
		end
	end
	local room: Room = { model = model, code = table.concat(digits), party = {}, startedAt = os.clock(), solved = false, lastTry = {} }
	slots[slot] = room
	model.Parent = workspace

	local keypad = keypadOf(room)
	local prompt = keypad and keypad:FindFirstChildOfClass("ProximityPrompt")
	if prompt then
		prompt.Triggered:Connect(function(player)
			if room.party[player] and not room.solved then
				remote:FireClient(player, "Open", #room.code)
			end
		end)
	end
	for _, player in party do
		if roomOf[player] or not player.Character then
			continue
		end
		room.party[player] = true
		roomOf[player] = room
		player.Character:PivotTo(model:GetPivot() + Vector3.new(0, 5, 0))
	end
end

local function leave(player: Player)
	local room = roomOf[player]
	if not room then
		return
	end
	roomOf[player] = nil
	room.party[player] = nil
	room.lastTry[player] = nil
	if next(room.party) == nil then
		for slot, other in slots do
			if other == room then
				slots[slot] = nil
			end
		end
		room.model:Destroy()
	end
end

remote.OnServerEvent:Connect(function(player: Player, guess: unknown)
	local room = roomOf[player]
	if not room or room.solved or typeof(guess) ~= "string" or #guess ~= #room.code then
		return
	end
	local keypad = keypadOf(room)
	local now = os.clock()
	if not keypad or not near(player, keypad) or now - (room.lastTry[player] or 0) < TRY_GAP then
		return
	end
	room.lastTry[player] = now
	if guess ~= room.code then
		remote:FireClient(player, "Wrong")
		return
	end
	room.solved = true
	local door = room.model:FindFirstChild("Door")
	if door and door:IsA("BasePart") then
		door.CanCollide = false
		door.Transparency = 1
	end
	for member in room.party do
		remote:FireClient(member, "Escaped", now - room.startedAt)
	end
end)

Players.PlayerRemoving:Connect(leave)

local enter = Instance.new("BindableEvent")
enter.Name = "OpenRoom" -- your lobby fires this with the party list
enter.Parent = script
enter.Event:Connect(openRoom)
```

Call `leave` when a player exits through the door too. The two second gap makes guessing a three digit code slower than solving it. Respawns need a spawn inside the player's own room.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Puzzles in a first room | 3 to 5 |
| Time limit | None on the first room, 10 to 15 min later |
| Party size | 1 to 4 |
| First hint offered | After 90 s without progress |
| Keypad retry gap | 2 s |
| Clues for one lock | No more than 3 |

## Map and interface

- One room, one focal object. Light the things that matter.
- Every interactive object reacts when looked at or tapped, even if only to say it is locked.
- Give a shared notebook that records clues the party has seen.
- Show timer, hints and inventory, nothing else.

## Money

Passes seen on these games are hints (often one permanent pass per room), extra or unlimited time, pets and speed boosts, level teleports and cosmetics. `references/games.md` lists real prices. Offer a free hint ladder first and sell only faster or extra hints. A room that needs a purchase to finish will be rated as unfair.

## Common mistakes

- Logic that only the builder can follow.
- Tiny hidden objects that become a pixel hunt on a phone.
- One code for every server, posted online within a day.
- A puzzle that one player solves alone while three watch.
- No reset when a key item falls out of the world.

## Test before launch

- Give the room to someone who has never seen it and stay silent.
- Leave with the only key item. Can the others finish?
- Send guesses from across the map and very fast.
- Open ten rooms at once, then empty them and check they are removed.

## Related skills

`roblox-teleport-matchmaking`, `roblox-level-design`, `roblox-lighting`, `roblox-secure-remotes`, `roblox-inventory`, `roblox-horror`, `roblox-teamwork-obby`

## Official docs

- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Streaming](https://create.roblox.com/docs/workspace/streaming)
