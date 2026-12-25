---
name: roblox-troll-tower
description: Build a social troll tower where players climb together and can grab, carry and toss each other, with free escapes, immunity, safe zones and anti-abuse rules. Use for carry towers or prank obbies.
license: MIT
metadata:
  category: games-obby
---

# Troll towers

A climb where the other players are the hazard. It is funny when a toss costs half a minute and the victim can fight back. It turns sour when one person can ruin another's session, so the escape rules matter as much as the grab.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Trap design, safety and controls are in `references/design.md`.

For randomized climbing without players as hazards, see `roblox-tower-obby`.

## Core loop

1. Climb an easy, wide course.
2. Someone runs at you. Dodge, or tap to break free.
3. Grab a climber yourself and choose: put them down or toss them.
4. Reach a checkpoint floor where nobody can be grabbed.
5. Finish for a win and a tool to show off.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Carry tower | Grab and toss | Escape and immunity |
| Gear tower | Silly tools | Tool balance and cooldowns |
| Trap tower | Springing traps on others | Clear trap tells |
| Fake path obby | Being fooled once | Quick retries |

## Build order

1. A wide tower with safe floors.
2. The carry system below, tested with two real devices.
3. One throw, then nothing else until it feels fair.
4. Safety toggle and report guidance.
5. Gear, emotes and cosmetics (`roblox-collision-groups` for ghosting).

Keep it playful: no grab animations that look intimate or violent, no holding someone indefinitely and no paid way to stop escapes. Read `roblox-content-policy`.

## The key system

The server welds the carried player to the carrier, counts escape taps, sets a time limit and hands physics ownership to the right player at each step.

