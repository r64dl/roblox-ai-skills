---
name: roblox-elimination-show
description: Build an elimination game show with stop-and-go rounds, memory bridges, votes, spectating and a final winner. Use for survive-the-challenge shows, reality contests and last-player-standing round series.
license: MIT
metadata:
  category: games-party
---

# Elimination game shows

A crowd starts, one or a few finish. Each round removes people in a way that is obvious, suspenseful and slightly funny. The show around the rounds, with a host, lights and a shrinking number, is what makes it more than minigames.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Round designs, voting and spectators are in `references/design.md`.

## Core loop

1. Gather the cast and show the player count.
2. The host states one rule.
3. Play the round under a clock.
4. Reveal who is out, with a short moment for each group.
5. Rest, talk, then a harder round with fewer people.
6. Crown winners and invite everyone to the next show.

A whole show should fit in 6 to 12 minutes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Deadly playground games | Nerve under pressure | Fair, clear detection |
| Reality show with votes | Alliances and betrayal | Voting and chat safety |
| Quiz or memory bridge | Thinking while afraid | Answers that are fair |
| Talent judging | Performing for a judge | Turn order and moderation |

Many listings copy a famous television show. Do not copy its name, masks, outfits, shapes or games dressed the same way; build your own show with its own host ([IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)). Keep eliminations cartoonish.

## Build order

1. One stop-and-go field with gray boxes.
2. Spectator view and the next-round flow (`roblox-round-system`, `roblox-camera`).
3. Two more rounds with different skills.
4. Host voice lines, lights and reveals (`roblox-cutscenes`).
5. Wins, cosmetics and a winners' room (`roblox-player-data`).
6. Votes, secret roles or a second season of rounds.

## The key system

The stop-and-go round is the genre's signature. The server controls the light, measures how far each contestant really moved during red, and forgives the short delay between the signal and the player's reaction.

```luau
-- ServerScriptService/StopAndGo.server.luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Contestant = { anchor: Vector3?, done: boolean }

local TOLERANCE = 1.5 -- studs of drift allowed during red
local REACTION = 0.35

local finish = workspace:WaitForChild("Finish") :: BasePart
local start = workspace:WaitForChild("Start") :: BasePart
local cast: { [Player]: Contestant } = {}

local function setLight(name: string)
	ReplicatedStorage:SetAttribute("Light", name)
end

local function eliminate(player: Player)
	cast[player] = nil
	player:SetAttribute("Out", true)
	if player.Character then
		player.Character:PivotTo(start.CFrame + Vector3.new(0, 20, 30)) -- spectator stand
	end
end

local function check(redAt: number)
	local now = os.clock()
	for player, entry in cast do
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if not root or not root:IsA("BasePart") then
			eliminate(player)
			continue
		end
		if entry.done then
			continue
		end
		local grace = REACTION + math.min(player:GetNetworkPing() * 2, 0.4)
		if now - redAt < grace then
			continue
		end
		local flat = Vector3.new(root.Position.X, 0, root.Position.Z)
		local anchor = entry.anchor
		if not anchor then
			entry.anchor = flat
		elseif (flat - anchor).Magnitude > TOLERANCE then
			eliminate(player)
		end
	end
end

local function markFinishers()
	for player, entry in cast do
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if root and root:IsA("BasePart") then
			local offset = finish.CFrame:PointToObjectSpace(root.Position)
			if math.abs(offset.X) <= finish.Size.X / 2 and math.abs(offset.Z) <= finish.Size.Z / 2 then
				entry.done = true
			end
		end
	end
end

local function runRound(seconds: number)
	table.clear(cast)
	for _, player in Players:GetPlayers() do
		if player.Character then
			cast[player] = { done = false }
			player:SetAttribute("Out", false)
			player.Character:PivotTo(start.CFrame + Vector3.new(math.random(-20, 20), 4, 0))
		end
	end
	local ends = os.clock() + seconds
	while os.clock() < ends and next(cast) do
		setLight("Green")
		task.wait(math.random(20, 50) / 10)
		setLight("Yellow")
		task.wait(0.6)
		setLight("Red")
		local redAt = os.clock()
		for _, entry in cast do
			entry.anchor = nil
		end
		while os.clock() - redAt < 2.5 do
			RunService.Heartbeat:Wait()
			markFinishers()
			check(redAt)
		end
	end
	setLight("Off")
	for player, entry in cast do
		if entry.done then
			player:SetAttribute("Wins", (tonumber(player:GetAttribute("Wins")) or 0) + 1)
		else
			eliminate(player)
		end
	end
end

Players.PlayerRemoving:Connect(function(player)
	cast[player] = nil
end)

while true do
	task.wait(15)
	if #Players:GetPlayers() > 0 then
		runRound(60)
	end
end
```

Character positions arrive from the client, so a cheater could hide movement. The grace period and tolerance favor honest players; watch for anyone who wins far too often.

## Starting numbers

Starting points to test.

| Thing | Start with |
| --- | --- |
| Removed per round | 25 to 40% of those left |
| Green light | 2 to 5 s, random |
| Warning before red | 0.6 s |
| Rounds per show | 3 to 5 |
| Cast size | 16 to 30 |
| Break between rounds | 15 to 20 s |

## Map and interface

- A big shared counter of who remains.
- Signals in three ways: color, shape or word, and sound.
- A spectator stand with a good view.
- Name the person eliminated kindly, or not at all.

## Money

Common sales are extra lives, host or guard roles, vote boosts, a glass-seeing power, win multipliers and cosmetics. `references/games.md` shows prices. Powers that reveal answers or save the buyer weaken the suspense for everyone, so prefer cosmetics, spectator toys and private shows.

## Common mistakes

- Eliminating half the server in the first ten seconds.
- Pure luck in the final round.
- Spectators with nothing to do, who then leave.
- Detection that punishes lag.
- Realistic violence.

## Test before launch

- Stand still through red with 300 ms of added delay. You must survive.
- Walk during red. You must be out.
- Leave, reset and join mid-round.
- Run with one player and with a full server.

## Related skills

`roblox-round-system`, `roblox-minigame-party`, `roblox-cutscenes`, `roblox-content-policy`, `roblox-chat`, `roblox-moderation-bans`

## Official docs

- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Text chat](https://create.roblox.com/docs/chat/in-experience-text-chat)
