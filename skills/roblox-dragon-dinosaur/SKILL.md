---
name: roblox-dragon-dinosaur
description: Build a dragon or dinosaur game where players hatch, feed and grow a creature through life stages, survive, fly or hunt, collect species and breed. Use for creature survival, dragon riding and dino parks.
license: MIT
metadata:
  category: games-rpg
---

# Dragons, dinosaurs and creatures

The promise is size. A player begins small enough to hide under a leaf and ends as the thing others run from, or raises a companion that can carry them across the sky. Every system should make growth visible.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Species data, flight and breeding are in `references/design.md`.

## Core loop

1. Hatch or spawn as a young creature.
2. Find food and water, and avoid bigger things.
3. Grow to the next stage and gain an ability.
4. Explore farther, hunt, or join a group.
5. Nest, breed or earn a new species.
6. Start again with a different body.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Survival sim | Tension, packs, growing up | Animation, scent and sound |
| Pet dragon RPG | Collecting and riding | Flight and variety |
| Park builder | Showing creatures to visitors | Building and guests |
| Egg heist | Stealing and escaping | Guardian chases |
| Training racer | Numbers and speed | Clear gains |

Body design matters more here than in most games. Use original or natural forms. Dragons and dinosaurs are free for anyone to imagine, but a film's creature design, a toy line or a park brand is not (see the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)).

## Build order

1. One creature that walks, turns and calls well at three sizes (`roblox-procedural-animation`).
2. Food, water and growth.
3. One attack and one defense, with teams or packs.
4. A second and third species with different jobs.
5. Saving growth (`roblox-player-data`), nests and cosmetics.
6. Flight or swimming.

## The key system

The server runs hunger, thirst and growth. Food and water are tagged parts in the world with a limited amount, so players gather around them and meet.

