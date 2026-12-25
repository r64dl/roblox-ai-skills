---
name: roblox-superhero
description: Build a superhero game with original heroes, a power energy bar, telekinesis grab and throw, flight, rescue calls and a city that reacts. Use for open city hero play, superpower training and rescue games.
license: MIT
metadata:
  category: games-action
---

# Superheroes and superpowers

A hero game is about doing what a normal character cannot, somewhere it can be seen. Lifting a bus, crossing the skyline and arriving in time must each feel good on their own, before any score is attached.

`references/games.md` shows real games of this type. `references/design.md` covers power data, flight, city events, progression and controls.

Invent your own heroes, villains, suits, logos and names. Famous comic and film characters belong to their owners, even in games that use them. Read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Core loop

1. Become a hero and try a power right away.
2. A call appears: fire, falling debris, a runaway tram, a robot.
3. Travel there using your movement power.
4. Use powers to solve it, alone or with others.
5. Earn renown and unlock new powers, suits or slots.
6. Bigger events need more heroes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| City rescuer | Saving people | Event variety and travel |
| Power training | Numbers and body growing | Clear next unlock |
| Hero arena | Testing powers on rivals | Balance and counters |
| City roleplay with powers | Secret identity and stories | Social tools and rules |
| Hero tycoon | A base that unlocks gear | Pacing |

## Build order

1. One power on gray blocks. Keep tuning until it is fun for five minutes with no goal.
2. Fast travel by flight or swinging (`roblox-movement-abilities`).
3. One rescue event and a reward.
4. Three more powers with different uses.
5. Saved unlocks and suit colors (`roblox-player-data`).
6. Server events for teams.

## The key system

Telekinesis shows the genre well: pick up a loose object, hold it and throw it. The server chooses what may be lifted, charges energy, limits weight and takes control back.

```luau
-- ServerScriptService/Telekinesis.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local CollectionService = game:GetService("CollectionService")

type Hold = { part: BasePart, align: AlignPosition, anchor: Attachment }

local RANGE, MAX_MASS, THROW_SPEED, GRAB_COST, DRAIN = 45, 400, 140, 10, 8

local remote = Instance.new("RemoteEvent")
remote.Name = "Telekinesis"
remote.Parent = ReplicatedStorage

local holds: { [Player]: Hold } = {}
local energy: { [Player]: number } = {}

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	return if root and root:IsA("BasePart") and humanoid and humanoid.Health > 0 then root else nil
end

local function release(player: Player, velocity: Vector3?)
	local hold = holds[player]
	if not hold then
		return
	end
	holds[player] = nil
	hold.align:Destroy()
	hold.anchor:Destroy()
	local part = hold.part
	if part:IsDescendantOf(workspace) then
		if velocity then
			part.AssemblyLinearVelocity = velocity
		end
		task.delay(3, function()
			if part:IsDescendantOf(workspace) and part:GetAttribute("HeldBy") == player.UserId then
				part:SetAttribute("HeldBy", nil)
				part:SetNetworkOwnershipAuto()
			end
		end)
	end
end

local function grab(player: Player, part: BasePart)
	local root = rootOf(player)
	local mine = energy[player] or 0
	if not root or holds[player] or mine < GRAB_COST then
		return
	end
	if not CollectionService:HasTag(part, "Liftable") or part.Anchored or part:GetAttribute("HeldBy") then
		return
	end
	if part.AssemblyRootPart ~= part or part.AssemblyMass > MAX_MASS or (part.Position - root.Position).Magnitude > RANGE then
		return
	end
	energy[player] = mine - GRAB_COST
	part:SetAttribute("HeldBy", player.UserId)
	part:SetNetworkOwner(nil)
	local anchor = Instance.new("Attachment")
	anchor.Parent = part
	local align = Instance.new("AlignPosition")
	align.Mode = Enum.PositionAlignmentMode.OneAttachment
	align.Attachment0 = anchor
	align.MaxForce = part.AssemblyMass * 800
	align.Responsiveness = 25
	align.Position = root.Position + root.CFrame.LookVector * 10 + Vector3.yAxis * 5
	align.Parent = part
	holds[player] = { part = part, align = align, anchor = anchor }
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	if action == "Grab" and typeof(value) == "Instance" and value:IsA("BasePart") and value:IsDescendantOf(workspace) then
		grab(player, value)
	elseif action == "Throw" and typeof(value) == "Vector3" and value == value and holds[player] then
		if math.abs(value.Magnitude - 1) < 0.05 then
			release(player, value.Unit * THROW_SPEED)
		end
	elseif action == "Drop" then
		release(player, nil)
	end
end)

task.spawn(function()
	while true do
		local step = task.wait(0.05)
		for _, player in Players:GetPlayers() do
			local hold, root = holds[player], rootOf(player)
			local value = energy[player] or 100
			if hold then
				value -= DRAIN * step
				if not root or value <= 0 or not hold.part:IsDescendantOf(workspace) then
					release(player, nil)
				else
					hold.align.Position = root.Position + root.CFrame.LookVector * 10 + Vector3.yAxis * 5
				end
			else
				value += 12 * step
			end
			energy[player] = math.clamp(value, 0, 100)
			player:SetAttribute("Energy", math.floor(energy[player]))
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	release(player, nil)
	energy[player] = nil
end)
```

Tag only loose props as `Liftable`. Throw damage should be computed on the server from the part's speed, and only against targets your mode allows.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Energy | 100, refills 12 per second |
| Grab range | 45 studs |
| Flight speed | 60 to 90 studs per second |
| Time between city events | 60 to 120 s |
| New power | Every 10 to 20 minutes early |
| Server size | 16 to 24 |

## Map and interface

- A compact city with tall landmarks. Height is what makes flight feel fast.
- Mark events with a light beam visible from anywhere.
- Show energy and up to four power buttons.
- Leave open plazas for big fights and busy streets for rescues.

## Money

Games checked here sell extra powers, suit colors and outfits, faster training, experience and drop multipliers, garage items and custom heroes. Prefer cosmetics and more ways to play over stronger damage. Any random power roll bought with money needs published odds (`roblox-paid-random-items`).

## Common mistakes

- Powers that are only different colored damage.
- A big city that is empty.
- Flight that ignores energy, walls and arenas.
- Letting heroes throw objects at beginners in safe areas.
- Copying a famous hero and losing the game to a takedown.

## Test before launch

- Grab anchored, heavy, distant and already held objects.
- Two players grab the same prop at once.
- Die, respawn and leave while holding.
- Fly on a phone for two minutes without getting stuck.

## Related skills

`roblox-abilities`, `roblox-movement-abilities`, `roblox-physics-constraints`, `roblox-network-ownership`, `roblox-enemy-ai`, `roblox-vfx`

## Official docs

- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Mover constraints](https://create.roblox.com/docs/physics/mover-constraints)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
