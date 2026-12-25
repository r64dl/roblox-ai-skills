---
name: roblox-open-world-crime
description: Build an open city cops and robbers game with wanted heat, robbery timers, carried loot, arrests, jail, escape and vehicles, kept suitable for all ages. Use for jailbreak style escapes, heist cities and police roleplay with progression.
license: MIT
metadata:
  category: games-action
---

# Open world cops and robbers

One city, two goals that collide. Robbers want to fill a bag and get it home. Police want to stop them on the way. The best moments happen between the vault and the hideout, when the money is real but not yet safe.

`references/games.md` lists real games with links, prices and thumbnail notes. `references/design.md` covers the map, jobs, police balance, vehicles, moderation and updates.

Keep it a cartoon caper. Alarms, chases and arrests work for every age. Avoid drugs, graphic violence, real gang names and real tragedies, answer the content questionnaire honestly, and read `roblox-content-policy`.

## Core loop

1. Choose a side: break rules or keep order.
2. Pick a job from the map.
3. Do the job while a timer and alarm expose you.
4. Escape with the loot, or get caught.
5. Bank it at a safe place.
6. Buy cars, tools and homes that open harder jobs.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Prison escape | Breaking out, simple roles | Guard routines and secret routes |
| City heists | Planning and big scores | Robbery variety and the getaway |
| Street life sim | Jobs, homes, social standing | Economy and safe zones |
| Police roleplay | Calls and teamwork | Tools, dispatch and moderation |
| Night burglary | Sneaking past residents | Sight and noise rules |

## Build order

1. One store, one robbery timer, one bank point. Is carrying the bag exciting?
2. Police team, arrest and jail with a short escape game.
3. Saved money (`roblox-player-data`).
4. A car (`roblox-vehicles`).
5. Three more jobs with different rules.
6. Map landmarks, shortcuts and a hideout.

## The key system

Loot has two states. **Carried** loot can be lost. **Banked** money is safe. The server runs the robbery timer, keeps the player inside the area, and moves loot only when its own distance checks pass.

