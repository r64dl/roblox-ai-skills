---
name: roblox-facility-roleplay
description: Build facility, containment, prison or asylum roleplay with clearance keycards, lockdowns, teams with different goals, breaches and fair capture rules. Use for secret lab or anomaly containment games.
license: MIT
metadata:
  category: games-roleplay
---

# Facility and containment roleplay

A facility is a building made of permissions. Guards, researchers and detainees see the same corridor, and each can open different doors. The story comes from who gets where, and what happens when a door that should stay shut opens.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Teams, breaches and capture rules are in `references/design.md`.

## Core loop

1. Join a team and spawn in its wing.
2. Do the team job: patrol, run a test or plan an exit.
3. Earn clearance, find a card or find a route.
4. A breach or riot breaks the routine.
5. Contain it or escape before the lockdown ends.
6. Get paid, then respawn or switch teams.

A full cycle from calm to breach to calm should take 8 to 15 minutes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Open site roleplay | Staff and test subjects improvising | Clearance, rooms with a purpose |
| Guards and escapers | A clear contest | Routes, fair capture, reset |
| Containment work | Procedure and danger | Creatures with rules to learn |
| Creature collection | Finding forms in a site | Hiding spots and a catalog |
| Round hunt | Short tense matches | See `roblox-killer-vs-survivors` |

## Build order

1. Three rooms, two clearance levels, one door script.
2. Two teams with different spawns and one goal each.
3. Lockdown, alarm and reset.
4. One original creature with one readable rule.
5. Capture and release with time limits.
6. Saved unlocks (`roblox-player-data`).

## The key system

Doors ask the server. Clearance comes from the server's team table and carried cards, and a lockdown overrides everything except the security team. Each door is a model in `workspace.Doors` with a `PrimaryPart`, a `ProximityPrompt` inside it and a `Level` attribute.

```luau
-- ServerScriptService/Doors.server.luau
local Players = game:GetService("Players")

local BASE_LEVEL: { [string]: number } = { Detainee = 0, Researcher = 2, Security = 3, Director = 4 }
local OPEN_SECONDS, REACH = 4, 12

local lockdownUntil = 0
local opened: { [Model]: boolean } = {}
local lastUse: { [Player]: number } = {}

local function clearance(player: Player): number
	local role = player:GetAttribute("Role")
	local level = if typeof(role) == "string" then BASE_LEVEL[role] or 0 else 0
	local card = tonumber(player:GetAttribute("CardLevel")) or 0
	return math.max(level, card)
end

local function setOpen(door: Model, open: boolean)
	for _, part in door:GetDescendants() do
		if part:IsA("BasePart") then
			part.CanCollide = not open
			part.Transparency = if open then 0.8 else 0
		end
	end
end

local function tryOpen(player: Player, door: Model)
	local now = os.clock()
	if opened[door] or now - (lastUse[player] or 0) < 0.5 then
		return
	end
	lastUse[player] = now
	local center = door.PrimaryPart
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not center or not root or not root:IsA("BasePart") or not humanoid or humanoid.Health <= 0 then
		return
	end
	if (root.Position - center.Position).Magnitude > REACH or player:GetAttribute("Detained") then
		return
	end
	if now < lockdownUntil and player:GetAttribute("Role") ~= "Security" then
		return
	end
	if clearance(player) < (tonumber(door:GetAttribute("Level")) or 0) then
		return
	end
	opened[door] = true
	setOpen(door, true)
	task.delay(OPEN_SECONDS, function()
		setOpen(door, false)
		opened[door] = nil
	end)
end

local function lockdown(seconds: number)
	lockdownUntil = math.max(lockdownUntil, os.clock() + seconds)
	workspace:SetAttribute("LockdownEndsAt", workspace:GetServerTimeNow() + seconds)
end

local function register(door: Instance)
	if not door:IsA("Model") then
		return
	end
	local prompt = door:FindFirstChildWhichIsA("ProximityPrompt", true)
	if prompt then
		prompt.Triggered:Connect(function(player)
			tryOpen(player, door)
		end)
	end
end

local doors = workspace:WaitForChild("Doors")
for _, door in doors:GetChildren() do
	register(door)
end
doors.ChildAdded:Connect(register)

local alarm = workspace:WaitForChild("Alarm")
alarm:GetAttributeChangedSignal("Triggered"):Connect(function()
	if alarm:GetAttribute("Triggered") then
		lockdown(90)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	lastUse[player] = nil
end)
```

Set `Role` and `CardLevel` only on the server. A dropped card should clear `CardLevel` from its owner and appear as a pickup, so theft is part of play. Always build a way out of every room, so a shut door can never trap a player for good.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Clearance levels | 0 to 4 |
| Detainees to guards | About 3 to 1 |
| Lockdown | 60 to 90 seconds, then at least 3 minutes before another |
| Detention | 45 seconds or a short task to get out |
| Spawn protection | 5 seconds |

## Map and interface

- Color floor stripes by clearance so routes can be read without a map.
- Paint the level on every door and flash it when refused.
- Show team, goal and lockdown countdown, and nothing else.
- Give escapers two or three routes, each with a different risk.

## Money

Listed games sell weapons or tools, extra teams and access, night vision, outfits, boomboxes, speed and higher creature chances. Keep every team winnable for free players. A bought weapon at spawn ruins roleplay for everyone else, so sell looks and comfort first.

## Common mistakes

- Guards who attack detainees with no reason.
- A breach every two minutes, so there is never a routine to break.
- Cards given only to payers.
- Spawn areas that other teams can reach.
- Creatures or names copied from a wiki or another game without checking the license.

## Test before launch

- Trigger a prompt from far away with an exploit script, while detained and while dead.
- Fire the alarm twice and check the countdown.
- Leave while holding a card.
- Watch a new detainee for five minutes. Did they have something to try?

## Related skills

`roblox-killer-vs-survivors`, `roblox-collision-groups`, `roblox-moderation-bans`, `roblox-content-policy`, `roblox-enemy-ai`, `roblox-horror`

## Official docs

- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
- [Teams](https://create.roblox.com/docs/players/teams)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
