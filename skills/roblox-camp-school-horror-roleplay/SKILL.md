---
name: roblox-camp-school-horror-roleplay
description: Build themed night roleplay at a summer camp, sleepover or night school with day and night phases, safe light, campfire fuel, gentle scares, a visitor character and comfort settings. Use for spooky social games.
license: MIT
metadata:
  category: games-roleplay
---

# Themed night roleplay

Night games begin friendly. Players cook, chat and pick bunks, and because the place feels safe, the first strange noise matters. The group, not the monster, is the reason to stay.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Scare design, roles and comfort are in `references/design.md`. For chase horror, read `roblox-night-survival` or `roblox-anomaly`.

## Core loop

1. Arrive and choose a role: camper, counselor, guide.
2. Spend the day on tasks that prepare for night.
3. Evening gathers everyone for a story.
4. Night brings events that the group handles together.
5. Morning reveals what happened and rewards teamwork.

One day and night should last 10 to 15 minutes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Summer camp roleplay | Friends, cabins, stories | Props, seating, mood |
| Sleepover mystery | Something slightly wrong | Subtle changes, clues |
| Night school | Exploring after hours | Lighting, locked rooms |
| Camp and survive | Keeping the fire going | Gathering, shared danger |
| Night shift | Rules and suspicious visitors | See `roblox-anomaly` |

## Build order

1. One clearing, one fire, a day and night change. Is sitting there nice?
2. Fire fuel and a safe circle.
3. One visitor behavior.
4. Three night events and a morning summary.
5. Comfort settings and moderation tools.
6. Saved badges and cosmetics (`roblox-player-data`).

## The key system

The server owns the phase and the campfire. At night, players outside the fire's light slowly lose courage. At zero they wake in the cabin, unharmed. The fire shrinks as fuel burns, and adding wood widens it again.

```luau
-- ServerScriptService/NightDirector.server.luau
local Players = game:GetService("Players")

local PHASES = {
	{ name = "Day", seconds = 300 },
	{ name = "Evening", seconds = 90 },
	{ name = "Night", seconds = 240 },
}
local MAX_FUEL, MIN_RADIUS, MAX_RADIUS = 100, 8, 40

local fire = workspace:WaitForChild("Campfire") :: BasePart
local bunk = workspace:WaitForChild("Bunk") :: BasePart
local prompt = fire:WaitForChild("AddWood") :: ProximityPrompt

local fuel = 60
local courage: { [Player]: number } = {}

local function radius(): number
	return MIN_RADIUS + (MAX_RADIUS - MIN_RADIUS) * fuel / MAX_FUEL
end

prompt.Triggered:Connect(function(player)
	local wood = tonumber(player:GetAttribute("Wood")) or 0
	if wood < 1 or fuel > MAX_FUEL - 10 then
		return
	end
	player:SetAttribute("Wood", wood - 1)
	fuel += 10
end)

local function tickNight(seconds: number)
	fuel = math.max(fuel - 0.4 * seconds, 0)
	local safe = radius()
	for _, player in Players:GetPlayers() do
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if not character or not root or not root:IsA("BasePart") then
			continue
		end
		local level = courage[player] or 100
		local lit = (root.Position - fire.Position).Magnitude <= safe
		level = math.clamp(level + (if lit then 8 else -4) * seconds, 0, 100)
		if level <= 0 then
			character:PivotTo(bunk.CFrame + Vector3.new(0, 4, 0))
			level = 60
		end
		courage[player] = level
		player:SetAttribute("Courage", math.floor(level))
	end
end

local function runPhase(name: string, seconds: number)
	workspace:SetAttribute("Phase", name)
	workspace:SetAttribute("PhaseEndsAt", workspace:GetServerTimeNow() + seconds)
	local left = seconds
	while left > 0 do
		local step = task.wait(1)
		left -= step
		if name == "Night" then
			tickNight(step)
		end
		workspace:SetAttribute("SafeRadius", radius())
	end
end

Players.PlayerRemoving:Connect(function(player)
	courage[player] = nil
end)

while true do
	table.clear(courage)
	for _, phase in PHASES do
		runPhase(phase.name, phase.seconds)
	end
end
```

Clients read `SafeRadius` to size the light and `Courage` to fade sound and color gently. Give wood from a gathering script on the server. Use several fires for large servers.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Day, evening, night | 5, 1.5 and 4 minutes |
| Courage lost in the dark | About 25 seconds from full |
| Fire burn | A full fire lasts about 4 minutes |
| Scare events per night | 2 to 4, with calm between |
| Server size | 8 to 20 |

## Map and interface

- Keep cabins, fire and hall close, with a visible path between.
- Show the phase and time left. Hide numbers for courage and show it as a candle icon.
- Make night dark but readable. Players must see their friends.

## Money

Listed games sell radios, megaphones, outfits, editor limits, decoration and convenience. Sell lanterns styles, pajamas and cabin decor. Never sell safety that leaves free players as the only targets.

## Common mistakes

- Constant jumpscares that stop being scary.
- Night so dark that phones show nothing.
- A visitor that targets one player again and again.
- Adult strangers or romance in a setting with young characters.
- Stories copied from real crimes or tragedies.

## Test before launch

- Join at night and check the phase and light.
- Trigger the fire prompt with no wood.
- Reset the character during the night.
- Play with sound off and with reduced effects on.

## Related skills

`roblox-horror`, `roblox-night-survival`, `roblox-weather-daynight`, `roblox-lighting`, `roblox-moderation-bans`, `roblox-content-policy`

## Official docs

- [Lighting](https://create.roblox.com/docs/environment/lighting)
- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
