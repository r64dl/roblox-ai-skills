---
name: roblox-turn-based-rpg
description: Build a turn-based RPG with a server-run battle system, speed order, skills and statuses, timed blocks, parties and roguelike runs. Use for JRPG adventures, deckbuilder dungeons and tactical battles.
license: MIT
metadata:
  category: games-rpg
---

# Turn-based RPG

Turn-based combat gives players time to think, which makes it friendly to phones and poor connections. The fun is in choices: who to hit, what to save and how to set up a friend's turn.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Battle data, statuses and content plans are in `references/design.md`.

## Core loop

1. Explore a map or pick the next node of a run.
2. Enter a battle.
3. Read what the enemy plans, then choose actions.
4. Win rewards: experience, a new skill, a relic.
5. Rest, shop or change the party.
6. Push toward the area boss.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Story adventure | Characters and places | Writing and pacing |
| Roguelike deckbuilder | Build discovery | Card and relic variety |
| Timed-action battles | Skill inside turns | Fair timing on every device |
| Creature battles | A team you raised | Type matchups (`roblox-monster-taming`) |
| Lineage grind | Rare traits | Honest odds and many viable builds |

## Build order

1. One hero against one enemy, attack and guard only, in text.
2. Speed order, three skills and one status.
3. Enemy intent shown before the player chooses.
4. A party of players sharing a battle, with a turn timer.
5. Animation and camera, with a fast mode.
6. Map, rewards and saving (`roblox-player-data`).

## The key system

One server module runs each battle. It decides whose turn it is, accepts one action from the owner of that fighter, applies it and moves on. A timer keeps the battle alive when someone walks away.

```luau
-- ServerScriptService/Battle.luau (ModuleScript)
local Players = game:GetService("Players")

export type Fighter = {
	name: string,
	owner: Player?, -- nil for enemies
	team: number,
	hp: number,
	maxHp: number,
	speed: number,
	attack: number,
	focus: number,
	guarding: boolean,
}
export type Action = { skill: string, target: number }
export type Battle = {
	fighters: { Fighter },
	waiting: Fighter?,
	answer: Action?,
	over: boolean,
}

local SKILLS = {
	Strike = { cost = 0, power = 1 },
	Heavy = { cost = 2, power = 2 },
	Guard = { cost = 0, power = 0 },
}
local TURN_LIMIT = 25
local rng = Random.new()

local Module = {}

function Module.new(fighters: { Fighter }): Battle
	return { fighters = fighters, waiting = nil, answer = nil, over = false }
end

-- Call from your RemoteEvent. Returns true if the action was accepted.
function Module.submit(battle: Battle, player: Player, skill: unknown, target: unknown): boolean
	local actor = battle.waiting
	if not actor or actor.owner ~= player or battle.answer then
		return false
	end
	if typeof(skill) ~= "string" or typeof(target) ~= "number" then
		return false
	end
	local data = SKILLS[skill]
	local victim = battle.fighters[target] -- nil for fractions, NaN and out of range
	if not data or not victim or victim.hp <= 0 or actor.focus < data.cost then
		return false
	end
	if skill ~= "Guard" and victim.team == actor.team then
		return false
	end
	local action: Action = { skill = skill :: string, target = target }
	battle.answer = action
	return true
end

local function living(battle: Battle, team: number): { number }
	local list = {}
	for index, fighter in battle.fighters do
		if fighter.team == team and fighter.hp > 0 then
			table.insert(list, index)
		end
	end
	return list
end

local function fallback(battle: Battle, actor: Fighter): Action
	local foes = living(battle, if actor.team == 1 then 2 else 1)
	if actor.owner or #foes == 0 then
		return { skill = "Guard", target = table.find(battle.fighters, actor) or 1 }
	end
	local skill = if actor.focus >= SKILLS.Heavy.cost then "Heavy" else "Strike"
	return { skill = skill, target = foes[rng:NextInteger(1, #foes)] }
end

local function apply(battle: Battle, actor: Fighter, action: Action)
	local data = SKILLS[action.skill]
	local victim = battle.fighters[action.target]
	actor.focus -= data.cost
	if action.skill == "Guard" then
		actor.guarding = true
		actor.focus += 1
		return
	end
	local damage = math.floor(actor.attack * data.power * rng:NextNumber(0.9, 1.1))
	if victim.guarding then
		damage = math.floor(damage / 2)
	end
	victim.hp = math.max(victim.hp - damage, 0)
	if action.skill == "Strike" then
		actor.focus += 1
	end
end

-- Yields until one side is gone. show sends the state to clients.
function Module.run(battle: Battle, show: (Battle) -> ()): number?
	for _ = 1, 100 do -- round cap, so no battle lasts forever
		local order = table.clone(battle.fighters)
		table.sort(order, function(a: Fighter, b: Fighter)
			return a.speed > b.speed
		end)
		for _, actor in order do
			if actor.hp <= 0 then
				continue
			end
			actor.guarding = false
			battle.answer = nil
			local owner = actor.owner
			if owner and owner.Parent == Players then
				battle.waiting = actor
				show(battle)
				local deadline = os.clock() + TURN_LIMIT
				while not battle.answer and owner.Parent == Players and os.clock() < deadline do
					task.wait(0.1)
				end
				battle.waiting = nil
			end
			apply(battle, actor, battle.answer or fallback(battle, actor))
			show(battle)
			task.wait(0.8) -- time for the animation
			for team = 1, 2 do
				if #living(battle, team) == 0 then
					battle.over = true
					return if team == 1 then 2 else 1
				end
			end
		end
	end
	battle.over = true
	return nil
end

return Module
```

Keep every battle in its own table so many can run at once. Send clients names and health only, and pay rewards after `run` returns.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Normal fight | 3 to 5 rounds, under 90 seconds |
| Boss fight | 8 to 12 rounds |
| Turn timer in co-op | 20 to 30 s, shorter after a timeout |
| Skills shown at once | 4 to 6 |
| Timed block window | 0.3 s or more, judged with delay in mind |

## Map and interface

- Put the turn order on screen as a row of portraits.
- Show each enemy's next move with an icon and a number.
- Tap a skill, tap a target, done. Preview the damage before confirming.
- Offer a speed toggle and skip for repeated animations.

## Money

Games of this type mostly sell trait or family rerolls and storage, extra save slots, faster battles, classes or characters, cosmetics and supporter passes. `references/games.md` lists real prices. Show odds before any paid random pull, directly or through bought currency (`roblox-paid-random-items`).

## Common mistakes

- Animations so long that the tenth fight is a chore.
- Attack always being the right choice.
- One player's long think freezing three others.
- Status effects with no icon or explanation.
- Losing an hour of run to one disconnect.

## Test before launch

- Send actions out of turn, twice, and at your own team.
- Leave during your turn. The battle must go on.
- Run 1,000 automatic battles and look for endless ones.
- Read every screen on a small phone.

## Related skills

`roblox-dialogue`, `roblox-player-data`, `roblox-ui-layout`, `roblox-loot-tables`, `roblox-monster-taming`, `roblox-secure-remotes`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Modules](https://create.roblox.com/docs/scripting/module)
