---
name: roblox-bunker-paranoia
description: Build a knock at the door shelter game with visitors, team votes, limited supplies, hidden impostors and delayed consequences. Use for bunker survival, let them in games and house sitting horror.
license: MIT
metadata:
  category: games-survival
---

# Knock at the door and bunker paranoia

Someone is outside and says they need help. Letting them in might save a friend or doom everyone, and the shelter has only so much food. The tension lives in the argument before the door opens.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Visitor writing, rooms and controls are in `references/design.md`. For judging visitors one by one as a job, see `roblox-anomaly`.

## Core loop

1. Day: search, cook, repair and decorate.
2. A knock. Look, listen and question.
3. The group decides to open or refuse.
4. Life goes on with that choice inside.
5. Night: the truth begins to show.
6. Act on suspicion, then count who is left.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Door judgment | Reading a stranger | Clues, dialogue |
| Supply shelter | Rationing as a team | Food, votes, events |
| Cozy hideout | Making a home | Furniture, mood |
| Not quite family | A story that turns | Acting, staging, endings |
| Zombie holdout | Defending walls | Traps, night waves |

Write your own visitors and monsters. Keep the fear about trust, not about real disasters or groups of real people.

## Build order

1. A door, a peephole and two visitors. Do testers argue?
2. The group vote with a timer.
3. A consequence that arrives one night later.
4. Food that each extra person consumes.
5. Questions and tools to check visitors.
6. Several endings and a saved journal (`roblox-player-data`).

## The key system

The server keeps the truth about every visitor. Players vote, the majority decides, and a guest's nature only shows when night falls.

```luau
-- ServerScriptService/Door.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Visitor = { id: string, line: string, hostile: boolean, gift: number }

local VISITORS: { Visitor } = {
	{ id = "Neighbor", line = "My heater died. I brought soup.", hostile = false, gift = 3 },
	{ id = "Courier", line = "Parcel for you. It is very late, I know.", hostile = false, gift = 1 },
	{ id = "Cousin", line = "Do not you remember me? Open up.", hostile = true, gift = 0 },
}
local VOTE_TIME = 20
local rng = Random.new()

local door = Instance.new("RemoteEvent")
door.Name = "Door"
door.Parent = ReplicatedStorage

local queue = table.clone(VISITORS)
local votes: { [Player]: boolean }? = nil
local guests: { Visitor } = {}
local food = 10

local function alive(player: Player): boolean
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	return humanoid ~= nil and humanoid.Health > 0
end

door.OnServerEvent:Connect(function(player: Player, open: unknown)
	local current = votes
	if current and typeof(open) == "boolean" and alive(player) then
		current[player] = open -- a player may change their mind until time is up
		local total = 0
		for _ in current do
			total += 1
		end
		door:FireAllClients("Voted", total)
	end
end)

local function knock()
	if votes or #queue == 0 then
		return
	end
	local visitor = table.remove(queue, rng:NextInteger(1, #queue)) :: Visitor
	local current: { [Player]: boolean } = {}
	votes = current
	door:FireAllClients("Knock", visitor.id, visitor.line, VOTE_TIME) -- never send hostile
	task.wait(VOTE_TIME)
	votes = nil
	local yes, no = 0, 0
	for player, choice in current do
		if player.Parent == Players and alive(player) then
			if choice then
				yes += 1
			else
				no += 1
			end
		end
	end
	local opened = yes > no -- a tie or silence keeps the door shut
	if opened then
		table.insert(guests, visitor)
		food += visitor.gift
	end
	door:FireAllClients("Result", visitor.id, opened)
end

local function nightfall()
	food = math.max(food - #Players:GetPlayers() - #guests, 0)
	for index = #guests, 1, -1 do
		if guests[index].hostile then
			food = math.max(food - 4, 0)
			door:FireAllClients("Attack", guests[index].id)
			table.remove(guests, index)
		end
	end
	door:FireAllClients("Morning", food, #guests)
end

Players.PlayerRemoving:Connect(function(player)
	if votes then
		votes[player] = nil
	end
end)

local director = Instance.new("BindableEvent")
director.Name = "DoorDirector" -- the day script fires "Knock" or "Night"
director.Parent = game:GetService("ServerStorage")
director.Event:Connect(function(event: string)
	if event == "Knock" then
		knock()
	elseif event == "Night" then
		nightfall()
	end
end)
```

A real run needs many more visitors, several versions of each so the same face is sometimes safe, and a reset when a new group starts. When food hits zero, weaken players slowly and give a day to fix it.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Run length | 7 to 15 days, 20 to 35 minutes |
| Knocks per day | 1 to 2 |
| Vote time | 20 to 30 s |
| Hostile share | About one third |
| Clues per hostile visitor | At least one that careful players can find |
| Players | 1 to 6 |

## Map and interface

- Put the door, the peephole and the food store in one view of each other.
- Show the visitor's words as text as well as audio.
- Show who has voted, and reveal how only after.
- Keep food as a visible pile.
- Make the shelter warm, so opening the door feels risky.

## Money

Passes seen in `references/games.md` include better flashlights, quieter movement, starter packs, furniture and home comforts, extra storage, faster pickup and skins. Sell comfort and decoration. Do not sell the truth about a visitor, or votes that count twice. Random boxes follow `roblox-paid-random-items`.

## Common mistakes

- Guessing with no clues, which makes losses feel random.
- Always correct to refuse, so nobody opens.
- One loud player deciding for all.
- Long days with nothing between knocks.
- Gore where a shadow and a sound would do.

## Test before launch

- Vote repeatedly, vote while dead, leave mid-vote.
- Play ten runs that always refuse and ten that always open. Both should sometimes fail.
- Play solo.
- Check that nothing sent to clients names the hostile ones.
- Set maturity answers honestly (`roblox-content-policy`).

## Related skills

`roblox-anomaly`, `roblox-night-survival`, `roblox-dialogue`, `roblox-social-deduction`, `roblox-horror`, `roblox-text-filtering`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
