---
name: roblox-tennis-combat-sports
description: Build tennis, table tennis, badminton, wrestling, sumo, arm wrestling and other one against one sports with timing, stamina, rallies, pins and referee calls. Use for duel style or tournament sport games.
license: MIT
metadata:
  category: games-sports
---

# Tennis, wrestling and other sports

These are duels with a referee. Two players read each other, spend energy and wait for the opening. Because only two act, the watchers and the queue need care.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Racket rallies, moves, tournaments and content are in `references/design.md`.

## Core loop

1. Step up: challenge, queue or enter a bracket.
2. Trade actions that have timing and a cost.
3. Read the opponent and find the opening.
4. Finish: a winner past them, a pin, a push out.
5. Gain rank and cosmetics, rematch or rotate.

A bout or game of 1 to 4 minutes is right. Offer rematch at once.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Racket sports | Placement and long rallies | Ball arcs, swing timing |
| Wrestling | Big moves and drama | Readable grapples, pins |
| Sumo and push out | Simple, instant | Weight feel, ring edge |
| Arm wrestling and strength | Growth and bragging | Training loop, contest rhythm |
| Ability racket | Powers with a ball | Counters and clarity |

## Build order

1. Two players, one action each, one way to win.
2. A second action that beats the first.
3. Stamina, referee calls and a score.
4. Bots at three skill levels.
5. Queue, bracket and spectating (`roblox-teleport-matchmaking`, `roblox-camera`).
6. Styles, entrances and records (`roblox-player-data`).

## The key system

A wrestling exchange. Strikes drain the opponent, a tired opponent can be pinned, and kicking out takes presses that get harder as health falls. The server owns stamina, range, cooldowns and the count.

```luau
-- ServerScriptService/Bout.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Fighter = { health: number, stamina: number, readyAt: number, blocking: boolean, opponent: Player }
type Pin = { attacker: Player, presses: number, needed: number, lastPress: number }

local MOVES: { [string]: { cost: number, damage: number, cooldown: number } } = {
	Jab = { cost = 8, damage = 6, cooldown = 0.6 },
	Slam = { cost = 30, damage = 22, cooldown = 2 },
}

local remote = Instance.new("RemoteEvent")
remote.Name = "Bout"
remote.Parent = ReplicatedStorage

local fighters: { [Player]: Fighter } = {}
local pins: { [Player]: Pin } = {} -- keyed by the player being pinned

local function close(a: Player, b: Player): boolean
	local ra = a.Character and a.Character:FindFirstChild("HumanoidRootPart")
	local rb = b.Character and b.Character:FindFirstChild("HumanoidRootPart")
	return ra ~= nil and rb ~= nil and ra:IsA("BasePart") and rb:IsA("BasePart") and (ra.Position - rb.Position).Magnitude < 7
end

local function finish(winner: Player, loser: Player)
	fighters[winner], fighters[loser] = nil, nil
	pins[winner], pins[loser] = nil, nil
	remote:FireAllClients("Result", winner, loser)
end

local function begin(a: Player, b: Player)
	if a == b or fighters[a] or fighters[b] then
		return
	end
	fighters[a] = { health = 100, stamina = 100, readyAt = 0, blocking = false, opponent = b }
	fighters[b] = { health = 100, stamina = 100, readyAt = 0, blocking = false, opponent = a }
	remote:FireAllClients("Start", a, b)
end

local function startPin(player: Player, me: Fighter, them: Fighter)
	local target = me.opponent
	if pins[target] or pins[player] or them.health > 45 or not close(player, target) then
		return
	end
	local needed = 4 + math.floor((45 - them.health) / 4)
	local pin: Pin = { attacker = player, presses = 0, needed = needed, lastPress = 0 }
	pins[target] = pin
	remote:FireAllClients("Pin", player, target, needed)
	task.spawn(function()
		for count = 1, 3 do
			task.wait(1)
			if pins[target] ~= pin then
				return
			end
			remote:FireAllClients("Count", count)
		end
		finish(player, target)
	end)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	local me = fighters[player]
	if not me or typeof(action) ~= "string" then
		return
	end
	local them = fighters[me.opponent]
	if not them then
		return
	end
	local now = os.clock()
	local pin = pins[player]
	if pin then
		if action == "Kick" and now - pin.lastPress > 0.12 then
			pin.lastPress = now
			pin.presses += 1
			if pin.presses >= pin.needed then
				pins[player] = nil
				me.health = math.min(me.health + 8, 100)
				remote:FireAllClients("KickOut", player)
			end
		end
		return
	end
	if action == "Block" then
		me.blocking = value == true
	elseif action == "Pin" then
		startPin(player, me, them)
	else
		local move = MOVES[action]
		if not move or me.blocking or now < me.readyAt or me.stamina < move.cost or pins[me.opponent] then
			return
		end
		me.readyAt = now + move.cooldown
		me.stamina -= move.cost
		if close(player, me.opponent) then
			local damage = if them.blocking then move.damage * 0.25 else move.damage
			them.health = math.max(them.health - damage, 0)
			remote:FireAllClients("Hit", player, me.opponent, action, them.health)
		end
	end
end)

task.spawn(function()
	while true do
		local dt = task.wait(0.25)
		for _, fighter in fighters do
			local rate = if fighter.blocking then 3 else 12
			fighter.stamina = math.min(fighter.stamina + rate * dt, 100)
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	local me = fighters[player]
	if me then
		finish(me.opponent, player)
	end
end)

local challenge = Instance.new("BindableEvent")
challenge.Name = "Begin"
challenge.Parent = script
challenge.Event:Connect(begin)
```

Call `Begin` from your ring or queue code once both players accept.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Bout length | 2 to 3 minutes, judged on health at time |
| Pin threshold | 45 of 100 health |
| Kick out presses | 4 at the threshold, about 15 when empty |
| Tennis swing window | 0.2 s |
| Racket game | First to 7 |
| Queue wait with bots | Under 15 s |

## Map and interface

- Ring or court in the middle of the hub so people can watch.
- Health and stamina as two bars with icons.
- Big referee words: fault, out, one, two, three.
- Spectator seats and a side camera.

## Money

These games mostly sell extra career slots, taunts and finisher effects, max skill or double earning passes, booth or club space and styles. `references/games.md` lists real prices. Do not sell damage in player against player modes. Real wrestling promotions, wrestlers and tournament names are licensed property, so invent your own roster and events (see [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)). Keep violence cartoonish and answer the maturity questions honestly (`roblox-content-policy`).

## Common mistakes

- One best move to repeat.
- Stun chains with no escape.
- Mashing so fast that only auto clickers win.
- Long entrances that nobody can skip.
- Nothing for the other ten people in the server.

## Test before launch

- Fire moves from across the arena and without stamina.
- Leave during a count.
- Use a very fast repeated kick input.
- Two phones against each other with delay.
- Watch a bout as a spectator and check you can follow it.

## Related skills

`roblox-melee-combat`, `roblox-animation`, `roblox-ragdoll`, `roblox-secure-remotes`, `roblox-leaderboards`, `roblox-teleport-matchmaking`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Security tactics](https://create.roblox.com/docs/scripting/security/security-tactics)
- [Accessibility](https://create.roblox.com/docs/production/publishing/accessibility)
