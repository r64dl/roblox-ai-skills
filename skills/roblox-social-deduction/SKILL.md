---
name: roblox-social-deduction
description: Build a social deduction or murder mystery game with secret roles, clues, meetings, voting and fair reveals. Use for murder mystery, impostor, mafia, traitor and skinwalker games.
license: MIT
metadata:
  category: games-survival
---

# Social deduction and murder mystery

A few players know something the others do not. The game is people watching people, so the rules must create evidence and then give time to argue about it.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Roles, maps, moderation and controls are in `references/design.md`.

## Core loop

1. Each player privately learns a role.
2. Everyone moves around and does things that can be seen.
3. The hidden side strikes or sabotages.
4. Something is discovered, or a timer calls a meeting.
5. Players share what they saw and accuse or vote.
6. Roles are revealed and a new round starts quickly.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Action mystery | Chase, one armed defender | Aim on every device, short rounds |
| Task and meeting | Alibis and arguments | Tasks, vision, vote screen |
| Table mafia | Pure talk and bluffing | Phases, night actions, pacing |
| Mimic horror | Is that really my friend | Believable copies, checks |
| Many roles | Surprise combinations | Clear role cards, balance |

Use your own characters and setting. Do not copy the look of well-known party games or their crew designs.

## Build order

1. Secret roles for 5 players and a win condition.
2. The strike, with a way to notice it happened.
3. A way to clear oneself: tasks, a witness, a test.
4. Meetings and voting.
5. A second map and two extra roles.
6. Saved stats and cosmetics (`roblox-player-data`).
7. Private lobbies with rule settings.

## The key system

Secrets stay on the server. Each client is told only its own role. Never put a role in an attribute, a team, a tool or a name tag, because every client can read those. Meetings are a short server state with one vote per living player.

```luau
-- ServerScriptService/Meeting.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local MIN_PLAYERS, VOTE_TIME = 5, 30
local rng = Random.new()

local remote = Instance.new("RemoteEvent")
remote.Name = "Mystery"
remote.Parent = ReplicatedStorage

local role: { [Player]: string } = {}
local alive: { [Player]: boolean } = {}
local votes: { [Player]: Player | string }? = nil

local function assign(list: { Player })
	role, alive = {}, {}
	rng:Shuffle(list)
	local traitors = if #list >= 9 then 2 else 1
	for index, player in list do
		role[player] = if index <= traitors then "Traitor" else "Guest"
		alive[player] = true
		remote:FireClient(player, "Role", role[player])
	end
end

local function winner(): string?
	local traitors, guests = 0, 0
	for player, isAlive in alive do
		if isAlive then
			if role[player] == "Traitor" then
				traitors += 1
			else
				guests += 1
			end
		end
	end
	if traitors == 0 then
		return "Guests"
	elseif traitors >= guests then
		return "Traitors"
	end
	return nil
end

local function tally(cast: { [Player]: Player | string }): Player?
	local count: { [Player]: number } = {}
	local skips = 0
	for voter, choice in cast do
		if not alive[voter] then
			continue
		end
		if typeof(choice) == "string" then
			skips += 1
		elseif alive[choice] then
			count[choice] = (count[choice] or 0) + 1
		end
	end
	local top: Player?, best, tied = nil, skips, true
	for player, number in count do
		if number > best then
			top, best, tied = player, number, false
		elseif number == best then
			tied = true
		end
	end
	return if tied then nil else top
end

local function meeting()
	if votes or winner() then
		return
	end
	local cast: { [Player]: Player | string } = {}
	votes = cast
	remote:FireAllClients("Meeting", VOTE_TIME)
	task.wait(VOTE_TIME)
	votes = nil
	local out = tally(cast)
	if out then
		alive[out] = false
		remote:FireAllClients("Ejected", out.UserId, role[out])
	else
		remote:FireAllClients("NoEjection")
	end
	local result = winner()
	if result then
		remote:FireAllClients("Winner", result)
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, choice: unknown)
	local cast = votes
	if action ~= "Vote" or not cast or not alive[player] or cast[player] then
		return
	end
	if choice == "Skip" then
		cast[player] = "Skip"
	elseif typeof(choice) == "Instance" and choice:IsA("Player") and alive[choice] then
		cast[player] = choice
	end
end)

Players.PlayerRemoving:Connect(function(player)
	alive[player], role[player] = nil, nil
end)

local bindable = Instance.new("BindableEvent")
bindable.Name = "MysteryControl" -- the round script fires "Start" or "Meeting"
bindable.Parent = game:GetService("ServerStorage")
bindable.Event:Connect(function(action: string)
	if action == "Meeting" then
		meeting()
	elseif action == "Start" and not votes and #Players:GetPlayers() >= MIN_PLAYERS then
		assign(Players:GetPlayers())
	end
end)
```

The round script also sets `alive` to false on a strike, checks the winner when someone leaves and cancels a meeting if a new round must start. Voters stay hidden here until you decide to reveal them.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Players | 6 to 12 |
| Hidden side | 1 below 9 players, 2 from 9 |
| Action mystery round | 2 to 3 minutes |
| Task round | 6 to 10 minutes |
| Discussion and vote | 45 to 90 s total |
| Strike cooldown | 25 to 40 s |

## Map and interface

- Use named rooms so people can say where they were.
- Mix open areas with a few private corners.
- Show the role card large at the start, with one line on how to win.
- The vote screen needs faces, names, a skip button and a timer.
- Out players keep a ghost view and a small job, and cannot talk to the living.

## Money

Passes seen in `references/games.md` include weapon and emote packs, radios, VIP, extra vote counts for maps, double coins and higher chances of the special role. Skins are safe. Selling role chance means others get that role less, so state it and keep a guaranteed rotation. Never sell extra meeting votes or information. Crates follow `roblox-paid-random-items`, and trading needs `roblox-trading`.

## Common mistakes

- Roles readable from the client.
- No evidence, so every vote is a guess.
- Meetings longer than the action.
- One veteran voice deciding everything.
- Free text that skips Roblox filtering.
- Gore. A fade and a marker are enough.

## Test before launch

- Inspect what a client can see and confirm no other role is there.
- Vote twice, vote for a player who left, vote while out.
- Leave as the only traitor. The round must end.
- Play a full round with no voice and no typing, using pings only.
- Play on a phone with the vote screen open.

## Related skills

`roblox-round-system`, `roblox-text-filtering`, `roblox-chat`, `roblox-killer-vs-survivors`, `roblox-moderation-bans`, `roblox-content-policy`

## Official docs

- [Text chat overview](https://create.roblox.com/docs/chat/in-experience-text-chat)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
