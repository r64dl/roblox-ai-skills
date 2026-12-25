---
name: roblox-hunting
description: Build a hunting game with animals that see, hear and smell, tracks and blood trails, fair shot placement, trophies and gear. Use for deer or hog hunting, falconry, dinosaur tracking or open-world wildlife games.
license: MIT
metadata:
  category: games-shooter
---

# Hunting

A hunting game is mostly quiet. The thrill comes from reading signs, getting close without being noticed and making one good shot. If animals are targets that stand still, it is only a shooting range with trees.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Species data, tracking and content are in `references/design.md`.

## Core loop

1. Pick gear and a place to start, with a map that hints where animals feed.
2. Find a sign: a print, a call, a bent patch of grass.
3. Follow it while managing wind and noise.
4. Spot the animal, judge it, choose the angle.
5. Shoot. A clean shot ends it, a poor one starts a trail.
6. Collect, score the trophy, sell or display it, and upgrade.

Aim for one meaningful sighting every three to five minutes for a new player.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Realistic stalking | Patience paying off | Animal senses, sound |
| Ranch pest control | Clear job, groups of animals | Group behavior, contracts |
| Trophy and lodge | Showing off rare finds | Variants, display space |
| Dangerous game | Being hunted back | Warnings, fair attacks |
| Companion hunting | A dog or falcon that helps | Companion commands |

## Build order

1. One forest patch, one animal that wanders and flees. Is sneaking up fun without a gun?
2. Wind, noise and crouching, with a small indicator for each.
3. The shot, hit zones and the trail when it is not clean.
4. Trophy score, selling and saved money (`roblox-player-data`).
5. A second species that behaves differently, then a second area.
6. Time of day and weather that move the animals (`roblox-weather-daynight`).

## The key system

Each animal builds up alarm from what it can sense. The server owns the animals, so a cheater cannot freeze or teleport them. Put animal models in a folder, each with a PrimaryPart and a Humanoid.

```luau
-- ServerScriptService/AnimalSenses.server.luau
local Players = game:GetService("Players")

type Animal = { model: Model, root: BasePart, humanoid: Humanoid, alarm: number, home: Vector3 }

local SIGHT, HEARING, SMELL = 120, 90, 180
local WIND = Vector3.new(1, 0, 0) -- direction the air is moving
local animals: { Animal } = {}
local rng = Random.new()

for _, model in workspace:WaitForChild("Animals"):GetChildren() do
	if model:IsA("Model") and model.PrimaryPart then
		local humanoid = model:FindFirstChildOfClass("Humanoid")
		if humanoid then
			model.PrimaryPart:SetNetworkOwner(nil)
			table.insert(animals, {
				model = model,
				root = model.PrimaryPart,
				humanoid = humanoid,
				alarm = 0,
				home = model.PrimaryPart.Position,
			})
		end
	end
end

local function canSee(animal: Animal, character: Model, target: BasePart): boolean
	local offset = target.Position - animal.root.Position
	if offset.Magnitude > SIGHT or animal.root.CFrame.LookVector:Dot(offset.Unit) < 0.2 then
		return false
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { animal.model, character }
	return workspace:Raycast(animal.root.Position, offset, params) == nil
end

local function sense(animal: Animal, character: Model, root: BasePart, humanoid: Humanoid): number
	local offset = root.Position - animal.root.Position
	local distance = offset.Magnitude
	local gain = 0
	local crouched = humanoid.WalkSpeed <= 8 -- your crouch sets this on the server
	if canSee(animal, character, root) then
		gain += (1 - distance / SIGHT) * (if crouched then 12 else 40)
	end
	local speed = (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude
	local noise = HEARING * math.clamp(speed / 16, 0, 1)
	if distance < noise then
		gain += (1 - distance / noise) * 30
	end
	-- scent travels with the wind, from the hunter toward the animal
	if distance < SMELL and distance > 1 and WIND:Dot(-offset.Unit) > 0.7 then
		gain += (1 - distance / SMELL) * 25
	end
	return gain
end

local function step(animal: Animal, dt: number)
	local gain = 0
	local threat: Vector3? = nil
	for _, player in Players:GetPlayers() do
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if character and root and root:IsA("BasePart") and humanoid and humanoid.Health > 0 then
			local felt = sense(animal, character, root, humanoid)
			if felt > gain then
				gain, threat = felt, root.Position
			end
		end
	end
	local change = if gain > 0 then gain else -8
	animal.alarm = math.clamp(animal.alarm + change * dt, 0, 100)
	animal.model:SetAttribute("Alarm", math.floor(animal.alarm))

	if animal.alarm >= 100 and threat then
		animal.humanoid.WalkSpeed = 28
		local away = (animal.root.Position - threat) * Vector3.new(1, 0, 1)
		if away.Magnitude > 0.1 then
			animal.humanoid:MoveTo(animal.root.Position + away.Unit * 60)
		end
	elseif animal.alarm >= 40 then
		animal.humanoid:MoveTo(animal.root.Position) -- freeze, head up
	elseif rng:NextNumber() < dt / 6 then
		animal.humanoid.WalkSpeed = 6
		local drift = Vector3.new(rng:NextNumber(-30, 30), 0, rng:NextNumber(-30, 30))
		animal.humanoid:MoveTo(animal.home + drift)
	end
end

while true do
	local dt = task.wait(0.25)
	for index = #animals, 1, -1 do
		local animal = animals[index]
		if animal.model.Parent == nil or animal.humanoid.Health <= 0 then
			table.remove(animals, index)
		else
			step(animal, dt)
		end
	end
end
```

The freeze at 40 is what makes the game. It warns the player, who must now wait. For shots, check fire rate, ammo and a server raycast as in `roblox-guns-hitscan`.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Deer walk, flee | 6 and 28 studs/s |
| Alarm to freeze, to flee | 40 and 100 |
| Calm down | 8 per second, about 12 s from the top |
| Clean shot zone | Heart and lungs, about a fifth of the body |
| Wounded trail | 60 to 250 studs, marks every 6 studs |
| First new rifle | After 3 or 4 animals |
| Rare color variant | 1 in 200 spawns |

## Map and interface

- Build places with reasons: water at dusk, fields at dawn, thick cover for bedding.
- Give landmarks and ridges, so players can plan an approach and find their way back.
- Show wind direction, your noise and a subtle alarm cue. Keep names off distant animals.
- Sound carries the game. Calls, footsteps on different ground and wind need care (`roblox-audio`).

## Money

Hunting games sell scopes, extra ammo capacity, vehicles such as a permanent ATV, dog upgrades, hunting blinds or towers, cosmetic camo and private hunts. See `references/games.md`. Convenience sells well here. Avoid selling instant animal locations, which removes the hunt.

## Common mistakes

- A huge empty map. Start small and dense.
- Animals that vanish from 300 studs with no readable reason.
- Spawning a deer in view of a player.
- One best spot where players farm from a tower all day.
- Gore. A quick ragdoll or a tag is enough for a young audience.

## Test before launch

- Approach from upwind and downwind. The difference must be obvious.
- Two players shoot the same animal. Only one reward rule applies, and it is written down.
- Fire across the map and faster than the rifle allows. The server refuses.
- Leave while carrying a trophy.

## Related skills

`roblox-guns-hitscan`, `roblox-enemy-ai`, `roblox-terrain`, `roblox-stylized-landscapes`, `roblox-audio`, `roblox-content-policy`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Terrain](https://create.roblox.com/docs/parts/terrain)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
