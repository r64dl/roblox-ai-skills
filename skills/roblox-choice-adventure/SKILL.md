---
name: roblox-choice-adventure
description: Build short goal and choice games with timed errands, two-door decisions, visible consequences and several endings, using a server route graph. Use for catch-your-flight, shopping errands and would-you-rather towers.
license: MIT
metadata:
  category: games-puzzle-story
---

# Choice adventures

A clear goal said in the title, a clock or a climb, and a string of small decisions. Players can join at any moment, understand at once and finish in a few minutes. Each choice should change something they can see.

Use your own characters. Do not put real people or other companies' characters on doors and posters.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Route data, errands, content planning and controls are in `references/design.md`.

## Core loop

1. Receive the goal in one line.
2. Meet a choice.
3. Pick, then see the result at once.
4. The result changes your look, items, time or route.
5. Reach an ending and see what you became.
6. Replay for a different one.

A choice every 10 to 30 seconds. A full run in 4 to 10 minutes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Timed errand | Beating the clock | Route variety and fair obstacles |
| Two-door tower | Building a result | Item art and surprise |
| Draft and compare | Arguing about picks | A readable showdown |
| Branching trip | Finding endings | Consequences that pay off |
| Pair errand | Splitting jobs | Both jobs being active |

## Build order

1. Six choices with colored cubes as rewards. Do testers argue about them?
2. Server route and saved inventory for the run.
3. A results screen that shows the whole path.
4. Real item art and reactions.
5. Endings, badges and a second theme.
6. Voting or rating at the finish.

## The key system

The server holds where each player is in a graph of choices. A pick is accepted only for the current node, from beside its door, once. Each door is a part named `<node>_<option>` in a `Doors` folder with a matching `<node>_Arrive` part.

```luau
-- ServerScriptService/Route.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Option = { label: string, item: string?, minutes: number, next: string }
type Node = { prompt: string, options: { Option } }
type Run = { node: string, items: { string }, minutes: number }

local NODES: { [string]: Node } = {
	wake = { prompt = "What do you grab?", options = {
		{ label = "Toast", item = "Toast", minutes = 1, next = "road" },
		{ label = "Suitcase", item = "Suitcase", minutes = 3, next = "road" },
	} },
	road = { prompt = "How do you get there?", options = {
		{ label = "Bus", minutes = 8, next = "gate" },
		{ label = "Scooter", item = "Helmet", minutes = 5, next = "gate" },
	} },
}
local BUDGET, REACH = 10, 10

local doors = workspace:WaitForChild("Doors")
local remote = Instance.new("RemoteEvent")
remote.Name = "Route"
remote.Parent = ReplicatedStorage
local runs: { [Player]: Run } = {}

local function partNamed(name: string): BasePart?
	local part = doors:FindFirstChild(name)
	return if part and part:IsA("BasePart") then part else nil
end

local function show(player: Player, run: Run)
	local node = NODES[run.node]
	if node then
		local labels: { string } = {}
		for index, option in node.options do
			labels[index] = option.label
		end
		remote:FireClient(player, "Node", run.node, node.prompt, labels, run.minutes)
	else
		local madeIt = run.minutes <= BUDGET
		remote:FireClient(player, "Ending", madeIt, run.items, run.minutes)
	end
end

local function begin(player: Player)
	local run: Run = { node = "wake", items = {}, minutes = 0 }
	runs[player] = run
	show(player, run)
end

local function choose(player: Player, index: number)
	local run = runs[player]
	local node = run and NODES[run.node]
	if not run or not node then
		return
	end
	local option = node.options[index]
	local door = partNamed(`{run.node}_{index}`)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not option or not door or not character or not root or not root:IsA("BasePart") then
		return
	end
	if (root.Position - door.Position).Magnitude > REACH then
		return
	end
	run.node = option.next -- advance first, so a repeated touch finds a new node
	run.minutes += option.minutes
	if option.item then
		table.insert(run.items, option.item)
	end
	local arrive = partNamed(`{run.node}_Arrive`) or partNamed("Finish_Arrive")
	if arrive then
		character:PivotTo(arrive.CFrame + Vector3.new(0, 4, 0))
	end
	show(player, run)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, index: unknown)
	if action == "Begin" then
		begin(player)
	elseif action == "Choose" and typeof(index) == "number" then
		choose(player, index)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	runs[player] = nil
end)
```

Here time is a cost on the choice, not a ticking clock, so nobody is punished for a slow phone. If you add a real timer, start it on the server and end the run there. Never give a lasting reward that a fast replay of `Begin` could farm.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Choices per run | 8 to 20 |
| Options per choice | 2, sometimes 3 |
| Seconds between choices | 10 to 30 |
| Endings | 3 to 5 |
| Short challenge between choices | 5 to 20 s |
| Good outcomes | Reachable by several routes |

## Map and interface

- Make doors wide, far apart and labelled with a picture as well as words.
- Show the goal and the current tally at the top.
- Show your result on your own character.
- End in a room where others can see it.

## Money

Passes seen on these games are speed and gravity items, extra storage slots, emoji packs, carpets, slaps and re-rolls. `references/games.md` lists real prices. Cosmetic rerolls and photo slots fit well. If a door or a mix button gives a paid random item, disclose odds as `roblox-paid-random-items` explains.

## Common mistakes

- Choices that differ only in color.
- A secretly right answer with no clue.
- A forced restart after one bad pick.
- Endings that are the same scene with a new caption.
- Obstacles harder than the audience for this genre wants.

## Test before launch

- Pick from across the map, pick twice, send option 9.
- Reset mid run and check the player is put somewhere sensible.
- Walk every route. Each must reach an ending.
- Ask a tester what their last choice changed.

## Related skills

`roblox-onboarding`, `roblox-avatar-appearance`, `roblox-shareable-moments`, `roblox-player-data`, `roblox-obby`, `roblox-story-games`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
