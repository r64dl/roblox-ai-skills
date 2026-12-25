---
name: roblox-emergency-services
description: Build police, fire, medical or rescue roleplay with a dispatch queue, call types, unit roles, scene work, civilians and fair enforcement rules. Use for patrol, firefighter, paramedic or lifeguard games.
license: MIT
metadata:
  category: games-roleplay
---

# Police, fire and emergency roleplay

The dispatch radio is the heart of this type. A call gives a team a shared reason to move, a place to go and a job that each role does differently.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Scenes, ranks and civilian play are in `references/design.md`.

## Core loop

1. Go on duty and choose a service.
2. A call appears with a type, a place and a priority.
3. Accept it and drive there.
4. Work the scene with a short job suited to your role.
5. Clear the call, get paid and gain rank.
6. Return, restock or patrol until the next one.

A call should take 2 to 5 minutes, and a quiet gap of 30 to 60 seconds lets players chat.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| City roleplay | Responders and civilians together | Rules, voice of each role, a believable map |
| Co-op shift sim | A crew against calls | Scene tasks that need two people |
| Single service | Depth in one job | Vehicles, gear and rank ladder |
| Dispatch desk | Choosing who to send | Readable map and call pressure |
| Outdoor rescue | Reaching people in trouble | Movement on snow or water |

## Build order

1. One station, one truck, one call type, gray boxes. Is the drive with sirens fun?
2. The dispatch queue and pay.
3. A scene job with two helper positions.
4. Vehicles (`roblox-vehicles`) and a second service.
5. Ranks and saved gear (`roblox-player-data`).
6. Civilian play only after responders have enough to do.

## The key system

The server creates calls, lets several units join, counts work only from units standing at the scene and splits the pay. Scene markers are parts in `workspace.CallSites` with a `Service` attribute.

```luau
-- ServerScriptService/Dispatch.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Call = {
	id: number,
	service: string,
	site: BasePart,
	work: number,
	needed: number,
	units: { [Player]: number },
	expires: number,
}

local REACH, MAX_OPEN, PAY = 25, 4, 120
local remote = Instance.new("RemoteEvent")
remote.Name = "Dispatch"
remote.Parent = ReplicatedStorage

local sites = workspace:WaitForChild("CallSites")
local calls: { [number]: Call } = {}
local lastAct: { [Player]: number } = {}
local nextId = 0
local rng = Random.new()

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function busy(site: BasePart): boolean
	for _, call in calls do
		if call.site == site then
			return true
		end
	end
	return false
end

local function openCall()
	local free: { BasePart } = {}
	for _, child in sites:GetChildren() do
		if child:IsA("BasePart") and not busy(child) then
			table.insert(free, child)
		end
	end
	if #free == 0 then
		return
	end
	local site = free[rng:NextInteger(1, #free)]
	local service = tostring(site:GetAttribute("Service") or "Police")
	nextId += 1
	calls[nextId] = {
		id = nextId,
		service = service,
		site = site,
		work = 0,
		needed = 20,
		units = {},
		expires = os.clock() + 300,
	}
	remote:FireAllClients("Opened", nextId, service, site.Position)
end

local function close(call: Call, solved: boolean)
	calls[call.id] = nil
	remote:FireAllClients("Closed", call.id, solved)
	if not solved then
		return
	end
	for player, done in call.units do
		if done > 0 and player.Parent == Players then
			local share = math.floor(PAY * math.clamp(done / call.needed, 0.25, 1))
			player:SetAttribute("Cash", (tonumber(player:GetAttribute("Cash")) or 0) + share)
		end
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, id: unknown)
	if typeof(id) ~= "number" then
		return
	end
	local call = calls[id]
	local now = os.clock()
	if not call or player:GetAttribute("Service") ~= call.service then
		return
	end
	if action == "Accept" then
		call.units[player] = call.units[player] or 0
	elseif action == "Work" and call.units[player] then
		if now - (lastAct[player] or 0) < 0.9 then
			return
		end
		local root = rootOf(player)
		if not root or (root.Position - call.site.Position).Magnitude > REACH then
			return
		end
		lastAct[player] = now
		call.units[player] += 1
		call.work += 1
		remote:FireAllClients("Progress", id, call.work / call.needed)
		if call.work >= call.needed then
			close(call, true)
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	lastAct[player] = nil
	for _, call in calls do
		call.units[player] = nil
	end
end)

while true do
	task.wait(rng:NextNumber(20, 40))
	local open = 0
	for _, call in calls do
		if os.clock() > call.expires then
			close(call, false)
		else
			open += 1
		end
	end
	if open < MAX_OPEN and #Players:GetPlayers() > 0 then
		openCall()
	end
end
```

Set the `Service` attribute on the player only from a server script that handles going on duty. Late joiners need the open calls sent to them, so add a request action that replies with the list.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Drive to a call | 20 to 60 seconds |
| Open calls | 1 per 3 responders, at most 4 |
| Scene work | 20 actions, so two players finish in half the time |
| Call expiry | 5 minutes |
| First rank | After 3 calls |

## Map and interface

- Make roads wide, blocks few and landmarks tall so players navigate without a map.
- Show one waypoint for the accepted call and a short radio list for the rest.
- Give each service its own color and siren, plus an icon for players who cannot hear or tell colors apart.

## Money

Listed games sell special units such as tactical teams, helicopters and dog units, faster or electric vehicles, liveries and private server controls. Keep a capable free vehicle in every service. Sell looks and variety first, and never an advantage in arresting other players.

## Common mistakes

- Police who can arrest anyone at any time, which ends civilian play.
- Calls that one player finishes before the crew arrives.
- A huge empty map with long silent drives.
- Gunfights as the only interesting job.
- Vehicles that the server cannot validate, so speeders arrive instantly.

## Test before launch

- Send work for a closed call, from the wrong service and from across the map.
- Spam the work action and confirm one count per second.
- Leave with an accepted call and check that it still closes or expires.
- Play alone. Calls should still be solvable.

## Related skills

`roblox-vehicles`, `roblox-teleport-matchmaking`, `roblox-moderation-bans`, `roblox-content-policy`, `roblox-town-roleplay`, `roblox-secure-remotes`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Teams](https://create.roblox.com/docs/players/teams)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