```luau
-- ServerScriptService/Carry.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local REACH, HOLD_LIMIT, TAPS, IMMUNITY, COOLDOWN = 7, 6, 8, 8, 5
local remote = Instance.new("RemoteEvent")
remote.Name = "Carry"
remote.Parent = ReplicatedStorage
type Hold = { victim: Player, weld: WeldConstraint, parts: { BasePart }, taps: number }
local holds: { [Player]: Hold } = {}
local readyAt: { [Player]: number } = {}
local safeUntil: { [Player]: number } = {}
local lastTap: { [Player]: number } = {}

local function body(player: Player): (BasePart?, Humanoid?)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if root and root:IsA("BasePart") and humanoid and humanoid.Health > 0 then return root, humanoid end
	return nil, nil
end

local function holderOf(victim: Player): Player?
	for carrier, hold in holds do
		if hold.victim == victim then
			return carrier
		end
	end
	return nil
end

local function release(carrier: Player, throw: boolean)
	local hold = holds[carrier]
	if not hold then return end
	holds[carrier] = nil
	hold.weld:Destroy()
	for _, part in hold.parts do part.Massless = false end
	safeUntil[hold.victim] = os.clock() + IMMUNITY
	local carrierRoot = body(carrier)
	local root, humanoid = body(hold.victim)
	if not root or not humanoid then return end
	humanoid.PlatformStand = false
	if throw and carrierRoot then
		local victim = hold.victim
		root:SetNetworkOwner(nil) -- the server must own it for the velocity to apply
		root.AssemblyLinearVelocity = carrierRoot.CFrame.LookVector * 45 + Vector3.new(0, 35, 0)
		task.delay(0.6, function()
			if root.Parent and victim.Parent and not holderOf(victim) then root:SetNetworkOwner(victim) end
		end)
	else
		root:SetNetworkOwner(hold.victim)
	end
end

local function grab(carrier: Player, victim: Player)
	local now = os.clock()
	if carrier == victim or holds[carrier] or holds[victim] or holderOf(carrier) or holderOf(victim) then
		return -- nobody can be in two holds at once
	elseif now < (readyAt[carrier] or 0) or now < (safeUntil[victim] or 0) then
		return
	end
	if carrier:GetAttribute("Peaceful") or victim:GetAttribute("Peaceful") or victim:GetAttribute("InSafeZone") then
		return
	end
	local mine = body(carrier)
	local theirs, humanoid = body(victim)
	local character = victim.Character
	if not mine or not theirs or not humanoid or not character then return end
	if (mine.Position - theirs.Position).Magnitude > REACH then return end
	local parts: { BasePart } = {}
	for _, item in character:GetDescendants() do
		if item:IsA("BasePart") and not item.Massless then
			item.Massless = true
			table.insert(parts, item)
		end
	end
	humanoid.Sit = false
	humanoid.PlatformStand = true
	character:PivotTo(mine.CFrame * CFrame.new(0, 3.5, 0))
	local weld = Instance.new("WeldConstraint")
	weld.Part0, weld.Part1 = mine, theirs
	weld.Parent = theirs
	mine:SetNetworkOwner(carrier)
	local hold: Hold = { victim = victim, weld = weld, parts = parts, taps = 0 }
	holds[carrier] = hold
	readyAt[carrier] = now + COOLDOWN
	task.delay(HOLD_LIMIT, function()
		if holds[carrier] == hold then release(carrier, false) end
	end)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, target: unknown)
	if action == "Grab" and typeof(target) == "Instance" and target:IsA("Player") then
		grab(player, target)
	elseif action == "Drop" or action == "Throw" then
		release(player, action == "Throw")
	elseif action == "Tap" then
		local carrier = holderOf(player)
		if carrier and os.clock() - (lastTap[player] or 0) >= 0.08 then
			lastTap[player] = os.clock()
			holds[carrier].taps += 1
			if holds[carrier].taps >= TAPS then release(carrier, false) end
		end
	end
end)

local function cleanUp(player: Player)
	release(player, false)
	local carrier = holderOf(player)
	if carrier then
		release(carrier, false)
	end
end

local function watch(player: Player)
	player.CharacterAdded:Connect(function(character)
		local humanoid = character:WaitForChild("Humanoid") :: Humanoid
		humanoid.Died:Once(function() cleanUp(player) end)
	end)
	player.CharacterRemoving:Connect(function() cleanUp(player) end)
end

Players.PlayerAdded:Connect(watch)
Players.PlayerRemoving:Connect(function(player)
	cleanUp(player)
	readyAt[player], safeUntil[player], lastTap[player] = nil, nil, nil
end)
```

The script belongs in ServerScriptService so it is running before the first player joins. A separate zone script sets `InSafeZone` on checkpoint floors and spawn. Let players flip `Peaceful` in settings; peaceful players neither grab nor get grabbed.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Grab range | 7 studs |
| Longest hold | 6 s |
| Taps to escape | 8 |
| Immunity after release | 8 s |
| Grab cooldown | 5 s |
| Safe floor | One every 45 to 90 s of climbing |
| Server size | 16 to 30 |

## Map and interface

- Wide paths low down, narrow ones higher up.
- A large Escape button appears only while held.
- Mark safe floors with one color and a sign.
- Show the fall you risk: a height bar with checkpoints.

## Money

Passes seen here include coils, flying carpets, gear gloves, carry animations, boomboxes and some admin tools. Sell style and movement, keep escapes free and be careful with gear that hits many players. Never sell immunity to the peaceful mode or a way past it.

## Common mistakes

- No escape, or an escape that lags.
- Chain grabbing the same person.
- Throws that reach back to the start every time.
- Admin powers for sale that freeze or kill others.

## Test before launch

- Reset, leave and die while carrying and while carried.
- Two players grab at once.
- Grab across a wall and from far away with a script.
- Escape on a phone with delay.

## Related skills

`roblox-network-ownership`, `roblox-physics-constraints`, `roblox-collision-groups`, `roblox-obby`, `roblox-content-policy`, `roblox-moderation-bans`

## Official docs

- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Collisions](https://create.roblox.com/docs/workspace/collisions)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
