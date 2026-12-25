---
name: roblox-medieval-kingdom
description: Build a medieval or fantasy kingdom roleplay with roles from peasant to monarch, jobs, decrees, guards, courts, castles and fair limits on power. Use for castle roleplay, royal towns and kingdom tycoons.
license: MIT
metadata:
  category: games-rpg
---

# Medieval and fantasy kingdoms

Players come for a society with rank in it. Someone wears the crown, someone bakes the bread and someone sneaks into the treasury. The design job is to make high roles exciting without making low roles miserable.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Jobs, succession, moderation and content are in `references/design.md`.

## Core loop

1. Choose a starting life: farmer, smith, squire, merchant.
2. Do the job and earn coins and standing.
3. Take part in the realm: market, tavern, tournament, feast.
4. React to the crown's decisions and to events.
5. Rise to a better role, or be chosen for one.
6. Decorate a home and build a reputation.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Social roleplay | Stories, costumes, homes | Poses, props and places |
| Climb the ranks | Peasant to monarch | Jobs and a fair path upward |
| Kingdom tycoon | A castle that keeps growing | Unlock pacing |
| Siege and army | Commanding soldiers | Unit control and defense |
| Fantasy races | Being a griffin, fairy or knight | Character forms |

## Build order

1. A square, a castle and a farm with one job each.
2. Coins and a market (`roblox-shop`, `roblox-player-data`).
3. Roles with costumes and one special action each.
4. The throne: claiming, a few decrees, a time limit.
5. Guards and a gentle jail.
6. Server events: harvest festival, tournament, raid.

## The key system

Power is a server table. It says who holds which role, what each role may do, and how long anyone can be held. Players cannot type a decree; they choose from a list, so nothing needs free text.

```luau
-- ServerScriptService/Realm.server.luau
-- workspace has parts named Throne and Cell, and a part named Release outside the jail.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local REIGN, JAIL_TIME, ARREST_COOLDOWN, IMMUNITY = 600, 45, 30, 240
local DECREES = { Feast = 180, Tournament = 240, Curfew = 90 }
local MAX_GUARDS = 4

local remote = Instance.new("RemoteEvent")
remote.Name = "Realm"
remote.Parent = ReplicatedStorage

local monarch: Player? = nil
local reignId = 0
local guards: { [Player]: boolean } = {}
local jailed: { [Player]: number } = {}
local safeUntil: { [Player]: number } = {}
local nextArrest: { [Player]: number } = {}
local decreeUntil = 0

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function place(name: string): BasePart
	return workspace:WaitForChild(name) :: BasePart
end

local function setRole(player: Player, role: string)
	if role == "Guard" then
		guards[player] = true
	else
		guards[player] = nil
	end
	player:SetAttribute("Role", role)
end

local function dethrone()
	local old = monarch
	monarch = nil
	reignId += 1
	workspace:SetAttribute("Monarch", nil)
	if old and old.Parent == Players then
		setRole(old, "Villager")
	end
	for guard in guards do
		setRole(guard, "Villager")
	end
end

local function claim(player: Player)
	local root = rootOf(player)
	if monarch or jailed[player] or not root then
		return
	end
	if (root.Position - place("Throne").Position).Magnitude > 10 then
		return
	end
	monarch = player
	reignId += 1
	local mine = reignId
	setRole(player, "Monarch")
	workspace:SetAttribute("Monarch", player.UserId)
	task.delay(REIGN, function()
		if reignId == mine then
			dethrone()
		end
	end)
end

local function release(player: Player)
	jailed[player] = nil
	safeUntil[player] = os.clock() + IMMUNITY
	local root = rootOf(player)
	if root and player.Character then
		player.Character:PivotTo(place("Release").CFrame + Vector3.new(0, 4, 0))
	end
end

local function arrest(guard: Player, target: Player)
	local now = os.clock()
	local a, b = rootOf(guard), rootOf(target)
	if not guards[guard] or target == guard or target == monarch or guards[target] then
		return
	end
	if jailed[target] or now < (safeUntil[target] or 0) or now < (nextArrest[guard] or 0) then
		return
	end
	if not a or not b or (a.Position - b.Position).Magnitude > 8 or not target.Character then
		return
	end
	nextArrest[guard] = now + ARREST_COOLDOWN
	local sentence = now + JAIL_TIME
	jailed[target] = sentence
	target.Character:PivotTo(place("Cell").CFrame + Vector3.new(0, 4, 0))
	remote:FireClient(target, "Jailed", JAIL_TIME)
	task.delay(JAIL_TIME, function()
		if jailed[target] == sentence then
			release(target)
		end
	end)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	if action == "Claim" then
		claim(player)
	elseif action == "Appoint" and player == monarch and typeof(value) == "Instance" and value:IsA("Player") then
		local count = 0
		for _ in guards do
			count += 1
		end
		if value ~= player and not jailed[value] and count < MAX_GUARDS then
			setRole(value, "Guard") -- also offer the player a way to decline
		end
	elseif action == "Decree" and player == monarch and typeof(value) == "string" then
		local length = (DECREES :: { [string]: number })[value]
		if length and os.clock() >= decreeUntil then
			decreeUntil = os.clock() + length
			workspace:SetAttribute("Decree", value)
			task.delay(length, function()
				workspace:SetAttribute("Decree", nil)
			end)
		end
	elseif action == "Resign" then
		if player == monarch then
			dethrone()
		else
			setRole(player, "Villager")
		end
	elseif action == "Arrest" and typeof(value) == "Instance" and value:IsA("Player") then
		arrest(player, value)
	end
end)

Players.PlayerAdded:Connect(function(player)
	setRole(player, "Villager")
	player.CharacterAdded:Connect(function()
		local sentence = jailed[player]
		if sentence then -- resetting does not escape the cell
			task.wait()
			local character = player.Character
			if character and jailed[player] == sentence then
				character:PivotTo(place("Cell").CFrame + Vector3.new(0, 4, 0))
			end
		end
	end)
end)

Players.PlayerRemoving:Connect(function(player)
	if player == monarch then
		dethrone()
	end
	guards[player], jailed[player], safeUntil[player], nextArrest[player] = nil, nil, nil, nil
end)
```

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Reign | 8 to 12 minutes, then the throne opens |
| Guards | No more than 1 per 6 players |
| Jail | 30 to 60 seconds, never longer than a toilet break |
| Immunity after jail | 4 minutes |
| Job cycle | 30 to 90 seconds per payment |
| Server event | Every 8 to 12 minutes |

## Map and interface

- Castle on the high point, market at the center, farms and forest at the edge.
- Show roles above heads with an icon and a word.
- Announce decrees with a banner that says what changes for you.

## Money

Games of this type mostly sell permanent noble or knight roles, horses, customization anywhere, hunger or thirst capacity, unit and theme packs and save slots. `references/games.md` lists real prices. A sold role should change costume and fun, not give free power to bother others.

## Common mistakes

- A monarch who can punish anyone at will.
- Peasants with nothing to do but wait.
- Guards who camp the spawn.
- Castles that look grand and have no rooms to use.

## Test before launch

- Two players claim the throne at once.
- The monarch leaves mid decree.
- Arrest a player who is resetting.
- Play a full session as only a farmer. Was it fun?

## Related skills

`roblox-social-features`, `roblox-moderation-bans`, `roblox-chat`, `roblox-content-policy`, `roblox-building`, `roblox-tycoon`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
