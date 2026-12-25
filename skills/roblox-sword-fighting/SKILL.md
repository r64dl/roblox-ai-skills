---
name: roblox-sword-fighting
description: Build a sword fighting arena with windups, active swing windows, directional parries, clashes, lunges and server-checked blade reach. Use for samurai duels, knight melees, free-for-all sword maps and tower fights.
license: MIT
metadata:
  category: games-action
---

# Sword fighting arenas

A sword is about distance. Good sword fights are a dance just outside reach: step in, bait a swing, step out, punish. If players can stand still and click until someone falls, the blade is only a short gun.

`references/games.md` lists real sword games with links, prices and thumbnail notes. `references/design.md` covers weapon types, arenas, growth modes, controls and updates.

## Core loop

1. Spawn holding a sword, already able to fight.
2. Find an opponent and judge the distance.
3. Swing, parry or move.
4. Win the exchange and claim a point, a streak or ground.
5. Respawn quickly and seek the next one.
6. Spend rewards on blades that look or handle differently.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Classic arena | Simple swings, a tower or heights map | Movement and the map |
| Duel | One precise exchange | Parry timing |
| Growing sword | Getting longer or stronger as you survive | Readable size and a fair reset |
| Sword adventure | Floors, bosses, new blades | Enemy variety and drops |
| Physics blade | Weighty, unpredictable swings | Camera and control |

## Build order

1. A sword tool, one swing with windup, active and recovery, and a dummy.
2. Parry and clash.
3. Two players on a small platform. Tune walk speed against reach.
4. Scores and a streak board (`roblox-leaderboards`).
5. A second weapon with different reach and speed.
6. A real map with edges, bridges and height.

## The key system

A swing is a short window in which the blade can hit, not a single instant. The server samples the space in front of the attacker several times during that window, hits each target once, and lets a timed parry in the right direction stop it.

```luau
-- ServerScriptService/Swords.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Sword = { windup: number, active: number, recovery: number, reach: number, damage: number }
type Duelist = { readyAt: number, parrySide: string?, parryUntil: number, parryReadyAt: number, swing: number }

local SWORD: Sword = { windup = 0.22, active = 0.18, recovery = 0.3, reach = 6.5, damage = 28 }
local PARRY_TIME, PARRY_COOLDOWN, STAGGER = 0.28, 0.9, 0.7
local SIDES: { [string]: boolean } = { Left = true, Right = true, High = true }

local remote = Instance.new("RemoteEvent")
remote.Name = "Swords"
remote.Parent = ReplicatedStorage
local duelists: { [Player]: Duelist } = {}

local function alive(player: Player): (BasePart?, Humanoid?)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if character and character:FindFirstChild("Sword") and root and root:IsA("BasePart") and humanoid and humanoid.Health > 0 then
		return root, humanoid
	end
	return nil, nil
end

local function sample(player: Player, me: Duelist, side: string, struck: { [Player]: boolean })
	local root = alive(player)
	if not root then
		return
	end
	for other, them in duelists do
		local theirs, humanoid = alive(other)
		if other == player or struck[other] or not theirs or not humanoid then
			continue
		end
		local delta = theirs.Position - root.Position
		if delta.Magnitude > SWORD.reach or root.CFrame.LookVector:Dot(delta.Unit) < 0.4 then
			continue
		end
		struck[other] = true
		local facing = theirs.CFrame.LookVector:Dot(-delta.Unit) > 0.3
		if facing and them.parrySide == side and os.clock() <= them.parryUntil then
			me.swing += 1
			me.readyAt = os.clock() + STAGGER
			them.parryReadyAt = 0 -- a good parry is rewarded
			remote:FireAllClients("Parried", other, player)
			return
		end
		humanoid:TakeDamage(SWORD.damage)
		remote:FireAllClients("Hit", player, other)
	end
end

local function swing(player: Player, me: Duelist, side: string)
	me.swing += 1
	local id = me.swing
	me.parryUntil = 0
	me.readyAt = os.clock() + SWORD.windup + SWORD.active + SWORD.recovery
	remote:FireAllClients("Swing", player, side)
	task.delay(SWORD.windup, function()
		local struck: { [Player]: boolean } = {}
		local stop = os.clock() + SWORD.active
		while duelists[player] == me and me.swing == id and os.clock() < stop do
			sample(player, me, side, struck)
			task.wait()
		end
	end)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, side: unknown)
	local me = duelists[player]
	if not me or not alive(player) then
		return
	end
	if typeof(side) ~= "string" or not SIDES[side] then
		return
	end
	local now = os.clock()
	if now < me.readyAt then
		return
	end
	if action == "Swing" then
		swing(player, me, side)
	elseif action == "Parry" and now >= me.parryReadyAt then
		me.parrySide = side
		me.parryUntil = now + PARRY_TIME
		me.parryReadyAt = now + PARRY_COOLDOWN
		remote:FireAllClients("Guard", player, side)
	end
end)

local function join(player: Player)
	duelists[player] = { readyAt = 0, parrySide = nil, parryUntil = 0, parryReadyAt = 0, swing = 0 }
end
Players.PlayerAdded:Connect(join)
for _, player in Players:GetPlayers() do
	join(player)
end
Players.PlayerRemoving:Connect(function(player)
	duelists[player] = nil
end)
```

`Left` means the side the attacker named. Show the same side on the defender's screen so the parry button matches what they see. The sample expects a Tool or model called `Sword` in the character.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Windup | 0.22 s for a light blade, 0.4 s for a heavy one |
| Active window | 0.18 s |
| Reach | 6.5 studs from root to root |
| Hits to defeat | 4 |
| Parry window | 0.28 s, longer on phones if needed |
| Parry cooldown | 0.9 s, cleared by success |
| Respawn | 3 s with a 2 s shield that ends on your first swing |

## Map and interface

- Edges and narrow bridges make position matter.
- Height with more than one way up stops one player from holding the top.
- Draw a clear trail during the active window only. It teaches reach.
- Show the incoming side with a large arrow as well as the animation.
- Keep a safe spawn that cannot attack outward.

## Money

Sword games checked here sell weapon skins, auras, emote slots, private sandbox servers, early access to weapons, extra character slots and, in adventure versions, better drop rates and convenience. In a player against player arena, sell looks. A bought sword with more reach ends the dance. Growth and adventure modes can sell speed of progress, kept apart from ranked fights.

## Common mistakes

- Damage from the sword part's `Touched` event, which misses fast swings and can be faked.
- No windup, so there is nothing to parry.
- Animations whose blade reaches farther than the server check.
- Spawn camping.
- Big paid blades that hit from across the platform.

## Test before launch

- Swing just outside reach and behind your target.
- Parry early, late, on the wrong side and while facing away.
- Unequip, die or leave mid swing.
- Fight with 200 ms delay. Note which parries feel unfair and widen the window.
- Play the first five minutes on a phone.

## Related skills

`roblox-melee-combat`, `roblox-animation`, `roblox-vfx`, `roblox-secure-remotes`, `roblox-leaderboards`, `roblox-level-design`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Animation](https://create.roblox.com/docs/animation)
- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
