---
name: roblox-unit-tower-defense
description: Build a unit collecting tower defense with summons, a loadout, placement limits, in-match upgrades and co-op waves. Use for hero, creature or troop collecting tower defense games.
license: MIT
metadata:
  category: games-strategy
---

# Unit collecting tower defense

This type joins two games. In the lobby the player collects and grows units. In the match they spend cash on a few of them to hold a path. The collection gives a reason to return, and the match gives a reason to care about the collection.

For enemy paths, wave data and targeting, use `roblox-tower-defense`. This skill covers the collecting layer and the rules that keep it fair. Real games, with links, prices and thumbnail notes, are in `references/games.md`. Data, content and controls are in `references/design.md`.

## Core loop

1. Pick a loadout of 3 to 6 units.
2. Join a map, alone or with friends.
3. Start with a little cash, place cheap units, earn from hits or waves.
4. Upgrade, add expensive units and survive the boss.
5. Take home currency and experience.
6. Summon or unlock a unit, then try a harder map.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Skill defense | Planning and teamwork | Map design, unit roles, difficulty |
| Summon collector | Rare pulls and evolving | Odds display, pity, unit looks |
| Draft or random | Making do with what appears | Fast rounds, clear synergies |
| Build the path | Designing the road too | Path tools and limits |
| Active defender | Placing units and fighting beside them | Player weapons that do not replace units |

Fans of these games often know famous characters. Design your own cast with its own shapes and names, and read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Build order

1. One lane, one unit, one enemy, placement checked by the server.
2. Four roles: cheap single target, splash, slow, and an income unit.
3. Ten waves with one boss, then tune until a new player can lose.
4. Saved unit collection and loadout (`roblox-player-data`).
5. A way to get units: fixed shop first, summons later (`roblox-paid-random-items`).
6. Co-op lobbies and teleport into matches (`roblox-teleport-matchmaking`).

## The key system

The server owns the loadout, the match cash and every placed tower. The client sends a slot number and a spot, never a unit name, a price or a damage value. Placement limits are per player and per unit, so one strong unit cannot fill the map.

```luau
-- ServerScriptService/Loadout.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Def = { limit: number, levels: { { cost: number, damage: number, range: number } } }
type Tower = { owner: Player, unit: string, level: number, spent: number, position: Vector3 }

local DEFS: { [string]: Def } = {
	Slinger = { limit = 6, levels = { { cost = 200, damage = 4, range = 16 }, { cost = 250, damage = 8, range = 18 }, { cost = 600, damage = 18, range = 22 } } },
	Frostcap = { limit = 3, levels = { { cost = 450, damage = 3, range = 14 }, { cost = 500, damage = 5, range = 17 } } },
}
local SPACING, SELL_BACK, START_CASH = 3, 0.6, 600

local remote = Instance.new("RemoteFunction")
remote.Name = "TowerAction"
remote.Parent = ReplicatedStorage

local loadouts: { [Player]: { string } } = {}
local cash: { [Player]: number } = {}
local towers: { [number]: Tower } = {}
local nextId = 0

local function setCash(player: Player, amount: number)
	cash[player] = amount
	player:SetAttribute("MatchCash", amount)
end

local function onGround(position: Vector3): boolean
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = { workspace:WaitForChild("PlaceableGround") }
	return workspace:Raycast(position + Vector3.yAxis * 2, Vector3.yAxis * -4, params) ~= nil
end

local function place(player: Player, slot: number, position: Vector3): number?
	local unit = (loadouts[player] or {})[slot]
	local def = if unit then DEFS[unit] else nil
	if not def or not onGround(position) then
		return nil
	end
	local owned = 0
	for _, tower in towers do
		if (tower.position - position).Magnitude < SPACING then
			return nil
		end
		if tower.owner == player and tower.unit == unit then
			owned += 1
		end
	end
	local cost = def.levels[1].cost
	if owned >= def.limit or (cash[player] or 0) < cost then
		return nil
	end
	setCash(player, cash[player] - cost)
	nextId += 1
	towers[nextId] = { owner = player, unit = unit, level = 1, spent = cost, position = position }
	return nextId
end

-- nothing in these handlers yields, so two requests cannot spend the same cash
remote.OnServerInvoke = function(player: Player, action: unknown, a: unknown, b: unknown): number?
	if action == "Place" and typeof(a) == "number" and typeof(b) == "Vector3" and b == b then
		return place(player, a, b)
	end
	if typeof(a) ~= "number" then
		return nil
	end
	local tower = towers[a]
	if not tower or tower.owner ~= player then
		return nil
	end
	if action == "Upgrade" then
		local nextLevel = DEFS[tower.unit].levels[tower.level + 1]
		if not nextLevel or (cash[player] or 0) < nextLevel.cost then
			return nil
		end
		setCash(player, cash[player] - nextLevel.cost)
		tower.level += 1
		tower.spent += nextLevel.cost
		return tower.level
	elseif action == "Sell" then
		towers[a] = nil
		local refund = math.floor(tower.spent * SELL_BACK)
		setCash(player, (cash[player] or 0) + refund)
		return refund
	end
	return nil
end

local function join(player: Player)
	-- replace with the loadout saved in the profile, checked against owned units
	loadouts[player] = { "Slinger", "Frostcap" }
	setCash(player, START_CASH)
end

Players.PlayerAdded:Connect(join)
for _, player in Players:GetPlayers() do
	join(player)
end

Players.PlayerRemoving:Connect(function(player)
	loadouts[player], cash[player] = nil, nil
	for id, tower in towers do
		if tower.owner == player then
			towers[id] = nil
		end
	end
end)
```

Also reject spots on the path by keeping path parts out of the ground folder and checking a small radius around the point. Your wave loop reads `towers` to deal damage, and clients need a small event to draw each placement.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Loadout slots | 4 for new players, up to 6 |
| First match | 8 to 10 minutes, hard to lose before wave 8 |
| Start cash | Enough for two cheap units |
| Sell refund | 60 to 70% of cash spent |
| Summon odds, common to top | 70, 24, 5, 1% |
| Pity | A top unit guaranteed within 80 to 100 summons |
| First new unit | After the first win |

## Map and interface

- Show the path before the first wave, with arrows.
- Color the ghost tower for valid or invalid ground, and draw its range.
- Keep cash, wave, base health and loadout on one screen edge each.
- A tower panel needs upgrade cost, next stats, target mode and sell.
- In the lobby, show the units as models that can be rotated and compared.

## Money

The passes seen in `references/games.md` include faster match speed, double coins, double luck, extra unit storage, extra loadout slots, automatic summon or skip, and unit skins. Keep speed and storage harmless. Luck passes must change the shown odds, and summons bought with Robux or bought currency must follow `roblox-paid-random-items`.

## Common mistakes

- One unit that makes the rest worthless.
- Hard maps that only a top summon can clear.
- Summon odds hidden or different from the server table.
- Matches of 30 minutes that give nothing when lost.
- Trading added before item logs exist (`roblox-trading`).

## Test before launch

- Send slot 99, a spot in the sky, and another player's tower id.
- Press upgrade and sell many times in one frame.
- Leave mid-match. Towers and cash should clear.
- Clear the first three maps using only free units.
- Simulate 100,000 summons against the displayed odds.

## Related skills

`roblox-tower-defense`, `roblox-loot-tables`, `roblox-inventory`, `roblox-paid-random-items`, `roblox-placement-system`, `roblox-reverse-attack-defense`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
