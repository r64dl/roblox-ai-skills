---
name: roblox-pet-care
description: Build a pet care and adoption game with gentle needs, care actions, growth stages, following pets, homes and safe trading. Use for adopt-a-pet, raise-a-creature, baby care or animal rescue games.
license: MIT
metadata:
  category: games-roleplay
---

# Pet care and adoption

A pet is a reason to come back that does not feel like a chore. The player looks after something that answers, grows and shows their care to friends.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Data, growth and trading safety are in `references/design.md`. For egg hatching and stat pets, read `roblox-pet-collecting` and `roblox-pets`.

## Core loop

1. Adopt a first pet for free and name it.
2. Read what it wants from its face and a small icon.
3. Go somewhere to feed, wash, play or rest it.
4. Earn coins and growth.
5. Buy a bed, toy, outfit or bigger home.
6. See it grow up, then adopt another or help a friend.

The first need should be met within a minute, with a visible reaction.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Town adoption | Home, pets and friends | Homes, cute reactions, social places |
| Rescue shelter | Helping a shy animal | Trust building, stories |
| Creature raising | Watching forms change | Growth stages worth waiting for |
| Pet shop or clinic | Caring as a job | Customers, stations, teamwork |
| Family roleplay | Raising a child character | Safe actions, milestones |

## Build order

1. One animal that follows you and has one need. Is it charming with no rewards?
2. Three care stations and coins.
3. Saved pets (`roblox-player-data`).
4. Growth with a new model per stage.
5. Home and furniture (`roblox-placement-system`).
6. Trading last (`roblox-trading`).

## The key system

Needs are not ticked every frame. The server stores a value and a time, and works out the current value when asked. That is cheap, survives leaving and cannot be faked. Care only counts at the matching station, and only helps growth when the pet needed it.

```luau
-- ServerScriptService/PetCare.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Need = { value: number, at: number }
type Pet = { kind: string, growth: number, needs: { [string]: Need } }

local DRAIN_PER_HOUR: { [string]: number } = { Feed = 40, Wash = 20, Play = 60 }
local FLOOR = 20 -- needs never fall below this, pets are never harmed
local STARTERS: { [string]: boolean } = { Pebblepup = true, Mallowcat = true }

local remote = Instance.new("RemoteEvent")
remote.Name = "PetCare"
remote.Parent = ReplicatedStorage

local pets: { [Player]: Pet } = {}
local lastCare: { [Player]: number } = {}
local stations = workspace:WaitForChild("PetStations")

local function current(need: Need, rate: number, now: number): number
	local elapsed = math.max(now - need.at, 0)
	return math.clamp(need.value - rate * elapsed / 3600, FLOOR, 100)
end

local function near(player: Player, action: string): boolean
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return false
	end
	for _, station in stations:GetChildren() do
		if station.Name == action and station:IsA("BasePart") then
			if (station.Position - root.Position).Magnitude <= 12 then
				return true
			end
		end
	end
	return false
end

local function send(player: Player, pet: Pet)
	local now = os.time()
	local view: { [string]: number } = {}
	for action, need in pet.needs do
		view[action] = math.floor(current(need, DRAIN_PER_HOUR[action], now))
	end
	remote:FireClient(player, pet.kind, pet.growth, view)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, arg: unknown)
	if typeof(action) ~= "string" then
		return
	end
	local pet = pets[player]
	local now = os.time()
	if action == "Adopt" then
		if not pet and typeof(arg) == "string" and STARTERS[arg] then
			local needs: { [string]: Need } = {}
			for name in DRAIN_PER_HOUR do
				needs[name] = { value = 50, at = now }
			end
			pets[player] = { kind = arg, growth = 0, needs = needs }
			send(player, pets[player])
		end
		return
	end
	if not pet then
		return
	end
	local need = pet.needs[action]
	if not need or os.clock() - (lastCare[player] or 0) < 3 or not near(player, action) then
		return
	end
	lastCare[player] = os.clock()
	local before = current(need, DRAIN_PER_HOUR[action], now)
	need.value = math.min(before + 35, 100)
	need.at = now
	if before < 70 then
		pet.growth += 1
		player:SetAttribute("Coins", (tonumber(player:GetAttribute("Coins")) or 0) + 8)
	end
	send(player, pet)
end)

Players.PlayerRemoving:Connect(function(player)
	pets[player] = nil
	lastCare[player] = nil
end)
```

Load `pets[player]` from saved data before accepting `Adopt`, or a slow load could overwrite a real pet. Because each need stores a timestamp, an absence only lowers it to the floor.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Need drain | Play in 1.5 hours, food in 2, bath in 4 |
| Care cooldown | 3 seconds |
| Growth stages | 4, at about 0, 12, 40 and 100 care points |
| First toy | After 5 care actions |
| Stations | Reachable in under 30 seconds |

## Map and interface

- Show one icon above the pet for the lowest need, not three bars.
- Move pets on each client so they follow smoothly.
- Make stations big and obvious: bowl, tub, ball field, bed.
- Homes are where players show pets off, so allow visits with permission.

## Money

Listed games sell extra pet slots, homes, vehicles, double income, faster growth, sitter helpers that handle a need and special pets. Never sell relief from a punishment you created. If eggs or boxes give random pets, follow `roblox-paid-random-items`.

## Common mistakes

- Pets that get sick or run away when a player is absent.
- Needs that demand attention every minute.
- Following pets simulated on the server, which jitter.
- Trading with no confirmation, so children lose favorites.

## Test before launch

- Spam care, care from across the map and adopt twice.
- Change stored times to a week ago and check the floor.
- Leave during a load and rejoin.
- Fill a server with everyone's pets following.

## Related skills

`roblox-pets`, `roblox-pet-collecting`, `roblox-trading`, `roblox-player-data`, `roblox-placement-system`, `roblox-paid-random-items`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
