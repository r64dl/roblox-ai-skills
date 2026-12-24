---
name: roblox-round-system
description: Run lobby, intermission, voting, round and results loops for minigames and arena games. Use for round-based games, murder mystery, battle royale or minigame collections.
license: MIT
metadata:
  category: systems
---

# Round system

One server loop runs the whole match. Phase, end time and message are attributes that every client can read, including those who join late.

```luau
local Players = game:GetService("Players")
local ServerStorage = game:GetService("ServerStorage")
local MIN_PLAYERS, INTERMISSION, ROUND = 2, 20, 180
local alive: { [Player]: boolean } = {}

local function setPhase(name: string, seconds: number)
	workspace:SetAttribute("Phase", name)
	workspace:SetAttribute("PhaseEndsAt", workspace:GetServerTimeNow() + seconds)
end

local function countAlive(): number
	local total = 0
	for _ in alive do
		total += 1
	end
	return total
end

local function begin(map: Model)
	local spawns = map:FindFirstChild("Spawns") :: Folder
	local points = spawns:GetChildren()
	for index, player in Players:GetPlayers() do
		local character = player.Character
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if character and humanoid and humanoid.Health > 0 then
			alive[player] = true
			humanoid.Died:Once(function()
				alive[player] = nil
			end)
			local point = points[(index - 1) % #points + 1] :: BasePart
			character:PivotTo(point.CFrame + Vector3.new(0, 4, 0))
		end
	end
end

Players.PlayerRemoving:Connect(function(player)
	alive[player] = nil
end)

while true do
	setPhase("Waiting", 0)
	while #Players:GetPlayers() < MIN_PLAYERS do
		task.wait(1)
	end

	setPhase("Intermission", INTERMISSION)
	task.wait(INTERMISSION)
	if #Players:GetPlayers() < MIN_PLAYERS then
		continue
	end

	local maps = ServerStorage.Maps:GetChildren()
	local map = maps[math.random(#maps)]:Clone() :: Model
	map.Parent = workspace
	begin(map)

	setPhase("Round", ROUND)
	local deadline = os.clock() + ROUND
	while os.clock() < deadline and countAlive() > 1 do
		task.wait(0.25)
	end

	for player in alive do
		player:SetAttribute("Wins", (player:GetAttribute("Wins") or 0) + 1)
	end
	setPhase("Results", 6)
	task.wait(6)

	table.clear(alive)
	for _, player in Players:GetPlayers() do
		task.spawn(player.LoadCharacterAsync, player)
	end
	map:Destroy()
end
```

## Must handle

- Someone leaves, dies or resets at every phase. Dying early must not leave them as "alive".
- Everyone leaves in the middle of a round.
- An error in one round must not end the loop. Wrap the body in `xpcall` and always clean up.
- Late joiners: let them spectate, with a clear message.

## Keep people playing

- Intermission of 15 to 25 seconds, with something to do: voting, shop, a small obby.
- Eliminated players need a job: spectate, haunt, bet, or a side game.
- Results show personal progress (XP, coins, best score), not only the winner.
- Vote between 3 maps. Do not repeat the last one.

## Related skills

`roblox-teleport-matchmaking`, `roblox-level-design`, `roblox-oop-patterns`

## Official docs

- [Implement teams](https://create.roblox.com/docs/players/teams)
- [Teleport between places](https://create.roblox.com/docs/projects/teleport)
