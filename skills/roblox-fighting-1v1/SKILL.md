---
name: roblox-fighting-1v1
description: Build a one against one fighting or boxing game with jabs, heavies, feints, guard, stamina, counters and short ranked rounds. Use for boxing rings, martial arts duels, arm's length brawls and best of three matches.
license: MIT
metadata:
  category: games-action
---

# One against one fighting and boxing

With only two people in the ring, nothing hides a bad system. The player is reading one opponent: will they throw, fake, or wait? Make that question interesting and the game needs very little else.

`references/games.md` shows real boxing games and duel games. `references/design.md` covers matchmaking, styles, training, spectators and controls.

## Core loop

1. Step on a pad or press queue.
2. Meet one opponent in a small ring.
3. Trade jabs, look for an opening, punish a miss.
4. Manage stamina so you are not empty when it matters.
5. Win rounds, see what decided it, rematch or queue again.
6. Spend rewards on gloves, trunks and styles.

A match of two or three 60 to 90 second rounds fits a phone session.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Technical boxing | Reading and countering | Timing, guard and footwork |
| Arcade brawler | Big supers and combos | Juice and simple inputs |
| Physics fighter | Silly, unpredictable impacts | Camera and recovery |
| Career boxing | Training to a title | A fight that is still skillful when stats differ |
| Weapon duel | One decisive exchange | Charge timing and reach |

If stats can grow, keep ranked matches on equal stats.

## Build order

1. A ring, two players, jab and guard. Is waiting tense?
2. A heavy punch with a long windup and a feint that cancels it.
3. Stamina, then the knockdown and count.
4. Rounds and results (`roblox-round-system`).
5. Queue pads and rematch.
6. Rating and leaderboards (`roblox-leaderboards`).
7. Styles, cosmetics, training bag.

## The key system

The duel is a three-way choice. A heavy beats guard. A jab interrupts a heavy. Guard beats a jab. A feint cancels a heavy to bait the jab. Stamina pays for everything, so spamming loses.

```luau
-- ServerScriptService/Duel.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Punch = { windup: number, recovery: number, damage: number, cost: number }
type Boxer = { foe: Player, health: number, stamina: number, guarding: boolean, busyUntil: number, throwing: string?, token: number }

local PUNCHES: { [string]: Punch } = {
	Jab = { windup = 0.18, recovery = 0.25, damage = 5, cost = 8 },
	Heavy = { windup = 0.55, recovery = 0.5, damage = 18, cost = 22 },
}
local REACH, FEINT_COST, REGEN = 7, 6, 12

local remote = Instance.new("RemoteEvent")
remote.Name = "Duel"
remote.Parent = ReplicatedStorage
local boxers: { [Player]: Boxer } = {}

local function publish(player: Player, boxer: Boxer)
	player:SetAttribute("Health", math.floor(boxer.health))
	player:SetAttribute("Stamina", math.floor(boxer.stamina))
end

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function finish(winner: Player, loser: Player)
	boxers[winner], boxers[loser] = nil, nil
	remote:FireClient(winner, "Result", "Win")
	if loser.Parent then
		remote:FireClient(loser, "Result", "Loss")
	end
end

local function land(player: Player, boxer: Boxer, kind: string)
	local punch = PUNCHES[kind]
	local foe = boxers[boxer.foe]
	local mine, theirs = rootOf(player), rootOf(boxer.foe)
	if not foe or not mine or not theirs then
		return
	end
	local gap = theirs.Position - mine.Position
	if gap.Magnitude > REACH or mine.CFrame.LookVector:Dot(gap.Unit) < 0.5 then
		remote:FireClient(player, "Whiff")
		return
	end
	local damage = punch.damage
	if foe.guarding and kind == "Jab" then
		foe.stamina = math.max(0, foe.stamina - 4)
		damage = 0
	elseif foe.throwing == "Heavy" and kind == "Jab" then
		foe.token += 1 -- counter: the heavy is interrupted
		foe.throwing = nil
		foe.busyUntil = os.clock() + 0.6
		damage *= 2
	end
	foe.health = math.max(0, foe.health - damage)
	publish(boxer.foe, foe)
	remote:FireClient(player, "Impact", kind, damage)
	remote:FireClient(boxer.foe, "Impact", kind, damage)
	if foe.health <= 0 then
		finish(player, boxer.foe)
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, held: unknown)
	local boxer = boxers[player]
	if not boxer or typeof(action) ~= "string" then
		return
	end
	local now = os.clock()
	if action == "Guard" and typeof(held) == "boolean" then
		boxer.guarding = held and boxer.throwing == nil and now >= boxer.busyUntil
	elseif action == "Feint" and boxer.throwing == "Heavy" and boxer.stamina >= FEINT_COST then
		boxer.token += 1
		boxer.throwing = nil
		boxer.stamina -= FEINT_COST
		boxer.busyUntil = now + 0.1
		publish(player, boxer)
	elseif PUNCHES[action] and now >= boxer.busyUntil then
		local punch = PUNCHES[action]
		if boxer.stamina < punch.cost then
			return
		end
		boxer.stamina -= punch.cost
		boxer.guarding = false
		boxer.throwing = action
		boxer.busyUntil = now + punch.windup + punch.recovery
		boxer.token += 1
		local token = boxer.token
		publish(player, boxer)
		remote:FireClient(boxer.foe, "Tell", action)
		task.delay(punch.windup, function()
			if boxers[player] == boxer and boxer.token == token then
				boxer.throwing = nil
				land(player, boxer, action)
			end
		end)
	end
end)

task.spawn(function()
	while true do
		local step = task.wait(0.2)
		for player, boxer in boxers do
			local rate = if boxer.guarding then REGEN / 3 else REGEN
			boxer.stamina = math.min(100, boxer.stamina + rate * step)
			publish(player, boxer)
		end
	end
end)

local start = Instance.new("BindableEvent")
start.Name = "StartDuel"
start.Parent = game:GetService("ServerStorage")
start.Event:Connect(function(a: Player, b: Player)
	if a == b or boxers[a] or boxers[b] then
		return
	end
	for player, foe in { [a] = b, [b] = a } do
		local boxer: Boxer = { foe = foe, health = 100, stamina = 100, guarding = false, busyUntil = 0, throwing = nil, token = 0 }
		boxers[player] = boxer
		publish(player, boxer)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	local boxer = boxers[player]
	if boxer then
		finish(boxer.foe, player)
	end
end)
```

