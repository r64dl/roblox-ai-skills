---
name: roblox-gun-knife-duels
description: Build short knife and gun showdown duels with challenge pads, 1v1 to 4v4 rounds, thrown blades, one-shot accuracy, ranks and skins. Use for sheriff style duels, knife arenas, revolver duels or quick draw games.
license: MIT
metadata:
  category: games-shooter
---

# Knife, gun and showdown duels

A duel is over in seconds, so every second must be fair. Players stay for the clean shot, the dodge they pulled off and the rematch.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Modes, fairness, skins and controls are in `references/design.md`.

## Core loop

1. Step on a pad beside an opponent, or join a queue.
2. A three second countdown in a small arena.
3. One weapon or two, with very few hits to win a round.
4. Next round at once. First to 5 takes the match.
5. Coins, streak and rank change.
6. Back to the lobby beside your opponent, with a rematch button.

A round should last 5 to 20 seconds and a match 2 to 3 minutes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Knife only | Throws and dodging | Movement, blade travel |
| Pistol only | Flicks and aim | Hit fairness |
| Knife and revolver | Choosing under pressure | Swap speed, balance |
| Duels with abilities | Outsmarting | Clear tells and counters |
| Free-for-all showdown | Constant action | Spawns |

## Build order

1. One arena and one shot that feels sharp.
2. Pads, countdown, rounds and score.
3. The thrown knife with a visible flight.
4. Many matches at once, each in its own arena.
5. Coins, streaks and saved skins (`roblox-inventory`).
6. Ranked play (`roblox-leaderboards`).

## The key system

One server script runs every match. It checks that the attacker is in a live round, has waited long enough and really hit the opponent. Each arena model in `workspace.Arenas` has parts named `Pad1`, `Pad2`, `Spawn1` and `Spawn2`.

