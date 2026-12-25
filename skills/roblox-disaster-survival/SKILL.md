---
name: roblox-disaster-survival
description: Build a disaster survival game with warnings, readable hazards, shelter rules, rising floods, maps and short rounds. Use for natural disasters, rising lava, tsunami escape and build to survive games.
license: MIT
metadata:
  category: games-survival
---

# Disaster survival

Everyone faces the same danger and works out where to stand. A good death makes the player say "I should have gone higher", not "what hit me?"

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Hazard data, maps and controls are in `references/design.md`.

## Core loop

1. Intermission in a safe lobby.
2. A map appears and players spread out.
3. A warning gives a hint: wind, sirens, a darkening sky.
4. The hazard arrives and changes the map.
5. Survivors are counted and paid.
6. Next round within seconds.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Random disasters | Surprise and reading clues | Distinct warnings, destructible maps |
| Rising floor | Climbing under pressure | Level design, steady speed |
| Build to survive | Testing a shelter | Building tools, damage to blocks |
| Run from the wave | A sprint with risk and reward | Safe pockets, loot placement |
| Stop the disaster | Shaping walls and trenches | Clear flow rules |

Invent your hazards and keep them cartoon or natural in feel. Do not recreate a real event where people died.

## Build order

1. One map and one rising water part. Is climbing tense?
2. Warning, hazard and result, on a loop (`roblox-round-system`).
3. A second hazard that needs the opposite answer, such as going inside instead of up.
4. Three maps with different heights and shelters.
5. Saved survivals and a small shop (`roblox-player-data`).
6. Spectating and late join.
7. Combined disasters for veterans.

## The key system

The server owns the hazard schedule and decides who is exposed. Each hazard is one rule that answers "is this spot dangerous now?", based on height or cover. That is cheaper and fairer than relying on falling debris touching players.

```luau
-- ServerScriptService/Disasters.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Hazard = {
	name: string,
	hint: string,
	damage: number, -- per tick
	exposed: (root: BasePart, elapsed: number, map: Model) -> boolean,
}

local TICK, WARNING, DURATION = 0.5, 8, 40

local function hasRoof(root: BasePart, map: Model): boolean
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = { map }
	return workspace:Raycast(root.Position, Vector3.yAxis * 40, params) ~= nil
end

local HAZARDS: { Hazard } = {
	{
		name = "Flood",
		hint = "The drains are bubbling.",
		damage = 10,
		exposed = function(root: BasePart, elapsed: number, map: Model): boolean
			local base = map:GetAttribute("GroundY")
			local ground = if typeof(base) == "number" then base else 0
			return root.Position.Y < ground + math.min(elapsed * 1.2, 36)
		end,
	},
	{
		name = "Hail",
		hint = "The sky is turning white.",
		damage = 6,
		exposed = function(root: BasePart, _elapsed: number, map: Model): boolean
			return not hasRoof(root, map)
		end,
	},
}

local state = Instance.new("RemoteEvent")
state.Name = "Disaster"
state.Parent = ReplicatedStorage

local rng = Random.new()
local lastIndex = 0

local function pick(): Hazard
	local index = rng:NextInteger(1, #HAZARDS - (if lastIndex > 0 then 1 else 0))
	if lastIndex > 0 and index >= lastIndex then
		index += 1 -- never the same hazard twice in a row
	end
	lastIndex = index
	return HAZARDS[index]
end

local function runRound(map: Model, playing: { Player })
	local hazard = pick()
	local alive: { [Player]: Humanoid } = {}
	for _, player in playing do
		local character = player.Character
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if humanoid and humanoid.Health > 0 then
			alive[player] = humanoid
		end
	end
	state:FireAllClients("Warning", hazard.hint, WARNING)
	task.wait(WARNING)
	local start = workspace:GetServerTimeNow()
	state:FireAllClients("Start", hazard.name, start, DURATION)
	while workspace:GetServerTimeNow() - start < DURATION and next(alive) do
		local elapsed = workspace:GetServerTimeNow() - start
		for player, humanoid in alive do
			local root = humanoid.RootPart
			if player.Parent ~= Players or player.Character ~= humanoid.Parent or humanoid.Health <= 0 or not root then
				alive[player] = nil -- left, respawned or died
			elseif hazard.exposed(root, elapsed, map) then
				humanoid:TakeDamage(hazard.damage)
			end
		end
		task.wait(TICK)
	end
	for player, humanoid in alive do
		if player.Parent == Players and player.Character == humanoid.Parent and humanoid.Health > 0 then
			local total = tonumber(player:GetAttribute("Survivals")) or 0
			player:SetAttribute("Survivals", total + 1)
		end
	end
	state:FireAllClients("End")
end

local start = Instance.new("BindableFunction")
start.Name = "RunDisaster" -- the round script invokes this after loading a map
start.OnInvoke = runRound
start.Parent = game:GetService("ServerStorage")
```

Clients draw the water, hail and sky from the start time, so effects match the damage without streaming positions. `TakeDamage` respects a `ForceField`, so remove spawn protection before the hazard begins.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Intermission | 10 to 15 s |
| Warning | 6 to 10 s |
| Hazard length | 30 to 60 s |
| Survivors per round | About 30 to 60% |
| Rising speed | Slower than a confident climber by a clear margin |
| Maps at launch | 5 |

## Map and interface

- Give every map high ground, cover and open space, so no spot beats all hazards.
- Show the hint in words and with an icon.
- A small list of who is still alive keeps spectators interested.
- Make hazard edges sharp: players must see where the water is.
- Unload the whole map and load a fresh copy each round.

## Money

Passes seen in `references/games.md` include fun gear such as balloons and coils, extra speed or jump, building blocks, workers, double earnings and cosmetics. Gear that helps survival is popular but keep it weaker than good choices, and remove it from any competitive board. Random crates follow `roblox-paid-random-items`.

## Common mistakes

- Instant deaths with no warning.
- Unanchored map debris falling forever and lagging the server.
- One safe spot that everyone learns.
- Long waits for eliminated players.
- Camera shake and flashing with no way to turn them down.

## Test before launch

- Run every hazard on every map and hunt for unbeatable spots.
- Respawn or leave mid-round. No free reward.
- Watch part count and server time during the most destructive round.
- Play on a phone at low graphics: can you still see the warning?

## Related skills

`roblox-round-system`, `roblox-weather-daynight`, `roblox-building`, `roblox-performance`, `roblox-events-cleanup`, `roblox-obby`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