Your matchmaking script fires `StartDuel` after placing both players in the ring. Rounds, the knockdown count and rating sit on top of the `Result` message.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Jab windup | 0.18 s, too fast to react to, so it is a guess |
| Heavy windup | 0.55 s, slow enough to see on a phone |
| Stamina regeneration | 12 per second, a third while guarding |
| Reach | 7 studs, checked on the server |
| Round | 90 s, best of three |
| Match found | Under 30 s, offer a bot after that |

## Map and interface

- The ring is small enough that players cannot run away for long.
- Show both health and stamina bars at the top, large and mirrored.
- Use a side camera or a close over-the-shoulder camera with lock-on. The default camera loses the opponent (`roblox-camera`).
- Flash the word Counter when it happens. That is how players learn the system.
- Crowd and ring details stay quieter than the fighters.

## Money

Duel games checked here sell mostly cosmetics and convenience: gloves and trunks, auras, kill or knockout sounds, extra style slots, emotes, skip or multi spins and cash multipliers in career games. Never sell damage, health, reach or stamina in any mode where two players meet. If spins are bought with money, publish the odds (`roblox-paid-random-items`).

## Common mistakes

- Attacks with no stamina cost, so the fastest clicker wins.
- A guard with no counter, which makes matches stall.
- No bot or warm-up, leaving the first player alone in an empty server.
- Showing defeat with nothing learned. Say what lost the round.
- Matching a first-time player against a top-rated one.

## Test before launch

- Feint late, feint twice and feint with low stamina.
- Disconnect during a windup. The other player must win cleanly.
- Fight with 250 ms delay and check that heavies are still readable.
- Stand out of range and behind the opponent. Every punch should miss.
- Watch two beginners. Does one discover guard within a minute?

## Related skills

`roblox-melee-combat`, `roblox-round-system`, `roblox-teleport-matchmaking`, `roblox-leaderboards`, `roblox-camera`, `roblox-secure-remotes`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Animation](https://create.roblox.com/docs/animation)
- [Matchmaking](https://create.roblox.com/docs/matchmaking)
