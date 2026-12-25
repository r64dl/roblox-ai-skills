---
name: roblox-fishing
description: Build a fishing game with casting, bites, a fair reel fight, rarity tables, zones, rods and selling. Use for cast-and-collect, realistic angling, ice fishing or fishing tycoons.
license: MIT
metadata:
  category: games-simulator
---

# Fishing

A fishing game turns waiting into suspense. The catch is random, but the player must feel that their spot, their gear and their hands mattered.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The data model, content plan and controls are in `references/design.md`.

## Core loop

1. Cast: choose a spot and how far to throw.
2. Wait 3 to 12 seconds. Ripples, bobber dips and sound build tension.
3. Hook: react inside a short window.
4. Fight: a small skill game, harder for rarer fish.
5. Reveal: name, size, rarity, first-catch badge.
6. Sell, display or trade. Buy a rod, bait or boat that opens the next water.

One full loop should last 15 to 40 seconds early on. Longer fights belong to bosses only.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Adventure fishing | Islands, secrets, a big fish list | World variety, the index screen |
| Cast-and-collect tycoon | Fish on display earning money | Distance upgrades, plot, offline income |
| Realistic angling | Knots, lures, line tension | The fight, water and fish behavior |
| Social fishing | Sitting with friends | Mood, emotes, shared events |
| Fish and cook | Turning the catch into meals to sell | Cutting, serving, shop growth |

Choose one first. Mixing a tycoon plot with realistic tension usually pleases nobody.

## Build order

1. One pond, one rod, five fish, server-side catch. Is the bite exciting with gray boxes?
2. The fight and the reveal screen.
3. Selling, three rods, saved money and index (`roblox-player-data`).
4. A second zone with its own fish table (`roblox-loot-tables`).
5. Mutations or sizes, so an old fish can still surprise.
6. Weather, time of day and one server-wide event (`roblox-weather-daynight`).
7. Boats or fast travel, then trading (`roblox-trading`) once you have logs.

## The key system

The server picks the fish before the fight and owns the timers. The client only draws the fight and reports the result, and the server refuses results that arrive too early, too late or without a cast.

```luau
-- ServerScriptService/Fishing.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Fish = { name: string, weight: number, value: number, fight: number }
type Cast = { fish: Fish, biteAt: number, hookedAt: number? }

local ZONES: { [string]: { Fish } } = {
	Pond = {
		{ name = "Minnow", weight = 70, value = 4, fight = 2 },
		{ name = "Perch", weight = 25, value = 12, fight = 3 },
		{ name = "Golden Carp", weight = 5, value = 90, fight = 6 },
	},
}
local HOOK_WINDOW, MAX_CAST = 1.2, 60
local GRACE = 0.35 -- allowance for network delay

local remote = Instance.new("RemoteEvent")
remote.Name = "Fishing"
remote.Parent = ReplicatedStorage

local casts: { [Player]: Cast } = {}
local rng = Random.new()

local function roll(zone: { Fish }, luck: number): Fish
	local total = 0
	for _, fish in zone do
		total += fish.weight ^ (1 / luck) -- luck above 1 flattens the table
	end
	local pick = rng:NextNumber() * total
	for _, fish in zone do
		pick -= fish.weight ^ (1 / luck)
		if pick <= 0 then
			return fish
		end
	end
	return zone[1]
end

local function zoneAt(position: Vector3): string?
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = { workspace:WaitForChild("FishingZones") }
	for _, part in workspace:GetPartBoundsInRadius(position, 2, params) do
		local name = part:GetAttribute("Zone")
		if typeof(name) == "string" and ZONES[name] then
			return name
		end
	end
	return nil
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	local now = os.clock()
	local current = casts[player]
	if action == "Cast" and typeof(value) == "Vector3" and value == value then
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if current or not root or not root:IsA("BasePart") then
			return
		end
		if (root.Position - value).Magnitude > MAX_CAST then
			return
		end
		local zone = zoneAt(value)
		if not zone then
			return
		end
		local luck = math.clamp(tonumber(player:GetAttribute("Luck")) or 1, 1, 5)
		local cast: Cast = { fish = roll(ZONES[zone], luck), biteAt = now + rng:NextNumber(3, 12) }
		casts[player] = cast
		task.delay(cast.biteAt - now, function()
			if casts[player] == cast then
				remote:FireClient(player, "Bite", HOOK_WINDOW)
				task.wait(HOOK_WINDOW + GRACE)
				if casts[player] == cast and not cast.hookedAt then
					casts[player] = nil
					remote:FireClient(player, "Lost")
				end
			end
		end)
	elseif action == "Hook" and current and not current.hookedAt then
		if now >= current.biteAt then
			current.hookedAt = now
			remote:FireClient(player, "Fight", current.fish.fight)
		else
			casts[player] = nil -- pulled before the bite
			remote:FireClient(player, "Lost")
		end
	elseif action == "Landed" and current and current.hookedAt then
		casts[player] = nil
		local took = now - current.hookedAt
		if took < current.fish.fight - GRACE or took > current.fish.fight * 6 then
			remote:FireClient(player, "Lost")
			return
		end
		local fish = current.fish
		player:SetAttribute("Coins", (tonumber(player:GetAttribute("Coins")) or 0) + fish.value)
		remote:FireClient(player, "Caught", fish.name, fish.value)
	elseif action == "Cancel" then
		casts[player] = nil
	end
end)

Players.PlayerRemoving:Connect(function(player)
	casts[player] = nil
end)
```

The shortest possible fight time is the server's defense. A cheater can still win every fight, so cap what one hour can earn and log strange streaks (`roblox-anti-cheat`).

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Bite wait | 3 to 12 s, shorter with bait, never under 1.5 s |
| Hook window | 1.2 s on touch, 0.9 s on mouse |
| Common, rare, top fish | 70%, 25%, 5% in the first pond |
| First upgrade | After 4 to 6 catches |
| Second zone | After 12 to 20 minutes |
| Fish per zone | 8 to 15, with one that needs weather or night |
| Pity | Guarantee a rare after about 30 misses |

## Map and interface

- Put the first water within ten seconds of spawn, and the seller beside it.
- Every zone needs one landmark, its own water color and its own silhouette in the index.
- Show only bite, tension and progress during a fight. Hide the rest.
- The index is the long-term goal: gray shapes for unknown fish, with a hint for where to look.
- Fight controls must work with one thumb. Hold and release is enough.

## Money

Fishing games mostly sell convenience: sell from anywhere, more bag space, double experience, luck, a boat you can call, and rod skins. `references/games.md` lists real prices. Give free players the same fish list, and keep luck boosts modest and shown as exact numbers. If a purchase leads to a random result, follow `roblox-paid-random-items`.

## Common mistakes

- Letting the client say which fish was caught.
- A fight that never changes, so it becomes a chore by catch twenty.
- Rare odds with no pity and no visible progress.
- Rods that only raise a number. Give each one a trade-off, such as speed against control.
- An economy where one boss fish pays for the next five upgrades.

## Test before launch

- Cast at land, at a wall, across the map and twice at once. The server must refuse.
- Leave during a fight and rejoin. Nothing should be stuck or duplicated.
- Play the first ten minutes on a phone with 200 ms of delay.
- Simulate 100,000 rolls and compare them with the odds you display.
- Watch someone new: do they know when to press without being told?

## Related skills

`roblox-loot-tables`, `roblox-inventory`, `roblox-player-data`, `roblox-economy-balance`, `roblox-secure-remotes`, `roblox-weather-daynight`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
