---
name: roblox-school-roleplay
description: Build a school roleplay game with a bell timetable, limited staff roles, classrooms, attendance, clubs and moderation. Use for high school, academy, boarding school or magic school roleplay.
license: MIT
metadata:
  category: games-roleplay
---

# School roleplay

A school gives strangers a reason to meet at the same place at the same time. The bell does the work of a quest giver: it says where to go now, while leaving players free to ignore it and make their own story.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Roles, lesson design and moderation are in `references/design.md`.

## Core loop

1. Arrive, pick a role and dress for it.
2. The bell names the next period and a room.
3. Go there, or skip it and get into trouble the game allows.
4. Do one short class activity and collect credit.
5. At break, meet friends, visit the shop or join a club.
6. Spend credit on outfits, a locker, a dorm room or staff unlocks.

A full day should last 12 to 20 minutes so a visitor sees every period once.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Open social school | Chatting, outfits, cliques | Seating, emotes, private corners in plain sight |
| Timetable school | A day that has a shape | The bell, signs, class activities |
| Teacher job | Running a room | Register, marking, student reactions |
| Sneak and skip | Fooling the staff | Sightlines, hiding places, fair catches |
| Magic or specialist academy | Learning a skill in class | The skill itself, visible progress |

## Build order

1. One hallway, two classrooms and a bell that changes rooms. Do testers walk to class on their own?
2. Student and teacher roles with a limit on staff (`roblox-collision-groups` only if doors need it).
3. Attendance and one class activity.
4. Cafeteria, lockers and two clubs.
5. Saved wardrobe and credit (`roblox-player-data`).
6. Filtered names for clubs or nicknames (`roblox-text-filtering`) and report tools (`roblox-moderation-bans`).

## The key system

The server owns the clock, hands out the few staff seats and pays attendance only to players who stayed in the right room for most of the period. Each room is a part in `workspace.Rooms` named after the period, such as `Math`.

```luau
-- ServerScriptService/SchoolDay.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Period = { name: string, room: string?, seconds: number }

local TIMETABLE: { Period } = {
	{ name = "Arrival", seconds = 60 },
	{ name = "Math", room = "Math", seconds = 150 },
	{ name = "Break", seconds = 90 },
	{ name = "Science", room = "Science", seconds = 150 },
	{ name = "Lunch", room = "Cafeteria", seconds = 120 },
	{ name = "Clubs", seconds = 150 },
}
local STAFF_LIMIT: { [string]: number } = { Teacher = 3, Nurse = 1, Principal = 1 }
local SAMPLE = 5 -- seconds between attendance checks
local NEEDED = 0.6 -- share of samples spent in the room

local roleRemote = Instance.new("RemoteEvent")
roleRemote.Name = "ChooseRole"
roleRemote.Parent = ReplicatedStorage

local rooms = workspace:WaitForChild("Rooms")
local roleOf: { [Player]: string } = {}
local lastChange: { [Player]: number } = {}

local function count(role: string): number
	local total = 0
	for _, current in roleOf do
		if current == role then
			total += 1
		end
	end
	return total
end

roleRemote.OnServerEvent:Connect(function(player: Player, wanted: unknown)
	if typeof(wanted) ~= "string" then
		return
	end
	local now = os.clock()
	if now - (lastChange[player] or -10) < 10 then
		return
	end
	local limit = STAFF_LIMIT[wanted]
	if wanted ~= "Student" and not limit then
		return
	end
	if limit and roleOf[player] ~= wanted and count(wanted) >= limit then
		return
	end
	lastChange[player] = now
	roleOf[player] = wanted
	player:SetAttribute("Role", wanted)
end)

local function isInside(player: Player, room: BasePart): boolean
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return false
	end
	local offset = room.CFrame:PointToObjectSpace(root.Position)
	local half = room.Size / 2
	return math.abs(offset.X) <= half.X and math.abs(offset.Y) <= half.Y and math.abs(offset.Z) <= half.Z
end

local function runPeriod(period: Period)
	local endsAt = workspace:GetServerTimeNow() + period.seconds
	workspace:SetAttribute("Period", period.name)
	workspace:SetAttribute("PeriodEndsAt", endsAt)
	local room = period.room and rooms:FindFirstChild(period.room)
	local seen: { [Player]: number } = {}
	local samples = math.floor(period.seconds / SAMPLE)
	for _ = 1, samples do
		task.wait(SAMPLE)
		if room and room:IsA("BasePart") then
			for _, player in Players:GetPlayers() do
				if isInside(player, room) then
					seen[player] = (seen[player] or 0) + 1
				end
			end
		end
	end
	task.wait(math.max(endsAt - workspace:GetServerTimeNow(), 0))
	for player, hits in seen do
		if player.Parent == Players and hits >= samples * NEEDED then
			local credit = tonumber(player:GetAttribute("Credit")) or 0
			player:SetAttribute("Credit", credit + 10)
		end
	end
end

Players.PlayerRemoving:Connect(function(player)
	roleOf[player] = nil
	lastChange[player] = nil
end)

while true do
	for _, period in TIMETABLE do
		runPeriod(period)
	end
end
```

Clients read `Period` and `PeriodEndsAt` and draw the countdown themselves, so no timer is sent every second. A role grants tools and doors, but never the power to force another player to sit, move or be silent.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Lesson length | 2 to 3 minutes |
| Break and lunch | 1.5 to 2 minutes |
| Walk between rooms | Under 20 seconds |
| Teacher seats | 1 for every 8 to 10 players |
| Credit per lesson | 10, first outfit item at 40 |
| Server size | 20 to 35 |

## Map and interface

- Build a loop hallway with classrooms on one side, so nobody gets lost.
- Show the period name, room and countdown in one small bar. Add an arrow to the room that players can turn off.
- Color each subject door and give it an icon, for players who read little.
- Leave empty spots that invite scenes, such as a rooftop garden, library nooks and a gym stage.

## Money

In the games listed, schools sell pets, roles such as nurse or security, vehicles, radios, seasonal props and VIP. Teacher games also sell chalk skins and a custom teacher name. Sell looks and props first. If you sell a staff role, keep free seats for it too, and give a paid teacher no power over other players. Filter any custom name.

## Common mistakes

- Lessons that ask players to stand still and watch for five minutes.
- Unlimited staff, so half the server is principal.
- Teacher tools that freeze, teleport or remove other players.
- Locked, private bedrooms or bathrooms. Do not build bathing or changing spaces at all.
- Dating features or romance prompts. Roblox roleplay for all ages must not include them.

## Test before launch

- Send a role request for an unknown role, a full role and ten requests in a second.
- Stand on the edge of a room and at another floor level. Credit should follow the rule exactly.
- Join halfway through a lesson and confirm the bar shows the right time.
- Fill every teacher seat, then have one teacher leave.
- Play with chat off. The day should still make sense.

## Related skills

`roblox-town-roleplay`, `roblox-moderation-bans`, `roblox-text-filtering`, `roblox-content-policy`, `roblox-avatar-appearance`, `roblox-player-data`

## Official docs

- [Player teams](https://create.roblox.com/docs/players/teams)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
