---
name: roblox-killer-vs-survivors
description: Build an asymmetric chase game with one hunter and a team of survivors, objectives, downs, rescues and escapes. Use for killer versus survivor, beast escape and last one standing horror games.
license: MIT
metadata:
  category: games-survival
---

# One hunter against survivors

One player is strong and alone. The others are weak and together. Every rule exists to keep the chase close: survivors need ways to delay, and the hunter needs ways to find them.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Roles, maps, balance and controls are in `references/design.md`.

## Core loop

1. A short intermission picks the hunter and shows the map.
2. Survivors scatter and work on objectives that make noise or light.
3. The hunter searches, finds and chases.
4. A caught survivor is downed or held, and others may rescue them.
5. Finishing the objectives opens the exit for a final rush.
6. Everyone is paid for what they did, and roles rotate.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Objectives and exit | Teamwork under pressure | Repair, rescue, map loops |
| Character abilities | Mastering a kit | Balance, clear effects |
| Disguised hunter | Suspicion before the chase | Roles and voting (`roblox-social-deduction`) |
| Build and hide | Making a shelter | Block limits, hunter tools |
| Computer hunter | Co-op fear without blame | AI search and pathfinding |

Invent your own hunters. Famous film slashers, mascots and characters from other games belong to their owners, however common they look in this genre.

## Build order

1. One hunter, four survivors, one gray map. Is a chase fun with no abilities at all?
2. Hits, a downed state and rescue.
3. Objectives and the exit.
4. Round flow and fair hunter selection (`roblox-round-system`).
5. Loops, doors and windows that shape chases.
6. One hunter ability and one survivor ability.
7. Spectating, stats and unlocks.

## The key system

The server decides every hit and every bit of objective progress. The client only says it swung, or that it started holding the interact button. Range, facing, walls, cooldown and roles are all checked here.

```luau
-- ServerScriptService/Chase.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local REACH, SWING_COOLDOWN, WORK_REACH, WORK_TIME = 7, 1.4, 8, 40

local remote = Instance.new("RemoteEvent")
remote.Name = "Chase"
remote.Parent = ReplicatedStorage

local lastSwing: { [Player]: number } = {}
local working: { [Player]: Model } = {}

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if humanoid and humanoid.Health > 0 and root and root:IsA("BasePart") then
		return root
	end
	return nil
end

-- Attributes set by the round script: Role is Hunter or Survivor, State is Up, Hurt or Down
local function canSee(from: BasePart, to: BasePart): boolean
	local ignore: { Instance } = {}
	for _, player in Players:GetPlayers() do
		if player.Character then
			table.insert(ignore, player.Character)
		end
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = ignore
	return workspace:Raycast(from.Position, to.Position - from.Position, params) == nil
end

local function swing(hunter: Player)
	local now = os.clock()
	local root = rootOf(hunter)
	if not root or now - (lastSwing[hunter] or 0) < SWING_COOLDOWN then
		return
	end
	lastSwing[hunter] = now
	for _, player in Players:GetPlayers() do
		local target = rootOf(player)
		if player:GetAttribute("Role") == "Survivor" and player:GetAttribute("State") ~= "Down" and target then
			local offset = target.Position - root.Position
			local ahead = offset.Magnitude < 2 or root.CFrame.LookVector:Dot(offset.Unit) > 0.4
			if offset.Magnitude <= REACH and ahead and canSee(root, target) then
				player:SetAttribute("State", if player:GetAttribute("State") == "Hurt" then "Down" else "Hurt")
				return -- one survivor per swing
			end
		end
	end
end

local function canWork(player: Player, objective: Model): boolean
	local root = rootOf(player)
	return root ~= nil
		and player:GetAttribute("Role") == "Survivor"
		and player:GetAttribute("State") ~= "Down"
		and objective.Parent ~= nil
		and (root.Position - objective:GetPivot().Position).Magnitude <= WORK_REACH
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, target: unknown)
	if action == "Swing" and player:GetAttribute("Role") == "Hunter" then
		swing(player)
	elseif action == "Work" and typeof(target) == "Instance" and target:IsA("Model") then
		local folder = workspace:FindFirstChild("Objectives")
		if folder and target.Parent == folder and canWork(player, target) then
			working[player] = target
		end
	elseif action == "Stop" then
		working[player] = nil
	end
end)

RunService.Heartbeat:Connect(function(dt)
	for player, objective in working do
		local done = (objective:GetAttribute("Progress") :: number?) or 0
		if done >= 1 or not canWork(player, objective) then
			working[player] = nil
			continue
		end
		done = math.min(done + dt / WORK_TIME, 1)
		objective:SetAttribute("Progress", done)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	lastSwing[player], working[player] = nil, nil
end)
```

Two workers finish in half the time here. If that is too fast, give each extra helper less. The round script listens for progress and states, opens exits, handles rescues and ends the round when the hunter leaves. Movement is controlled by the client, so also watch for survivors or hunters moving faster than they can (`roblox-anti-cheat`).

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Players | 4 or 5 survivors for 1 hunter |
| Round | 4 to 8 minutes |
| Hunter speed | 10 to 15% faster than survivors |
| Hits to down | 2, with a short speed burst after the first |
| Objectives | Survivors finish about half their matches |
| Hunter head start delay | 8 to 15 s |

## Map and interface

- Build loops: paths around obstacles that let a skilled survivor gain a few seconds.
- Offer at least two routes out of every room.
- Show teammate states and objective count, never teammate positions for the hunter.
- Warn survivors of a near hunter with sound that they can also see as an icon.
- Give downed and eliminated players something to do: crawl, ping or spectate.

## Money

The passes seen in `references/games.md` include VIP, extra emotes, skins and themed packs, extra coins or experience, extra hunter chance and, in some, double jump or starting classes. Cosmetics are safest. Hunter chance sold to some players means less for others, so keep a guaranteed rotation. Movement powers for sale tilt every chase. Random skin crates follow `roblox-paid-random-items`.

## Common mistakes

- A hunter so fast that chases end at once, or so slow that nothing happens.
- Camping a held survivor with no counter.
- Hit detection trusted to the hunter's client.
- Eliminated players leaving because the round drags.
- Gore. Keep defeat suggestive, and read `roblox-content-policy`.

## Test before launch

- Swing through walls, spam the remote and work from across the map.
- Make the hunter leave at the start, middle and end of a round.
- Test with 2 players and with a full server.
- Record win rates for each side and each map over many rounds.
- Play both roles on a phone.

## Related skills

`roblox-round-system`, `roblox-horror`, `roblox-enemy-ai`, `roblox-raycasting`, `roblox-content-policy`, `roblox-social-deduction`

## Official docs

- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
