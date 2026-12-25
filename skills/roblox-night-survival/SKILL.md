---
name: roblox-night-survival
description: Build a survive the nights game with a day and night cycle, a camp fire, scavenging, growing night threats and co-op roles. Use for forest camping horror, 99 nights style survival and hideouts.
license: MIT
metadata:
  category: games-survival
---

# Survive the nights

Day is for greed, night is for fear. The player decides how far to go from safety and whether there is time to get back.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Data, threats and controls are in `references/design.md`.

## Core loop

1. Morning: see what the night damaged.
2. Leave camp to gather wood, food and parts.
3. Bring it back before dark.
4. Spend it on fire, walls, tools and beds.
5. Night: stay in the light and hold off what comes.
6. Count one more night, then go farther.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Forest camp | Exploring with friends | Fire, map secrets, a stalker |
| Cozy home by day | Decorating a shelter | Furniture that also protects |
| Moving hideout | Stops on a journey | Arrivals and departures |
| Raft or island | Expanding a tiny base | Building and resources |
| Home invaders | Guarding doors | Visitors and checks (`roblox-bunker-paranoia`) |

Invent your own creature. A common recipe is one thing players cannot kill, which the light holds back, plus smaller threats they can fight.

## Build order

1. A fire that shrinks, wood that refills it, and darkness that hurts. Is walking out scary?
2. The clock and one creature.
3. A bag limit, so trips have to be planned.
4. Camp upgrades that widen the light and add a bed or workbench.
5. One or two places worth a long trip.
6. Downed and revive, then roles or classes.
7. Saved rewards between runs (`roblox-player-data`).

## The key system

The server runs one clock and one fire. Night drains warmth from anyone outside the light, and the light grows with fuel and camp level. Clients read attributes to draw the sky, the glow and the meters.

```luau
-- ServerScriptService/Nights.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local DAY, NIGHT, TICK = 150, 90, 1
local MAX_FUEL, BURN, WOOD_VALUE, ADD_REACH = 200, 1, 25, 10

local camp = workspace:WaitForChild("Campfire") :: Model

local addFuel = Instance.new("RemoteEvent")
addFuel.Name = "AddWood"
addFuel.Parent = ReplicatedStorage

local world = Instance.new("Configuration")
world.Name = "NightState"
world.Parent = ReplicatedStorage

local fuel, night, isNight, timeLeft = 100, 1, false, DAY
local warmth: { [Player]: number } = {}

local function lightRadius(): number
	if fuel <= 0 then
		return 0
	end
	local level = (camp:GetAttribute("Level") :: number?) or 1
	return 16 + level * 6 + fuel / 10
end

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

addFuel.OnServerEvent:Connect(function(player: Player)
	local root = rootOf(player)
	local wood = (player:GetAttribute("Wood") :: number?) or 0
	if not root or wood < 1 or fuel > MAX_FUEL - WOOD_VALUE then
		return
	end
	if (root.Position - camp:GetPivot().Position).Magnitude > ADD_REACH then
		return
	end
	player:SetAttribute("Wood", wood - 1) -- your gathering script grants wood
	fuel += WOOD_VALUE
end)

local function chill(player: Player)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = rootOf(player)
	if not humanoid or humanoid.Health <= 0 or not root then
		warmth[player] = 100
		return
	end
	local inLight = (root.Position - camp:GetPivot().Position).Magnitude <= lightRadius()
	local change = if not isNight or inLight then 10 else -5
	local value = math.clamp((warmth[player] or 100) + change * TICK, 0, 100)
	warmth[player] = value
	player:SetAttribute("Warmth", value)
	if value <= 0 then
		humanoid:TakeDamage(8 * TICK)
	end
end

local function step()
	timeLeft -= TICK
	if timeLeft <= 0 then
		if isNight then
			night += 1
		end
		isNight = not isNight
		timeLeft = if isNight then NIGHT else DAY
	end
	fuel = math.max(fuel - BURN * (if isNight then 1 else 0.3) * TICK, 0)
	for _, player in Players:GetPlayers() do
		chill(player)
	end
	world:SetAttribute("Night", night)
	world:SetAttribute("IsNight", isNight)
	world:SetAttribute("TimeLeft", timeLeft)
	world:SetAttribute("Radius", lightRadius())
end

Players.PlayerRemoving:Connect(function(player)
	warmth[player] = nil
end)

task.spawn(function()
	while true do
		task.wait(TICK)
		step()
	end
end)
```

Your creature script reads `IsNight`, `Night` and `Radius`. It should circle the edge of the light, hunt stragglers and give a clear sound before it strikes. Add a run reset when everyone is down.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Day | 2 to 3 minutes |
| Night | 60 to 100 s |
| First scare | Night 1, seen but not reached |
| First real threat | Night 2 or 3 |
| Full fire | Lasts a whole night and a bit more |
| Bag | 5 to 10 items at first |
| Goal | A named finish, such as night 30, plus endless mode |

A goal of 99 nights is long. Make sure players can leave and still feel they earned something.

## Map and interface

- The fire is the compass. Make its light and smoke visible far away.
- Show night number, time until dark, warmth and hunger if you use it.
- Warn 20 seconds before nightfall with sound and sky.
- Put richer loot farther out, with a landmark at each site.
- Mark downed friends.

## Money

Passes seen in `references/games.md` include bag or item limits, starting packs, cosmetic lights and colors, extra gems, decoration passes, revives and movement items. Decoration and classes earned through play are safe choices. Selling revives or weapons softens fear for buyers, so cap revives per night and show it. Paid random classes follow `roblox-paid-random-items`.

## Common mistakes

- Nights where players only stand still.
- Days that become a long walk with nothing to find.
- Hunger bars that nag every minute.
- A late joiner who has nothing to do.
- A monster that can get stuck on a fence.

## Test before launch

- Spam the wood remote and add from far away.
- Play night one solo and with a full server.
- Leave with all the wood. Is the run still possible?
- Watch a 40 minute session for server slowdown.
- Play in the dark on a dim phone screen.

## Related skills

`roblox-weather-daynight`, `roblox-enemy-ai`, `roblox-npc-pathfinding`, `roblox-inventory`, `roblox-crafting`, `roblox-horror`, `roblox-lighting`

## Official docs

- [Lighting](https://create.roblox.com/docs/environment/lighting)
- [Attributes](https://create.roblox.com/docs/studio/properties#instance-attributes)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
