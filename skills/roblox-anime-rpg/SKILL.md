---
name: roblox-anime-rpg
description: Build an original anime style RPG with combo strings, flashy techniques, a power-up meter, lineages and story arcs, using your own world and characters. Use for cursed-energy, demon-hunter or ninja style adventures.
license: MIT
metadata:
  category: games-rpg
---

# Anime style RPG

This type sells the feeling of being the hero of a long series: a technique with a name, a rival, a training arc and a transformation that changes the fight. Players stay to build their own version of that hero.

Design your own world. Many games on this theme lean on famous shows, but copied names, faces, moves and music belong to their owners and can get a game taken down. Read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Power system design and content plans are in `references/design.md`.

## Core loop

1. Choose or discover a power source.
2. Take a mission in your village, school or guild.
3. Chain light hits into a technique, and fill the power-up meter.
4. Transform for a short burst against the boss.
5. Earn mastery, which unlocks the next move.
6. Face the arc's villain and open the next arc.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Story adventure | Arcs, mentors, villains | Characters and boss scenes |
| Open world grind | Mastery and rare powers | Travel and variety of targets |
| PvP duelist | Outplaying with combos | Fairness, blocking, delay handling |
| Companion team | Collecting fighters | Team synergy |
| Incremental trainer | Numbers rising fast | Short, clear upgrades |

## Build order

1. A four-hit string and one technique on a dummy. Watch it with a friend.
2. Block, dodge and stun rules (`roblox-melee-combat`).
3. The power-up meter and one transformation.
4. Mastery and a second technique set (`roblox-player-data`).
5. One village, one mission type, one boss with a short scene (`roblox-cutscenes`).
6. Effects pass (`roblox-cinematic-vfx`), kept readable.

## The key system

Combos and transformations are server state. The client asks for "the next hit" or "transform". The server knows which step comes next, enforces the rhythm and decides whether the meter is full.

```luau
-- ServerScriptService/Techniques.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Step = { damage: number, gap: number, gain: number, stun: number }

-- One original style. gap is the shortest time before the next press counts.
local CHAIN: { Step } = {
	{ damage = 6, gap = 0.28, gain = 4, stun = 0.4 },
	{ damage = 6, gap = 0.28, gain = 4, stun = 0.4 },
	{ damage = 8, gap = 0.32, gain = 5, stun = 0.45 },
	{ damage = 14, gap = 1.0, gain = 9, stun = 0.8 },
}
local CHAIN_WINDOW = 0.9 -- wait longer and the string restarts
local FORM_TIME, FORM_BONUS, REACH = 12, 1.4, 8

type Fighter = { step: number, last: number, ready: number, meter: number, formUntil: number }

local remote = Instance.new("RemoteEvent")
remote.Name = "Technique"
remote.Parent = ReplicatedStorage

local fighters: { [Player]: Fighter } = {}
local stunnedUntil: { [Humanoid]: number } = setmetatable({}, { __mode = "k" }) :: any

local function findTarget(root: BasePart): (Humanoid?, Model?)
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { root.Parent :: Instance }
	local center = root.CFrame * CFrame.new(0, 0, -REACH / 2)
	for _, part in workspace:GetPartBoundsInBox(center, Vector3.new(6, 6, REACH), params) do
		local model = part:FindFirstAncestorOfClass("Model")
		local humanoid = model and model:FindFirstChildOfClass("Humanoid")
		-- This sample hits training enemies only. Add your PvP opt-in check before hitting players.
		if model and humanoid and humanoid.Health > 0 and not Players:GetPlayerFromCharacter(model) then
			return humanoid, model
		end
	end
	return nil, nil
end

local function publish(player: Player, fighter: Fighter)
	player:SetAttribute("Meter", math.floor(fighter.meter))
	player:SetAttribute("Transformed", os.clock() < fighter.formUntil)
end

local function hit(player: Player, fighter: Fighter, root: BasePart, now: number)
	if now < fighter.ready then
		return
	end
	if now - fighter.last > CHAIN_WINDOW then
		fighter.step = 0
	end
	fighter.step = fighter.step % #CHAIN + 1
	local step = CHAIN[fighter.step]
	fighter.last = now + step.gap
	fighter.ready = now + step.gap
	remote:FireAllClients("Swing", player, fighter.step)
	local humanoid, model = findTarget(root)
	if not humanoid or not model then
		return
	end
	local transformed = now < fighter.formUntil
	humanoid:TakeDamage(step.damage * (if transformed then FORM_BONUS else 1))
	stunnedUntil[humanoid] = now + step.stun
	model:SetAttribute("StunnedUntil", workspace:GetServerTimeNow() + step.stun)
	if not transformed then
		fighter.meter = math.min(100, fighter.meter + step.gain)
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not humanoid or humanoid.Health <= 0 or not root or not root:IsA("BasePart") then
		return
	end
	local now = os.clock()
	if now < (stunnedUntil[humanoid] or 0) then
		return
	end
	local fighter: Fighter = fighters[player] or { step = 0, last = 0, ready = 0, meter = 0, formUntil = 0 }
	fighters[player] = fighter
	if action == "Hit" then
		hit(player, fighter, root, now)
	elseif action == "Transform" and fighter.meter >= 100 and now >= fighter.formUntil then
		fighter.meter = 0
		fighter.formUntil = now + FORM_TIME
		remote:FireAllClients("Transform", player, FORM_TIME)
		task.delay(FORM_TIME, function()
			if fighters[player] == fighter then
				publish(player, fighter)
			end
		end)
	end
	publish(player, fighter)
end)

Players.PlayerRemoving:Connect(function(player)
	fighters[player] = nil
end)
```

Enemy scripts should read `StunnedUntil` and pause attacks. Play your own swing at once on the client, and do not replay it when the server's "Swing" comes back to you.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Full string | About 2 seconds |
| Meter fill | 25 to 40 seconds of steady fighting |
| Transformation | 10 to 15 s, about 1.4 times damage |
| Techniques equipped | 4, with 6 to 20 s cooldowns |
| New move | Every 10 to 15 minutes in the first hour |

## Map and interface

- Start in one memorable home place with a mentor standing where players spawn.
- Show health, energy, meter and four technique buttons. Name each technique when it fires.
- Keep effects short and leave the enemy visible inside them.

## Money

Games of this type mostly sell extra lineage and build slots, double mastery or experience, luck, item notifiers, skip animations and rerolls. `references/games.md` lists real prices. Anything random bought with Robux or a bought currency needs odds shown first (`roblox-paid-random-items`). Let players earn rerolls, and add a pity count.

## Common mistakes

- Borrowing a famous hero and hoping nobody notices.
- One rare lineage that decides every fight.
- Stun chains with no escape in PvP.
- Screen flashes on every hit.
- Twenty moves that differ only in color.

## Test before launch

- Spam "Hit" from a script. The rhythm must hold.
- Transform, die, and respawn. State should make sense.
- Fight on a phone with effects at full.
- Ask a new player to name your hero's power after ten minutes.

## Related skills

`roblox-melee-combat`, `roblox-abilities`, `roblox-cinematic-vfx`, `roblox-animation`, `roblox-enemy-ai`, `roblox-content-policy`

## Official docs

- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