```luau
-- ServerScriptService/Growth.server.luau
-- Food parts have the tag Food and an Amount attribute. Water parts have the tag Water.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Stage = { name: string, growth: number, scale: number, health: number, speed: number }
type Body = { hunger: number, thirst: number, growth: number, stage: number, nextBite: number }

local STAGES: { Stage } = {
	{ name = "Hatchling", growth = 0, scale = 0.4, health = 60, speed = 20 },
	{ name = "Juvenile", growth = 240, scale = 0.7, health = 150, speed = 22 },
	{ name = "Adult", growth = 900, scale = 1, health = 350, speed = 24 },
	{ name = "Elder", growth = 2400, scale = 1.25, health = 500, speed = 22 },
}
local TICK = 2

local remote = Instance.new("RemoteEvent")
remote.Name = "Feed"
remote.Parent = ReplicatedStorage

local bodies: { [Player]: Body } = {}

local function apply(player: Player, body: Body)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not character or not humanoid then
		return
	end
	local stage = STAGES[body.stage]
	local ratio = humanoid.Health / math.max(humanoid.MaxHealth, 1)
	character:ScaleTo(stage.scale)
	humanoid.MaxHealth = stage.health
	humanoid.Health = stage.health * ratio
	humanoid.WalkSpeed = stage.speed
	player:SetAttribute("Stage", stage.name)
end

local function reset(player: Player)
	local body: Body = { hunger = 100, thirst = 100, growth = 0, stage = 1, nextBite = 0 }
	bodies[player] = body -- load saved growth here
end

local function tick()
	for player, body in bodies do
		local character = player.Character
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if not humanoid or humanoid.Health <= 0 then
			continue
		end
		body.hunger = math.max(body.hunger - TICK * 0.25, 0)
		body.thirst = math.max(body.thirst - TICK * 0.35, 0)
		if body.hunger == 0 or body.thirst == 0 then
			humanoid:TakeDamage(humanoid.MaxHealth * 0.03)
		elseif body.hunger > 40 and body.thirst > 40 then
			body.growth += TICK
			local nextStage = STAGES[body.stage + 1]
			if nextStage and body.growth >= nextStage.growth then
				body.stage += 1
				apply(player, body)
				remote:FireAllClients("Grew", player, body.stage)
			end
		end
		player:SetAttribute("Hunger", math.ceil(body.hunger))
		player:SetAttribute("Thirst", math.ceil(body.thirst))
	end
end

local function inReach(root: BasePart, source: BasePart, scale: number): boolean
	local point = source.CFrame:PointToObjectSpace(root.Position)
	local half = source.Size / 2
	local closest = Vector3.new(
		math.clamp(point.X, -half.X, half.X),
		math.clamp(point.Y, -half.Y, half.Y),
		math.clamp(point.Z, -half.Z, half.Z)
	)
	return (point - closest).Magnitude <= 5 + 5 * scale
end

remote.OnServerEvent:Connect(function(player: Player, source: unknown)
	local body = bodies[player]
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not body or not humanoid or humanoid.Health <= 0 or os.clock() < body.nextBite then
		return
	end
	if not root or not root:IsA("BasePart") then
		return
	end
	if typeof(source) ~= "Instance" or not source:IsA("BasePart") or not source:IsDescendantOf(workspace) then
		return
	end
	if not inReach(root, source, STAGES[body.stage].scale) then
		return
	end
	body.nextBite = os.clock() + 1
	if CollectionService:HasTag(source, "Water") then
		body.thirst = math.min(body.thirst + 20, 100)
	elseif CollectionService:HasTag(source, "Food") then
		local amount = tonumber(source:GetAttribute("Amount")) or 0
		if amount > 0 and body.hunger < 100 then
			source:SetAttribute("Amount", amount - 1)
			body.hunger = math.min(body.hunger + 15, 100)
			if amount - 1 <= 0 then
				source:Destroy() -- your spawner replaces it later
			end
		end
	end
end)

local function join(player: Player)
	reset(player)
	if player.Character then
		apply(player, bodies[player])
	end
	player.CharacterAdded:Connect(function()
		task.wait(0.5) -- let the character finish loading
		local body = bodies[player]
		if body then
			body.hunger, body.thirst = 100, 100 -- no starving on arrival
			apply(player, body)
		end
	end)
end

Players.PlayerAdded:Connect(join)
for _, player in Players:GetPlayers() do
	task.spawn(join, player)
end
Players.PlayerRemoving:Connect(function(player)
	bodies[player] = nil -- save growth first
end)

while true do
	task.wait(TICK)
	tick()
end
```

Decide what death costs before writing more. This sample keeps growth on respawn; a harsher game calls `reset` there.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Hunger full to empty | About 7 minutes |
| First new stage | 4 minutes |
| Adult | 15 to 20 minutes of fed play |
| Young protection | No damage from adults for the first 5 minutes |
| Species at launch | 5 to 8 |

## Map and interface

- Big open land with one towering landmark, rivers and hiding cover sized for hatchlings.
- Show hunger, thirst, health and growth only.
- Let calls be heard at long range with a direction marker.

## Money

Games of this type mostly sell species, skins and patterns, faster growth, more currency, extra slots and, in pet versions, bigger bags. `references/games.md` lists real prices. Sold species should play differently rather than win every fight, and anything random needs shown odds (`roblox-paid-random-items`).

## Common mistakes

- Adults that hunt hatchlings at spawn.
- A model that slides and snaps when turning.
- Huge bodies catching on every tree.
- Hours of growth lost to one bug.

## Test before launch

- Grow inside a tight cave. Do you get stuck?
- Send bites on food across the map.
- Fill a server with elders and watch frame rate on a phone.
- Rejoin and check the saved stage.

## Related skills

`roblox-creature-design`, `roblox-procedural-animation`, `roblox-characters`, `roblox-terrain`, `roblox-collision-groups`, `roblox-pets`

## Official docs

- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
- [Model](https://create.roblox.com/docs/reference/engine/classes/Model)
- [Collision filtering](https://create.roblox.com/docs/workspace/collisions)
