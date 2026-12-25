---
name: roblox-idle-clicker
description: Build a clicker or idle game with server counted clicks, generators, growing costs, offline earnings, rebirths and readable big numbers. Use for clicker simulators, idle tycoon style incrementals or click to gain games.
license: MIT
metadata:
  category: games-simulator
---

# Idle and clicker games

A clicker is a promise that the number will grow faster soon. Tapping starts it, buying things that tap for you keeps it, and a reset that makes everything quicker renews it.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Curves, layers and controls are in `references/design.md`.

## Core loop

1. Click and see the number jump.
2. Buy something that raises each click.
3. Buy a generator that earns without clicks.
4. Reach a milestone that changes the screen or opens a place.
5. Rebirth for a permanent multiplier and do it again, faster.
6. Leave, return, collect what was earned.

The first purchase should happen within 15 seconds.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Pure incremental | Discovering new layers | Curves, upgrade variety |
| Click to train | A body or weapon growing | Visible change, worlds |
| Clicker with race or obby | Using the number | The course |
| Unit idle | An army that fights alone | Unit variety |
| Gag clicker | A silly goal | Surprises along the way |

## Build order

1. A button, a number and one upgrade. Is pressing it pleasant?
2. Three generators with rising costs.
3. Saved data and offline earnings (`roblox-player-data`).
4. Milestones that change the world.
5. Rebirth.
6. Pets or a second currency, only after the first hour is good.

## The key system

The server owns the money. Clients send clicks in small batches, the server limits how many it accepts, and generators pay from elapsed time so no loop has to run for income to be correct.

```luau
-- ServerScriptService/Clicker.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Generator = { base: number, growth: number, rate: number }
type State = {
	coins: number, clickPower: number, owned: { [string]: number },
	collected: number, allowance: number, refilled: number,
}

local GENERATORS: { [string]: Generator } = {
	Helper = { base = 15, growth = 1.15, rate = 0.5 },
	Press = { base = 200, growth = 1.15, rate = 6 },
	Factory = { base = 3000, growth = 1.15, rate = 70 },
}
local MAX_CPS, BURST = 12, 24

local remote = Instance.new("RemoteEvent")
remote.Name = "Clicker"
remote.Parent = ReplicatedStorage

local states: { [Player]: State } = {}

local function collect(state: State)
	local now = os.clock()
	local rate = 0
	for name, count in state.owned do
		rate += GENERATORS[name].rate * count
	end
	state.coins += rate * (now - state.collected)
	state.collected = now
end

local function cost(generator: Generator, owned: number): number
	return math.floor(generator.base * generator.growth ^ owned)
end

local function publish(player: Player, state: State)
	player:SetAttribute("Coins", math.floor(state.coins))
	player:SetAttribute("ClickPower", state.clickPower)
	for name in GENERATORS do
		player:SetAttribute(name, state.owned[name] or 0)
	end
end

Players.PlayerAdded:Connect(function(player)
	-- load saved values here before creating the state
	local now = os.clock()
	states[player] = {
		coins = 0, clickPower = 1, owned = {},
		collected = now, allowance = BURST, refilled = now,
	}
	publish(player, states[player])
end)

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	local state = states[player]
	if not state then
		return
	end
	if action == "Click" and typeof(value) == "number" and value == value then
		local now = os.clock()
		state.allowance = math.min(BURST, state.allowance + (now - state.refilled) * MAX_CPS)
		state.refilled = now
		local accepted = math.clamp(math.floor(value), 0, math.floor(state.allowance))
		state.allowance -= accepted
		state.coins += accepted * state.clickPower
	elseif action == "Buy" and typeof(value) == "string" then
		local generator = GENERATORS[value]
		if not generator then
			return
		end
		collect(state)
		local owned = state.owned[value] or 0
		local price = cost(generator, owned)
		if state.coins < price then
			return
		end
		state.coins -= price
		state.owned[value] = owned + 1
	elseif action == "Upgrade" then
		collect(state)
		local price = math.floor(50 * 1.6 ^ (state.clickPower - 1))
		if state.coins >= price then
			state.coins -= price
			state.clickPower += 1
		end
	end
	publish(player, state)
end)

Players.PlayerRemoving:Connect(function(player)
	states[player] = nil -- save first in a real game
end)

while true do
	task.wait(1)
	for player, state in states do
		collect(state)
		publish(player, state)
	end
end
```

A `Players.PlayerAdded` handler added late can miss a player in Studio, so also loop over `Players:GetPlayers()` in real code. Offline earnings use saved `os.time()`, never a clock the client sends.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| First upgrade | 10 to 20 clicks |
| First generator | Under 1 minute |
| Cost growth per purchase | 1.12 to 1.18 |
| Clicks accepted | 12 per second |
| Offline earnings | 50 percent rate, up to 8 hours |
| First rebirth | 20 to 40 minutes |

## Map and interface

- The number is the hero. Show it large, with per second below.
- Each buy button shows price, gain and time until affordable.
- Write 1.25M instead of 1250000, and keep suffixes consistent.
- Give the world one thing that grows with progress.

## Money

These games sell auto click, auto rebirth, double earnings, longer offline time, extra pet slots and VIP, as `references/games.md` shows. Auto click is a comfort, so consider making a slow version free. Sell a permanent perk as a pass and consumable boosts as developer products (`roblox-developer-products`).

## Common mistakes

- One remote per click.
- Income added in a loop that drifts or stops when the server lags.
- A wall of an hour with nothing to buy.
- Rebirth that feels like pure loss.

## Test before launch

- Send a million clicks at once. Only the allowance counts.
- Buy with exactly enough, and twice quickly.
- Change nothing and rejoin after an hour.

## Related skills

`roblox-simulator`, `roblox-economy-balance`, `roblox-player-data`, `roblox-secure-remotes`, `roblox-ui-design`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
- [Passes](https://create.roblox.com/docs/production/monetization/passes)
