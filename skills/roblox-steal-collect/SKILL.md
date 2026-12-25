---
name: roblox-steal-collect
description: Build a steal and defend collection game with plots that earn income, carrying stolen items home, base locks, chasing and protection for new players. Use for steal a pet, egg heist, or collect and raid base games.
license: MIT
metadata:
  category: games-simulator
---

# Steal and defend collection games

Everything you own is on display and can be taken. That makes ordinary income exciting, and it can also make players quit, so the whole design balances thrill against loss.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Economy, guardians and anti-frustration rules are in `references/design.md`.

## Core loop

1. Get a creature or item, by buying from a line or taking from a guardian.
2. Carry it home. It is at risk on the way.
3. It sits on a stand and earns money.
4. Collect, buy better things and upgrade speed or locks.
5. Watch for thieves, or raid a neighbor.
6. Rebirth for new tiers.

## Pick a version

| Version | Where loot comes from | Must be excellent |
| --- | --- | --- |
| Steal from players | Other bases | Protection rules, chases |
| Steal from guardians | Sleeping creatures in zones | The wake up and escape |
| Buy and raid | A moving shop line | Rarity excitement |
| Survive the wave | Items lying in danger | Timing |

Guardian versions are gentler. Player stealing makes stronger stories and stronger anger.

## Build order

1. A plot with stands that earn.
2. Carrying: slower speed, visible item, drop on hit.
3. A source of new items.
4. Saving (`roblox-player-data`).
5. Locks, then player stealing.
6. Rarities and rebirth.

## The key system

An item is always in exactly one place: on a stand or in someone's hands. It moves to the thief's ownership only when they reach their own base. Until then every failure sends it back. Build plots in `workspace.Plots`, each with a `Home` part and `Stands` folder. A stand has a `ProximityPrompt`.

```luau
-- ServerScriptService/Stealing.server.luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

type Carry = { stand: BasePart, item: string, victim: Player }

local PROTECT, HOME_RADIUS = 120, 10
local plots = workspace:WaitForChild("Plots")
local carrying: { [Player]: Carry } = {}
local joined: { [Player]: number } = {}

local function plotOf(userId: number): Model?
	for _, plot in plots:GetChildren() do
		if plot:IsA("Model") and plot:GetAttribute("OwnerId") == userId then
			return plot
		end
	end
	return nil
end

local function rootOf(player: Player): (BasePart?, Humanoid?)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if root and root:IsA("BasePart") and humanoid and humanoid.Health > 0 then
		return root, humanoid
	end
	return nil, nil
end

local function release(thief: Player, delivered: boolean)
	local carry = carrying[thief]
	if not carry then
		return
	end
	carrying[thief] = nil
	thief:SetAttribute("Carrying", nil)
	local _, humanoid = rootOf(thief)
	if humanoid then
		humanoid.WalkSpeed = 16
	end
	if delivered then
		local plot = plotOf(thief.UserId)
		local stands = plot and plot:FindFirstChild("Stands")
		if stands then
			for _, stand in stands:GetChildren() do
				if stand:IsA("BasePart") and stand:GetAttribute("Item") == nil then
					stand:SetAttribute("Item", carry.item)
					carry.stand:SetAttribute("Item", nil)
					carry.stand:SetAttribute("Taken", nil)
					return
				end
			end
		end
	end
	carry.stand:SetAttribute("Taken", nil) -- goes back where it was
end

local function steal(thief: Player, stand: BasePart)
	local plot = stand:FindFirstAncestorOfClass("Model")
	local ownerId = plot and plot:GetAttribute("OwnerId")
	if not plot or typeof(ownerId) ~= "number" or ownerId == thief.UserId then
		return
	end
	local victim = Players:GetPlayerByUserId(ownerId)
	local item = stand:GetAttribute("Item")
	local root, humanoid = rootOf(thief)
	local now = os.clock()
	if not (victim and root and humanoid) or typeof(item) ~= "string" then
		return
	end
	if carrying[thief] or stand:GetAttribute("Taken") then
		return
	end
	if (plot:GetAttribute("LockedUntil") or 0) > workspace:GetServerTimeNow()
		or now - (joined[victim] or now) < PROTECT
		or (root.Position - stand.Position).Magnitude > 12 then
		return
	end
	stand:SetAttribute("Taken", true)
	carrying[thief] = { stand = stand, item = item, victim = victim }
	thief:SetAttribute("Carrying", item)
	humanoid.WalkSpeed = 12
end

for _, object in plots:GetDescendants() do
	if object:IsA("ProximityPrompt") then
		local stand = object.Parent
		object.Triggered:Connect(function(player)
			if stand and stand:IsA("BasePart") then
				steal(player, stand)
			end
		end)
	end
end

RunService.Heartbeat:Connect(function()
	for thief, carry in carrying do
		local root = rootOf(thief)
		local plot = plotOf(thief.UserId)
		local home = plot and plot:FindFirstChild("Home")
		if not root then
			release(thief, false)
		elseif home and home:IsA("BasePart") and (root.Position - home.Position).Magnitude < HOME_RADIUS then
			release(thief, true)
		end
	end
end)

Players.PlayerAdded:Connect(function(player)
	joined[player] = os.clock()
end)

Players.PlayerRemoving:Connect(function(player)
	release(player, false)
	for thief, carry in carrying do
		if carry.victim == player then
			release(thief, false)
		end
	end
	joined[player] = nil
end)
```

Assigning plots, locking them and paying income are yours to add. Income should skip stands marked `Taken`. Check for speed cheats on carriers (`roblox-anti-cheat`), and save both players' items together when a theft completes.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Carry speed | 12, against 16 free |
| Lock time | 60 s, rechargeable after 30 s |
| New player protection | 2 to 5 minutes |
| Payback on a new item | 1 to 3 minutes early, longer later |
| Stands | 8, growing with rebirth |

## Map and interface

- Bases face each other across one open street, so theft is visible.
- Big labels on items with name, rarity and income.
- A loud alert and an arrow to the thief when you are robbed.

## Money

These games sell double money, faster growth, extra stands, VIP, carpets or speed, and troll gear. See `references/games.md`. Selling strong weapons or instant theft against others drives victims away. If items come from random boxes bought with Robux, follow `roblox-paid-random-items`.

## Common mistakes

- Losing hours of progress while offline or afk.
- Two copies after a disconnect mid theft.
- One veteran farming every new player.

## Test before launch

- Leave as thief and as victim during a carry.
- Two thieves on one stand at once.
- Deliver with a full base.

## Related skills

`roblox-tycoon`, `roblox-player-data`, `roblox-secure-remotes`, `roblox-anti-cheat`, `roblox-inventory`

## Official docs

- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores)
- [Passes](https://create.roblox.com/docs/production/monetization/passes)
