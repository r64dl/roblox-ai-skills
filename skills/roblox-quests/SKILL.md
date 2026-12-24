---
name: roblox-quests
description: Build quests, missions, daily tasks and achievements driven by game events and data. Use for story quests, daily objectives, battle pass tasks or progress tracking.
license: MIT
metadata:
  category: systems
---

# Quests

Game systems announce events ("Kill", "Collect") and the quest service listens. Combat code never mentions quests.

```luau
--!strict
type Objective = { event: string, target: string?, amount: number }
type Quest = { title: string, objectives: { Objective }, rewards: { [string]: number }, requires: string? }
type Progress = { counts: { number }, claimed: boolean }
type Data = { active: { [string]: Progress }, done: { [string]: boolean } }

local Quests: { [string]: Quest } = {
	FirstHunt = {
		title = "First hunt",
		objectives = { { event = "Kill", target = "Slime", amount = 5 }, { event = "Collect", target = "Herb", amount = 3 } },
		rewards = { Coins = 100, XP = 50 },
	},
}

local QuestService = {}

function QuestService.accept(data: Data, id: string): boolean
	local quest = Quests[id]
	if not quest or data.active[id] or data.done[id] then
		return false
	end
	if quest.requires and not data.done[quest.requires] then
		return false
	end
	data.active[id] = { counts = table.create(#quest.objectives, 0), claimed = false }
	return true
end

function QuestService.report(data: Data, event: string, target: string, amount: number)
	for id, progress in data.active do
		local quest = Quests[id]
		if quest then
			for index, objective in quest.objectives do
				if objective.event == event and (not objective.target or objective.target == target) then
					progress.counts[index] = math.min(objective.amount, progress.counts[index] + amount)
				end
			end
		end
	end
end

function QuestService.claim(data: Data, id: string): { [string]: number }?
	local quest, progress = Quests[id], data.active[id]
	if not quest or not progress then
		return nil
	end
	for index, objective in quest.objectives do
		if progress.counts[index] < objective.amount then
			return nil
		end
	end
	data.active[id] = nil
	data.done[id] = true -- mark before granting, so it cannot be claimed twice
	return quest.rewards
end

return QuestService
```

## Daily quests

Pick from a pool with a random generator seeded by the day and the user id: `Random.new(day * 1e4 + userId % 1e4)`, where `day = os.time() // 86400`. Everyone resets at the same UTC time, and a rejoin gives the same quests.

## Good quests

- State a verb, a number and a place: "Defeat 5 slimes in the meadow".
- Use tracking: a marker, a counter on the HUD, and a small celebration at each step.
- Alternate types. Five "defeat N" quests in a row feel like chores.
- Rewards should pay slightly better than ordinary play.
- Never require something that depends on another player being online.
- Avoid breaking old saves when you edit objectives. Use a new id instead.

## Related skills

`roblox-player-data`, `roblox-dialogue`, `roblox-battle-pass`, `roblox-badges`

## Official docs

- [Introduction to quest design](https://create.roblox.com/docs/production/game-design/introduction-to-quest-design)
- [Bindable events and callbacks](https://create.roblox.com/docs/scripting/events/bindable)