```luau
-- ServerScriptService/Duels.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Match = { a: Player, b: Player, score: { [Player]: number }, live: boolean, over: boolean }

local WIN, GUN_GAP, KNIFE_GAP = 5, 1.4, 0.9
local remote = Instance.new("RemoteEvent")
remote.Name = "Duel"
remote.Parent = ReplicatedStorage

local matchOf: { [Player]: Match } = {}
local lastAttack: { [Player]: number } = {}

local function alive(player: Player): (Model?, Humanoid?)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if character and humanoid and humanoid.Health > 0 then
		return character, humanoid
	end
	return nil, nil
end

local function finish(match: Match, winner: Player?)
	if match.over then
		return
	end
	match.over = true
	for _, player in { match.a, match.b } do
		matchOf[player] = nil
		if player.Parent then
			remote:FireClient(player, "End", winner and winner.Name)
			task.spawn(player.LoadCharacterAsync, player)
		end
	end
	if winner then
		winner:SetAttribute("Wins", (tonumber(winner:GetAttribute("Wins")) or 0) + 1)
	end
end

local function playRound(match: Match, arena: Model)
	for index, player in { match.a, match.b } do
		if match.over or not player.Parent then
			return
		end
		player:LoadCharacterAsync()
		local character = player.Character
		local spawnPart = arena:FindFirstChild("Spawn" .. index)
		if match.over or not character or not spawnPart or not spawnPart:IsA("BasePart") then
			return
		end
		character:PivotTo(spawnPart.CFrame + Vector3.yAxis * 3)
	end
	for count = 3, 1, -1 do
		remote:FireClient(match.a, "Count", count)
		remote:FireClient(match.b, "Count", count)
		task.wait(1)
		if match.over then
			return
		end
	end
	match.live = true
	local started = os.clock()
	while match.live and not match.over and os.clock() - started < 30 do
		task.wait(0.1)
		if not alive(match.a) or not alive(match.b) then
			match.live = false
		end
	end
	match.live = false
end

local function run(a: Player, b: Player, arena: Model)
	local match: Match = { a = a, b = b, score = { [a] = 0, [b] = 0 }, live = false, over = false }
	matchOf[a], matchOf[b] = match, match
	arena:SetAttribute("Busy", true)
	local rounds = 0
	while not match.over and rounds < WIN * 3 do
		rounds += 1
		playRound(match, arena)
		local aliveA = alive(a)
		local aliveB = alive(b)
		local winner = if aliveA and not aliveB then a elseif aliveB and not aliveA then b else nil
		if winner and not match.over then
			match.score[winner] += 1
			if match.score[winner] >= WIN then
				finish(match, winner)
			end
		end
		task.wait(1)
	end
	finish(match, nil)
	arena:SetAttribute("Busy", false)
end

remote.OnServerEvent:Connect(function(player: Player, weapon: unknown, direction: unknown)
	local match = matchOf[player]
	if not match or not match.live or (weapon ~= "Gun" and weapon ~= "Knife") then
		return
	end
	if typeof(direction) ~= "Vector3" or direction ~= direction or math.abs(direction.Magnitude - 1) > 0.01 then
		return
	end
	local character = alive(player)
	local head = character and character:FindFirstChild("Head")
	local now = os.clock()
	local gap = if weapon == "Gun" then GUN_GAP else KNIFE_GAP
	if not character or not head or not head:IsA("BasePart") or now - (lastAttack[player] or 0) < gap then
		return
	end
	lastAttack[player] = now
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { character }
	local reach = if weapon == "Gun" then 300 else 8
	local hit = workspace:Raycast(head.Position, direction * reach, params)
	local other = if player == match.a then match.b else match.a
	local target, humanoid = alive(other)
	if hit and target and humanoid and hit.Instance:IsDescendantOf(target) then
		match.live = false
		humanoid.Health = 0
	end
end)

-- Challenge pads: two players standing on an idle arena's pads start a match.
local function occupant(pad: Instance?): Player?
	if pad and pad:IsA("BasePart") then
		for _, player in Players:GetPlayers() do
			local character = alive(player)
			if character and not matchOf[player] and (character:GetPivot().Position - pad.Position).Magnitude < 5 then
				return player
			end
		end
	end
	return nil
end

Players.PlayerRemoving:Connect(function(player)
	local match = matchOf[player]
	if match then
		finish(match, if player == match.a then match.b else match.a)
	end
	lastAttack[player] = nil
end)

while true do
	task.wait(0.5)
	for _, arena in workspace:WaitForChild("Arenas"):GetChildren() do
		if arena:IsA("Model") and not arena:GetAttribute("Busy") then
			local a, b = occupant(arena:FindFirstChild("Pad1")), occupant(arena:FindFirstChild("Pad2"))
			if a and b and a ~= b then
				task.spawn(run, a, b, arena)
			end
		end
	end
end
```

The knife here is a short stab. A thrown knife is in `references/design.md`. Turn `Players.CharacterAutoLoads` off only if your lobby loads characters itself.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Arena | 60 to 90 studs long, with 2 or 3 cover pieces |
| Gun cooldown | 1.4 s after a miss |
| Thrown knife speed | 100 studs/s |
| Rounds to win | 5 |
| Coins per win, per loss | 25 and 10 |

## Map and interface

- Symmetrical arenas, or swap sides each round.
- Keep backgrounds calm so players stand out.
- Show score, round, cooldown and opponent name. Put pads for 1v1 to 4v4 in one visible row.

## Money

Skins are the main product: knives, guns, throw trails and kill effects, plus double coins and VIP, as `references/games.md` shows. A skin must not change hit size or speed. Random skin cases follow `roblox-paid-random-items`, and trading needs `roblox-trading`.

## Common mistakes

- Long waits between duels.
- A shot with no tracer or sound, so deaths look random.
- Abilities that cannot be seen coming.
- Rewards that let two friends trade wins forever.

## Test before launch

- Leave in the countdown, mid round and on the winning hit.
- Attack before the round, after death and from the lobby.
- Play with 200 ms delay against someone with none.

## Related skills

`roblox-round-system`, `roblox-teleport-matchmaking`, `roblox-melee-combat`, `roblox-guns-hitscan`, `roblox-anti-cheat`, `roblox-content-policy`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Input](https://create.roblox.com/docs/input)
