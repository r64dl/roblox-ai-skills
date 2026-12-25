---
name: roblox-pirate-seas
description: Build a pirate or sea adventure game with crewed ships, cannons, hull damage and flooding, repairs, islands, treasure and boss encounters. Use for ship battles, island-hopping adventure fighting and crew voyages.
license: MIT
metadata:
  category: games-action
---

# Pirate and sea adventure

The sea sits between everything. It is the travel, the danger and the reason a crew exists. An island matters because of the voyage to it, and a ship matters because it can sink.

`references/games.md` lists real games with links, prices and thumbnail notes. `references/design.md` covers sailing, islands, progression, treasure, crews and controls.

Make your own crews, powers and islands. Games here often borrow from a famous pirate anime. Read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Core loop

1. Gather a crew or set out alone.
2. Choose a goal from a map or rumor.
3. Sail, watching for other ships and weather.
4. Fight on water or on land.
5. Haul treasure back to port.
6. Upgrade the ship, gear and skills, and sail farther.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Ship battles | Crew roles under fire | Cannons and damage |
| Island adventure | Levels, bosses, powers | Combat and island variety |
| Treasure voyage | Risk on the way home | Events and storage |
| Build and sail | Making the ship | Physics that survive contact |
| Sinking simulator | Watching it go down | Flooding and passengers |

## Build order

1. One ship that steers well with a crew standing on it. This is the hardest part, so do it first.
2. A cannon and hull holes.
3. Flooding, repair and sinking.
4. A second ship and two islands.
5. Treasure that must be carried home (`roblox-player-data`).
6. Skills, bosses and more islands.

## The key system

A ship is shared state. Holes let in water, crew plug holes and bail, and enough water sinks it. The server computes cannon hits from the cannon's own position and a launch arc.

```luau
-- ServerScriptService/ShipBattle.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local CollectionService = game:GetService("CollectionService")

type Ship = { water: number, holes: { [Attachment]: boolean }, sunk: boolean }

local MUZZLE_SPEED, RELOAD, USE_RANGE, LEAK, MAX_HOLES = 160, 4, 10, 2.5, 8
local GRAVITY = Vector3.new(0, -workspace.Gravity, 0)

local remote = Instance.new("RemoteEvent")
remote.Name = "Ship"
remote.Parent = ReplicatedStorage

local ships: { [Model]: Ship } = {}
local readyAt: { [BasePart]: number } = {}

local function near(player: Player, position: Vector3): boolean
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return root ~= nil and root:IsA("BasePart") and (root.Position - position).Magnitude <= USE_RANGE
end

local function stateOf(model: Model): Ship
	local ship = ships[model]
	if not ship then
		ship = { water = 0, holes = {}, sunk = false }
		ships[model] = ship
	end
	return ship
end

local function puncture(model: Model, position: Vector3)
	local ship = stateOf(model)
	local count = 0
	for _ in ship.holes do
		count += 1
	end
	if ship.sunk or count >= MAX_HOLES then
		return
	end
	local hole = Instance.new("Attachment")
	hole.Name = "Hole"
	local hull = model.PrimaryPart
	if hull then
		hole.Parent = hull
		hole.WorldPosition = position
		ship.holes[hole] = true
	end
end

local function fire(cannon: BasePart, own: Instance)
	local position = cannon.Position
	local velocity = cannon.CFrame.LookVector * MUZZLE_SPEED
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { own }
	remote:FireAllClients("Ball", position, velocity)
	for _ = 1, 60 do
		local step = task.wait(0.05)
		local nextPosition = position + velocity * step + GRAVITY * (0.5 * step * step)
		local result = workspace:Raycast(position, nextPosition - position, params)
		if result then
			local model = result.Instance:FindFirstAncestorOfClass("Model")
			if model and CollectionService:HasTag(model, "Ship") then
				puncture(model, result.Position)
			end
			return
		end
		velocity += GRAVITY * step
		position = nextPosition
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	if typeof(value) ~= "Instance" then
		return
	end
	if action == "Fire" and value:IsA("BasePart") and CollectionService:HasTag(value, "Cannon") then
		local own = value:FindFirstAncestorOfClass("Model")
		if not own or not near(player, value.Position) or os.clock() < (readyAt[value] or 0) then
			return
		end
		readyAt[value] = os.clock() + RELOAD
		fire(value, own)
	elseif action == "Repair" and value:IsA("Attachment") then
		for _, ship in ships do
			if ship.holes[value] and near(player, value.WorldPosition) then
				ship.holes[value] = nil
				value:Destroy()
				return
			end
		end
	end
end)

task.spawn(function()
	while true do
		local step = task.wait(0.5)
		for model, ship in ships do
			if not model.Parent then
				ships[model] = nil
				continue
			end
			local leaking = 0
			for _ in ship.holes do
				leaking += 1
			end
			ship.water = math.clamp(ship.water + (leaking * LEAK - 1) * step, 0, 100)
			model:SetAttribute("Water", math.floor(ship.water))
			if ship.water >= 100 and not ship.sunk then
				ship.sunk = true
				remote:FireAllClients("Sunk", model)
			end
		end
	end
end)

Players.PlayerRemoving:Connect(function()
	for cannon in readyAt do
		if not cannon.Parent then
			readyAt[cannon] = nil
		end
	end
end)
```

Tag ship models `Ship`, give each a `PrimaryPart`, and tag cannon parts `Cannon` facing outward. Give repairs a two second hold with a `ProximityPrompt`, and check the holder on the server. Sinking and respawning the ship belong in your voyage script.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Ship speed | 25 to 40 studs per second |
| Cannon reload | 4 s |
| Leak per hole | 2.5 water per second |
| Holes to worry | 3 |
| Trip between early islands | 45 to 90 s |
| Crew | 1 to 5 |

## Map and interface

- Each island needs a silhouette seen from the sea.
- Put something between islands: wrecks, floating crates, a storm.
- Show water level, holes and compass. Hide the rest at the helm.
- A safe harbor where no one can be attacked.

## Money

Games checked here sell extra or faster boats, a finder for rare items, doubled drops, mastery or money, private servers, storage and morphs. Selling strong powers or the best weapon shapes fights, so weigh that carefully. Free players must be able to sail everywhere.

## Common mistakes

- A ship that throws its crew off.
- Long empty voyages.
- Strong players sinking beginners at the dock.
- Cannonballs as unanchored parts owned by clients.
- Losing all progress when a ship sinks.

## Test before launch

- Fire from far away and faster than the reload.
- Stand, jump and fight on a turning ship with delay.
- Leave as captain mid voyage.
- Sink with treasure aboard.

## Related skills

`roblox-vehicles`, `roblox-projectiles`, `roblox-physics-constraints`, `roblox-network-ownership`, `roblox-streaming`, `roblox-terrain`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
