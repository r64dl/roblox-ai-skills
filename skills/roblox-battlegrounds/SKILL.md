---
name: roblox-battlegrounds
description: Build a battlegrounds arena fighter with light combos, blocking, stun, ragdoll escapes, an ultimate meter and original characters. Use for free-for-all arenas where every player picks a move set and fights anyone nearby.
license: MIT
metadata:
  category: games-action
---

# Battlegrounds arena fighting

A battlegrounds game drops players into one open arena with a small kit of moves. There is no lobby wait and no match to lose. The fun is landing a combo on a stranger, escaping theirs, and filling a meter that turns you into something bigger for a few seconds.

`references/games.md` lists real games with links, prices and thumbnail notes. `references/design.md` covers move data, characters, defense depth, controls and updates.

Many games in this genre borrow fighters from comics and anime. Design your own cast, move names and arena, and read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines) first.

## Core loop

1. Spawn and pick a fighter in a few seconds.
2. Walk into a fight that is already happening.
3. Open with a light hit, confirm into a combo, finish with a skill.
4. Defend: block, dash out, or spend the escape while ragdolled.
5. Fill the ultimate meter by dealing and taking damage.
6. Transform, make a highlight moment, die, respawn and go again.

A death should put the player back into a fight in under 10 seconds.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Hero roster | Trying a new kit each session | Distinct silhouettes and ultimates |
| Weapon fighters | Reach and timing differences | Hit feedback and blocking |
| Creature brawl | Size and animal moves | Fair reach, readable tells |
| Random aura or script | Rolling for a new style | Low-rank kits that still win |

## Build order

1. Two gray characters, a four-hit light combo, stun and a knockdown. Fight a friend for ten minutes.
2. Block, dash and a ragdoll escape on a long cooldown (`roblox-ragdoll`).
3. One fighter with four skills and clear windups (`roblox-abilities`).
4. Ultimate meter and one transformation.
5. A training dummy, a kill counter and saved unlocks (`roblox-player-data`).
6. A second fighter that beats the first one at something.
7. Arena damage, emotes and cosmetics.

## The key system

The defining system is the combat state: at any moment a fighter is idle, attacking, stunned, blocking or ragdolled, and each state allows only some actions. The server owns that state. The client sends intent and plays animations from attributes.

