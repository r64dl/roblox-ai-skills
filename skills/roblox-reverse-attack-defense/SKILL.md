---
name: roblox-reverse-attack-defense
description: Build a game where the player attacks, sending units down lanes or besieging a fortress against automated defenses. Use for reverse tower defense, lane battlers, siege and raid games.
license: MIT
metadata:
  category: games-strategy
---

# Reverse tower defense, lanes and sieges

Here the player is the wave. The defenses are visible and predictable, and the fun is finding the order, timing and mix that breaks them.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Data, level design and controls are in `references/design.md`.

## Core loop

1. Read the defense: which towers, what they cover, where the gap is.
2. Earn energy that fills over time.
3. Spend it on a unit from a small squad.
4. Watch it advance, take fire and do its job.
5. Break the gate, or run out of energy and learn why.
6. Upgrade or swap a unit and try the next fortress.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Reverse defense | Solving a fixed layout | Readable tower ranges, unit roles |
| Lane battler | A tug of war against enemy units | Energy timing, counters |
| Player siege | Storming a castle together | Gates, ladders, team goals |
| Raid a friend | Testing their layout | Fair loot, replays |
| Merge and raid | A visibly bigger army each visit | Merge ladder, offline pay |

## Build order

1. A straight path, one tower, one walker and a gate with health.
2. Energy and a deploy button. Is timing already a choice?
3. A tank, a fast runner and one support, so order matters.
4. A second tower type that punishes the obvious answer.
5. Ten fortresses, each teaching one idea.
6. Saved squad and upgrades (`roblox-player-data`).
7. Player-built defenses last, after your own levels are fun.

## The key system

The server holds the attack: energy, units, towers and the gate. The client asks only to deploy slot N. Energy is computed from elapsed time, so there is nothing to spam. Towers shoot the unit that is furthest along, which makes a tank sent first a real tactic.

```luau
-- ServerScriptService/Assault.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Kind = { cost: number, hp: number, speed: number, siege: number }
type Unit = { kind: string, distance: number, hp: number }
type Tower = { at: number, range: number, damage: number, reload: number, ready: number }
type Battle = { energy: number, stamp: number, gate: number, units: { Unit }, towers: { Tower }, over: boolean }

local KINDS: { [string]: Kind } = {
	Brute = { cost = 50, hp = 300, speed = 5, siege = 40 },
	Runner = { cost = 20, hp = 60, speed = 14, siege = 10 },
	Ram = { cost = 90, hp = 220, speed = 4, siege = 150 },
}
local SQUAD = { "Brute", "Runner", "Ram" }
local PATH, REGEN, MAX_ENERGY, MAX_ALIVE, TICK = 120, 8, 100, 25, 0.1

local remote = Instance.new("RemoteEvent")
remote.Name = "Assault"
remote.Parent = ReplicatedStorage

local battles: { [Player]: Battle } = {}

local function refill(battle: Battle)
	local now = os.clock()
	battle.energy = math.min(battle.energy + (now - battle.stamp) * REGEN, MAX_ENERGY)
	battle.stamp = now
end

local function step(battle: Battle): boolean?
	local now = os.clock()
	for _, tower in battle.towers do
		if now >= tower.ready then
			local target: Unit? = nil
			for _, unit in battle.units do
				local inRange = unit.hp > 0 and math.abs(unit.distance - tower.at) <= tower.range
				if inRange and (not target or unit.distance > target.distance) then
					target = unit
				end
			end
			if target then
				target.hp -= tower.damage
				tower.ready = now + tower.reload
			end
		end
	end
	for index = #battle.units, 1, -1 do
		local unit = battle.units[index]
		local kind = KINDS[unit.kind]
		unit.distance += kind.speed * TICK
		if unit.hp <= 0 then
			table.remove(battle.units, index)
		elseif unit.distance >= PATH then
			battle.gate -= kind.siege
			table.remove(battle.units, index)
		end
	end
	if battle.gate <= 0 then
		return true
	end
	refill(battle)
	if #battle.units == 0 and battle.energy >= MAX_ENERGY then
		return false -- the player stopped attacking
	end
	return nil
end

local function run(player: Player, battle: Battle)
	local started = os.clock()
	while battles[player] == battle and not battle.over do
		local result = step(battle)
		if result == nil and os.clock() - started > 180 then
			result = false
		end
		if result ~= nil then
			battle.over = true
			remote:FireClient(player, "End", result)
		else
			remote:FireClient(player, "State", battle.energy, battle.gate, battle.units)
		end
		task.wait(TICK)
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, slot: unknown)
	local battle = battles[player]
	if action == "Start" and (not battle or battle.over) then
		local fresh: Battle = {
			energy = 60, stamp = os.clock(), gate = 600, units = {}, over = false,
			towers = {
				{ at = 40, range = 12, damage = 25, reload = 0.8, ready = 0 },
				{ at = 90, range = 15, damage = 90, reload = 2.5, ready = 0 },
			},
		}
		battles[player] = fresh
		task.spawn(run, player, fresh)
	elseif action == "Deploy" and battle and not battle.over and typeof(slot) == "number" then
		local name = SQUAD[slot]
		if not name or #battle.units >= MAX_ALIVE then
			return
		end
		local kind = KINDS[name]
		refill(battle)
		if battle.energy >= kind.cost then
			battle.energy -= kind.cost
			table.insert(battle.units, { kind = name, distance = 0, hp = kind.hp })
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	battles[player] = nil
end)
```

The attack ends when the gate falls, when the player sits on full energy with nothing alive, or after three minutes. Pay rewards where `End` is decided, never from a client message. The sample sends the whole unit list ten times a second, so at scale send changes instead.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Attack length | 60 to 150 s |
| Energy | Cheapest unit every 2 to 3 s, strongest every 10 to 12 s |
| Squad size | 3 at first, up to 6 |
| First win | On the first try |
| First loss | Around level 4 or 5 |
| Failed attack reward | 30 to 50% of a win, scaled by gate damage |

## Map and interface

- Draw every tower's range before the attack starts.
- One camera that shows the whole path, or an easy swipe along it.
- Each deploy button shows cost and fills as energy arrives.
- A big gate health bar is the score.
- After a loss, mark where most units fell and suggest nothing more. The player solves it.

## Money

Passes seen in `references/games.md` include faster speed, double unit crates or currency and VIP, plus emotes, skins and cosmetic packs in larger games. Faster playback and looks are safe. If a purchase raises energy or unit power in player raids, matching becomes unfair. Random crates paid with Robux or bought currency follow `roblox-paid-random-items`.

## Common mistakes

- Levels with one correct squad that the player may not own.
- Spamming the cheapest unit always wins.
- Towers whose range cannot be seen.
- Defense damage computed on the attacker's device.
- Raids on new players by veterans.

## Test before launch

- Fire Deploy in a tight loop. Energy must never go negative.
- Press Start twice. Only one battle may pay out.
- Beat each level with the free squad, and try cheap spam on each.
- Leave mid-attack and rejoin.
- Play a level on a small phone screen.

## Related skills

`roblox-tower-defense`, `roblox-unit-tower-defense`, `roblox-enemy-ai`, `roblox-secure-remotes`, `roblox-economy-balance`, `roblox-rts-base-building`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