```luau
-- ServerScriptService/Heists.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local Teams = game:GetService("Teams")

type Job = { seconds: number, loot: number, cooldown: number, stars: number }
type Run = { site: BasePart, endsAt: number }

local JOBS: { [string]: Job } = {
	Kiosk = { seconds = 8, loot = 200, cooldown = 90, stars = 1 },
	Vault = { seconds = 30, loot = 2000, cooldown = 420, stars = 3 },
}
local AREA, ARREST_RANGE, BAG_LIMIT, JAIL_SECONDS = 14, 8, 4000, 30

local remote = Instance.new("RemoteEvent")
remote.Name = "Heist"
remote.Parent = ReplicatedStorage

local sites = workspace:WaitForChild("JobSites")
local bank = workspace:WaitForChild("Hideout") :: BasePart
local runs: { [Player]: Run } = {}
local bags: { [Player]: number } = {}
local readyAt: { [BasePart]: number } = {}

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	return if root and root:IsA("BasePart") and humanoid and humanoid.Health > 0 then root else nil
end

local function isPolice(player: Player): boolean
	return player.Team ~= nil and player.Team == Teams:FindFirstChild("Police")
end

local function setBag(player: Player, amount: number, stars: number)
	bags[player] = amount
	player:SetAttribute("Bag", amount)
	player:SetAttribute("Stars", stars)
end

local function arrest(officer: Player, suspect: Player)
	local mine, theirs = rootOf(officer), rootOf(suspect)
	local stars = tonumber(suspect:GetAttribute("Stars")) or 0
	if not isPolice(officer) or isPolice(suspect) or stars < 1 or not mine or not theirs then
		return
	end
	if (mine.Position - theirs.Position).Magnitude > ARREST_RANGE then
		return
	end
	local reward = 100 * stars
	officer:SetAttribute("Cash", (tonumber(officer:GetAttribute("Cash")) or 0) + reward)
	runs[suspect] = nil
	setBag(suspect, 0, 0)
	suspect:SetAttribute("JailedUntil", workspace:GetServerTimeNow() + JAIL_SECONDS)
	local cell = workspace:FindFirstChild("JailCell")
	local character = suspect.Character
	if cell and cell:IsA("BasePart") and character then
		character:PivotTo(cell.CFrame + Vector3.yAxis * 3)
	end
	task.delay(JAIL_SECONDS, function()
		local exit = workspace:FindFirstChild("JailExit")
		local current = suspect.Character
		if suspect.Parent and current == character and current and exit and exit:IsA("BasePart") then
			current:PivotTo(exit.CFrame + Vector3.yAxis * 3)
		end
	end)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	if typeof(value) ~= "Instance" then
		return
	end
	if action == "Arrest" and value:IsA("Player") then
		arrest(player, value)
		return
	end
	local root = rootOf(player)
	local jailed = (tonumber(player:GetAttribute("JailedUntil")) or 0) > workspace:GetServerTimeNow()
	if action ~= "Rob" or not root or jailed or isPolice(player) or runs[player] then
		return
	end
	if not value:IsA("BasePart") or value.Parent ~= sites then
		return
	end
	local job = JOBS[value.Name]
	local now = os.clock()
	if not job or now < (readyAt[value] or 0) or (root.Position - value.Position).Magnitude > AREA then
		return
	end
	if (bags[player] or 0) >= BAG_LIMIT then
		return
	end
	readyAt[value] = now + job.cooldown
	local run: Run = { site = value, endsAt = now + job.seconds }
	runs[player] = run
	setBag(player, bags[player] or 0, math.max(job.stars, tonumber(player:GetAttribute("Stars")) or 0))
	remote:FireAllClients("Alarm", value)
end)

task.spawn(function()
	while true do
		task.wait(0.25)
		for player, run in runs do
			local root = rootOf(player)
			if not root or (root.Position - run.site.Position).Magnitude > AREA then
				runs[player] = nil
				remote:FireClient(player, "Failed")
			elseif os.clock() >= run.endsAt then
				runs[player] = nil
				local job = JOBS[run.site.Name]
				local amount = math.min(BAG_LIMIT, (bags[player] or 0) + job.loot)
				setBag(player, amount, tonumber(player:GetAttribute("Stars")) or job.stars)
			end
		end
		for player, amount in bags do
			local root = rootOf(player)
			if amount > 0 and not root then
				setBag(player, 0, 0) -- defeated, so the carried loot is gone
			elseif amount > 0 and root and not runs[player] and (root.Position - bank.Position).Magnitude < AREA then
				player:SetAttribute("Cash", (tonumber(player:GetAttribute("Cash")) or 0) + amount)
				setBag(player, 0, 0)
			end
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	runs[player], bags[player] = nil, nil
end)
```

The sample assumes a team named `Police`, parts in `JobSites` named after jobs, and parts called `Hideout`, `JailCell` and `JailExit`. A positive bag is lost on leaving, which also blocks escaping arrest by rejoining as long as you never save carried loot. A cheater can move their own character, so add speed and teleport checks before banking (`roblox-anti-cheat`).

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Small job | 8 s, 90 s cooldown |
| Big job | 30 s, 7 min cooldown, 10 times the loot |
| Drive to hideout | 40 to 90 s, the chase window |
| Jail | 30 s, shorter with a successful escape |
| Police share of players | Up to a third |
| Server size | 20 to 30 |

## Map and interface

- Put jobs far from hideouts so there is always a journey.
- Give every chase at least two exits, plus a rooftop, tunnel or water route.
- Alarms show on the police map as an area first, then more precisely.
- Show carried loot, stars and cooldowns. Everything else can wait for a menu.

## Money

Games checked here sell bigger bags, garage space, vehicle extras, radios, police or criminal role access, cash and experience multipliers, and starter packs. Bag size and income multipliers change balance, so keep them modest. Selling weapons that dominate the street drives away free players.

## Common mistakes

- Police with nothing to do between alarms.
- Arrests with no range or stars check, which invites harassment.
- Losing banked money, which makes players quit.
- A huge map with three things in it.
- New players attacked at spawn.

## Test before launch

- Rob, walk out, die, leave and switch team mid timer.
- Arrest an innocent player and arrest from far away.
- Bank while jailed.
- Watch a new player find their first job without help.

## Related skills

`roblox-vehicles`, `roblox-player-data`, `roblox-economy-balance`, `roblox-anti-cheat`, `roblox-streaming`, `roblox-content-policy`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