```luau
-- ServerScriptService/Combat.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Fighter = { state: string, untilAt: number, combo: number, lastSwing: number, meter: number, evadeAt: number, swing: number }

local COMBO_GAP, WINDUP, STUN, RAGDOLL = 0.9, 0.15, 0.55, 1.6
local EVADE_COOLDOWN, DAMAGE, METER_MAX = 25, 6, 100

local remote = Instance.new("RemoteEvent")
remote.Name = "Combat"
remote.Parent = ReplicatedStorage

local fighters: { [Player]: Fighter } = {}

local function setState(player: Player, f: Fighter, state: string, seconds: number)
	f.state, f.untilAt = state, os.clock() + seconds
	player:SetAttribute("CombatState", state)
	if seconds < math.huge then
		task.delay(seconds, function()
			if fighters[player] == f and f.state == state and os.clock() >= f.untilAt - 0.02 then
				f.state = "Idle"
				player:SetAttribute("CombatState", "Idle")
			end
		end)
	end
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

local function strike(player: Player, f: Fighter, step: number)
	local root = rootOf(player)
	if not root then
		return
	end
	for other, target in fighters do
		local otherRoot, humanoid = rootOf(other)
		if other == player or not otherRoot or not humanoid or target.state == "Ragdolled" then
			continue
		end
		local offset = root.CFrame:PointToObjectSpace(otherRoot.Position)
		if offset.Z > 0 or offset.Z < -7 or math.abs(offset.X) > 4 or math.abs(offset.Y) > 5 then
			continue
		end
		local facing = otherRoot.CFrame.LookVector:Dot((root.Position - otherRoot.Position).Unit)
		if target.state == "Blocking" and facing > 0.2 then
			continue
		end
		humanoid:TakeDamage(DAMAGE)
		target.swing += 1 -- cancels any attack the victim was winding up
		f.meter = math.min(METER_MAX, f.meter + 4)
		target.meter = math.min(METER_MAX, target.meter + 2)
		if step == 4 then
			setState(other, target, "Ragdolled", RAGDOLL)
		else
			setState(other, target, "Stunned", STUN)
		end
		player:SetAttribute("Meter", f.meter)
		other:SetAttribute("Meter", target.meter)
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, held: unknown)
	local f = fighters[player]
	if not f or not rootOf(player) then
		return
	end
	local now = os.clock()
	if action == "Light" and f.state == "Idle" then
		f.combo = if now - f.lastSwing <= COMBO_GAP then f.combo % 4 + 1 else 1
		f.lastSwing = now
		f.swing += 1
		local swing, step = f.swing, f.combo
		setState(player, f, "Attacking", if step == 4 then 0.8 else 0.35)
		task.delay(WINDUP, function()
			if fighters[player] == f and f.swing == swing then
				strike(player, f, step)
			end
		end)
	elseif action == "Block" and held == true and f.state == "Idle" then
		setState(player, f, "Blocking", math.huge)
	elseif action == "Block" and held == false and f.state == "Blocking" then
		setState(player, f, "Idle", 0)
	elseif action == "Evade" and f.state == "Ragdolled" and now >= f.evadeAt then
		f.evadeAt = now + EVADE_COOLDOWN
		setState(player, f, "Idle", 0)
	end
end)

local function join(player: Player)
	fighters[player] = { state = "Idle", untilAt = 0, combo = 0, lastSwing = 0, meter = 0, evadeAt = 0, swing = 0 }
	player.CharacterAdded:Connect(function()
		local f = fighters[player]
		if f then
			f.swing += 1
			setState(player, f, "Idle", 0)
		end
	end)
end
Players.PlayerAdded:Connect(join)
for _, player in Players:GetPlayers() do
	join(player)
end
Players.PlayerRemoving:Connect(function(player)
	fighters[player] = nil
end)
```

The client watches `CombatState` to play animations, slow its own walking and drop the character limp. The server decides damage, so a changed client cannot attack while stunned. Movement is still simulated by the player's device, so check positions too (`roblox-anti-cheat`).

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Light combo | 4 hits, 6 damage each on 100 health |
| Windup before the hit | 0.15 s, longer for heavy skills |
| Stun per hit | 0.55 s, just longer than the next windup |
| Escape cooldown | 25 s |
| Skills | 4, cooldowns 10 to 20 s |
| Ultimate | Full after about 3 good fights, lasts 30 s |
| Server size | 12 to 20 |

No combo should take more than about 40% of health from a player who still has an escape.

## Map and interface

- One flat main space with a few walls and height changes. Fights need room to fly.
- Put spawns around the edge, facing inward, with a short spawn shield that ends on the first attack.
- Show four skill slots with cooldown sweeps, the escape state and the meter. Nothing else in the middle.
- Put the dummy area where beginners can see real fights.
- Breakable rubble sells power. Make it a client effect.

## Money

Passes in the games checked mostly sell expression and convenience: extra emote slots, emote pages, awakening outfits, custom kill sounds or messages, early access to a new fighter and private server extras. Sell looks and timing of access, never more damage. Every early-access fighter should reach free players on a date you announce. Random rolls bought with money need shown odds (`roblox-paid-random-items`).

## Common mistakes

- Endless combos with no escape, which makes new players leave after one death.
- Effects so large that nobody can see the windup.
- Hit detection trusted from the client.
- Shipping ten fighters that share one animation set.
- Letting two players farm kills for unlocks on an empty server.

## Test before launch

- Hit a blocker from the front and from behind.
- Press attack while stunned, ragdolled and dead. Nothing should happen.
- Die or leave in the middle of a windup and during ragdoll.
- Fight at 200 ms delay on a phone. Can you still block on reaction to a skill?
- Run a full server using ultimates together and watch frame time.

## Related skills

`roblox-melee-combat`, `roblox-abilities`, `roblox-ragdoll`, `roblox-secure-remotes`, `roblox-anti-cheat`, `roblox-animation`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Animation](https://create.roblox.com/docs/animation)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
