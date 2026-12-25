---
name: roblox-heist-stealth
description: Build heist and stealth games with guard vision and suspicion, noise, alarms, loot bags, crew roles and a getaway. Use for bank jobs, house burglary comedy, co-op robberies or sneaking games.
license: MIT
metadata:
  category: games-shooter
---

# Heists and stealth

A heist is a plan meeting a surprise. Stealth is fun when the player can see the danger, understand the rules and almost get caught.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Level design, crew roles and variants are in `references/design.md`.

## Core loop

1. Briefing: the target, the value, the risks. The crew picks gear.
2. Get in: a door, a vent, a window, a disguise.
3. Sneak or control: watch patrols, disable cameras, open the vault.
4. Carry the loot, which slows you.
5. The alarm may turn the job into a chase.
6. Escape, split the take, spend it on tools or a hideout.

A small job should take 4 to 8 minutes. Long multi-part jobs are for later.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Pure stealth | Perfect, silent runs | Readable guard senses |
| Stealth or loud | Two ways to finish | Both being worth playing |
| Comedy burglary | Waking the sleeper | Noise feedback, reactions |
| Cops and robbers city | Chases between players | Fair arrest rules |
| Puzzle theft | One clever move | Level variety |

## Build order

1. One room, one guard, one item. Is sneaking past tense?
2. The suspicion meter and clear vision cues.
3. Loot bags, carry weight and an exit zone.
4. The alarm state and what changes in it.
5. Lockpick or drill tasks, then a second floor.
6. Payouts and saved gear (`roblox-player-data`).

## The key system

Suspicion rises while a guard can see a player and falls when it cannot. The server decides, using range, angle and a ray, plus noise from running. Tag guard models with `Guard`.

```luau
-- ServerScriptService/GuardSenses.server.luau
local Players = game:GetService("Players")
local CollectionService = game:GetService("CollectionService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local RANGE, HALF_ANGLE, RUN_NOISE = 55, 45, 22
local COS_HALF = math.cos(math.rad(HALF_ANGLE))

local alertRemote = Instance.new("RemoteEvent")
alertRemote.Name = "Suspicion"
alertRemote.Parent = ReplicatedStorage

local meters: { [Model]: { [Player]: number } } = {}
local shown: { [Player]: number } = {}
local alarmed = false

local function sees(guard: Model, head: BasePart, character: Model, target: BasePart): number
	local offset = target.Position - head.Position
	local distance = offset.Magnitude
	if distance > RANGE or head.CFrame.LookVector:Dot(offset.Unit) < COS_HALF then
		return 0
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { guard, character }
	params.RespectCanCollide = true
	if workspace:Raycast(head.Position, offset, params) then
		return 0
	end
	return 1 - distance / RANGE
end

local function raiseAlarm(player: Player)
	if alarmed then
		return
	end
	alarmed = true
	workspace:SetAttribute("Alarm", true)
	alertRemote:FireAllClients("Alarm", player.Name)
end

local function update(dt: number)
	local worst: { [Player]: number } = {}
	for _, guard in CollectionService:GetTagged("Guard") do
		if not guard:IsA("Model") or guard:GetAttribute("Down") then
			continue
		end
		local head = guard:FindFirstChild("Head")
		if not head or not head:IsA("BasePart") then
			continue
		end
		local meter = meters[guard] or {}
		meters[guard] = meter
		for _, player in Players:GetPlayers() do
			local character = player.Character
			local root = character and character:FindFirstChild("HumanoidRootPart")
			local value = meter[player] or 0
			local gain = 0
			if character and root and root:IsA("BasePart") then
				local clear = sees(guard, head, character, root)
				if clear > 0 then
					local bag = if player:GetAttribute("Carrying") then 2 else 1
					gain = (25 + 110 * clear) * bag
				elseif (root.Position - head.Position).Magnitude < RUN_NOISE
					and root.AssemblyLinearVelocity.Magnitude > 12 then
					gain = 30
				end
			end
			value = math.clamp(value + (if gain > 0 then gain else -35) * dt, 0, 100)
			meter[player] = value
			worst[player] = math.max(worst[player] or 0, value)
			if value >= 100 then
				raiseAlarm(player)
			end
		end
	end
	for player, value in worst do
		local step = math.floor(value / 5) * 5
		if shown[player] ~= step then
			shown[player] = step
			alertRemote:FireClient(player, "Meter", step)
		end
	end
end

Players.PlayerRemoving:Connect(function(player)
	shown[player] = nil
	for _, meter in meters do
		meter[player] = nil
	end
end)

CollectionService:GetInstanceRemovedSignal("Guard"):Connect(function(guard)
	if guard:IsA("Model") then
		meters[guard] = nil
	end
end)

while true do
	update(task.wait(0.1))
end
```

Walls must have `CanCollide` on to block sight here, so glass needs a deliberate choice. Set `Alarm` back to false and clear the meters when a new job starts.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Guard view | 55 studs, 90 degrees wide |
| Time to be spotted | 0.8 s point blank, about 3 s at range |
| Patrol speed | 7 studs/s, with 2 to 4 s pauses |
| Carrying a bag | Walk speed 16 down to 12 |
| Police arrival | 45 to 90 s after the alarm |
| Guards, first job | 2 to 3, plus one camera |

## Map and interface

- Give every room two routes and a hiding place.
- Draw vision cones or a clear head indicator, at least on easy jobs.
- Show suspicion as a meter with a direction, the bag value and the exit.
- Mark objectives with icons that fade when the player is close.

## Money

Heist games sell bigger bags, a bigger cut of the take, quieter steps, faster movement, better weapons and tools, vehicles and cosmetic masks. See `references/games.md`. Selling invisibility or see-all vision breaks stealth for the rest of the crew, so prefer small edges.

## Common mistakes

- Instant failure from a guard the player could not see.
- An alarm that ends the run instead of changing it.
- One player doing everything while three wait.
- Trusting the client with loot, doors or minigame results.

## Test before launch

- Hide behind each type of cover and check the meter.
- Grab the same item with two players at once.
- Leave while carrying a bag. It must drop, not vanish.
- Finish a job silently and loudly, solo and with four.

## Related skills

`roblox-raycasting`, `roblox-enemy-ai`, `roblox-npc-pathfinding`, `roblox-level-design`, `roblox-teleport-matchmaking`, `roblox-content-policy`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
- [PathfindingService](https://create.roblox.com/docs/reference/engine/classes/PathfindingService)
