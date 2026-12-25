---
name: roblox-destruction-crash
description: Build a crash or destruction game with breakable structures, support collapse, vehicle impact damage, debris budgets and resets. Use for car crash sandboxes, demolition games or smash-to-earn loops.
license: MIT
metadata:
  category: games-building-vehicles
---

# Crash and destruction games

Breaking things is fun when the break looks caused. The player should see where they hit, what gave way and why the rest followed. And then everything has to come back.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. Choose a tool or vehicle.
2. Aim at a target.
3. Impact, collapse, debris and sound.
4. Score the damage and pay out.
5. Upgrade for a bigger or stranger hit.
6. The target resets while the player is already lining up the next one.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Crash lab | Testing cars against traps | Damage that follows the impact |
| Demolition | Finding the weak support | Believable collapse |
| Downhill wreck | A long chain of hits | Course design and camera |
| Smash to earn | Growing power | Upgrade ladder and bigger targets |
| Sandbox | Tools and freedom | Performance and reset |

Full soft-body cars need deformable meshes and a lot of engineering. Breaking a car into welded panels gets most of the fun for far less work. Use dummies, not players, as the ones in danger, and keep it free of gore. Do not stage real disasters or attacks.

## Build order

1. A brick wall, a heavy ball and a reset button.
2. Server-side damage and support.
3. Debris limits and cleanup.
4. A car with panels that detach (`roblox-vehicles`).
5. Scoring, payouts and saving.
6. Three targets with different weak points.

## The key system

Pieces stay anchored until they are damaged or lose support. The server owns health and decides what falls, so the wave of collapse is the same for everyone.

```luau
-- ServerScriptService/Demolition.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local COOLDOWN, REACH, RADIUS, DAMAGE, MAX_LOOSE = 1.5, 60, 8, 60, 250

local remote = Instance.new("RemoteEvent")
remote.Name = "Blast"
remote.Parent = ReplicatedStorage

local structure = workspace:WaitForChild("Structure")
local lastBlast: { [Player]: number } = {}
local loose: { BasePart } = {}

local function drop(part: BasePart)
	part.Anchored = false
	table.insert(loose, part)
	while #loose > MAX_LOOSE do
		local oldest = table.remove(loose, 1) :: BasePart
		oldest:Destroy()
	end
end

-- every anchored piece must connect to a piece marked Ground
local function collapse()
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = { structure }

	local supported: { [BasePart]: boolean } = {}
	local open: { BasePart } = {}
	for _, child in structure:GetChildren() do
		if child:IsA("BasePart") and child.Anchored and child:GetAttribute("Ground") then
			supported[child] = true
			table.insert(open, child)
		end
	end
	while #open > 0 do
		local part = table.remove(open) :: BasePart
		for _, near in workspace:GetPartBoundsInBox(part.CFrame, part.Size + Vector3.one * 0.2, params) do
			if near.Anchored and not supported[near] then
				supported[near] = true
				table.insert(open, near)
			end
		end
	end
	for _, child in structure:GetChildren() do
		if child:IsA("BasePart") and child.Anchored and not supported[child] then
			drop(child)
		end
	end
end

remote.OnServerEvent:Connect(function(player: Player, target: unknown)
	if typeof(target) ~= "Vector3" or target ~= target then
		return
	end
	local now = os.clock()
	if now - (lastBlast[player] or -COOLDOWN) < COOLDOWN then
		return
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") or not ((root.Position - target).Magnitude <= REACH) then
		return
	end
	lastBlast[player] = now

	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = { structure }
	local broken = 0
	for _, part in workspace:GetPartBoundsInRadius(target, RADIUS, params) do
		if part.Anchored and not part:GetAttribute("Ground") then
			local health = (tonumber(part:GetAttribute("Health")) or 100) - DAMAGE
			part:SetAttribute("Health", health)
			if health <= 0 then
				drop(part)
				broken += 1
			end
		end
	end
	if broken > 0 then
		collapse()
		local score = tonumber(player:GetAttribute("Score")) or 0
		player:SetAttribute("Score", score + broken)
		remote:FireAllClients(target, broken)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	lastBlast[player] = nil
end)
```

The support search runs without yielding, so two blasts cannot interleave. Keep one structure under a few hundred pieces, or give each floor its own group.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Pieces per building | 100 to 300 |
| Loose debris cap | 250 per server, test on phones |
| Debris lifetime | 8 to 15 s |
| Reset time | 20 to 40 s, per target |
| First upgrade | Within 2 minutes |
| Tool cooldown | 1 to 3 s |

## Map and interface

- Give each target a silhouette that invites a hit.
- Show score popups at the impact and a total after things settle.
- Put the next target in view during a reset.
- A short replay or slow motion on the client makes big hits worth sharing.

## Money

Passes in these games commonly sell extra tools or vehicles, more objects, disaster buttons, longer replays, new maps and cash multipliers. `references/games.md` has prices. Paid tools should be different, not the only way to score, and large paid effects need limits so one buyer cannot lag everyone.

## Common mistakes

- Unanchoring a whole building at once.
- Never removing debris.
- Letting a client say what broke.
- Damage from tiny touches, so cars fall apart while parking.
- Explosions that fling spawned players.

## Test before launch

- Spam blasts from several clients and watch server frame time.
- Blast from across the map and at NaN positions.
- Destroy every support and reset ten times in a row.
- Stand under a collapse.
- Play a full server on a low phone.

## Related skills

`roblox-physics-constraints`, `roblox-collision-groups`, `roblox-vehicles`, `roblox-vfx`, `roblox-luau-performance`, `roblox-physics-playground`, `roblox-content-policy`

## Official docs

- [Assemblies](https://create.roblox.com/docs/physics/assemblies)
- [Performance optimization](https://create.roblox.com/docs/performance-optimization)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
