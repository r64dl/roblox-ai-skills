---
name: roblox-exploration-expedition
description: Build expedition and exploration games with stamina, warmth, supplies, camps as checkpoints, weather, landmarks and team rescue. Use for mountain climbing, polar treks, caving, hiking and backpacking games.
license: MIT
metadata:
  category: games-puzzle-story
---

# Exploration and expeditions

The goal is far away and visible. Getting there means reading the land, managing a little bit of supply and choosing when to push on. The memory players keep is the view from a place that was hard to reach.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Route design, weather, supplies and controls are in `references/design.md`.

## Core loop

1. Prepare at base camp with limited pack space.
2. Set out toward a landmark.
3. Choose a route: short and risky, or long and safe.
4. Manage stamina and warmth.
5. Reach a camp, rest and save.
6. Arrive, take in the view, earn gear and pick a farther goal.

A leg between camps should take 4 to 10 minutes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Summit climb | Overcoming height | Climbing feel and camps |
| Long trek | Friends and atmosphere | Scenery and small events |
| Survival expedition | Planning supplies | Fair meters and clear warnings |
| Cave or dive | Unknown space | Light, sound, navigation |
| Relaxed backpacking | Camping and wandering | Activities worth stopping for |

A relaxed game should barely punish. Decide this before adding meters.

## Build order

1. A short hill in gray parts with one camp. Is walking it pleasant?
2. A landmark visible from the start.
3. Stamina, warmth and camps on the server.
4. Two routes with different costs.
5. Weather, a rescue verb and gear.
6. A second region (`roblox-terrain`, `roblox-streaming`).

## The key system

The server drains warmth by altitude zone and weather, refills it at campfires, and records the highest camp reached. Put parts in a `Camps` folder named `1`, `2`, `3` and cold areas in `ColdZones` with a `Drain` attribute in warmth per second.

```luau
-- ServerScriptService/Expedition.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type State = { warmth: number, camp: number, down: boolean }

local MAX, REST_RATE, CAMP_REACH, RESCUE_REACH, TICK = 100, 12, 14, 8, 0.5

local camps = workspace:WaitForChild("Camps")
local coldZones = workspace:WaitForChild("ColdZones")
local remote = Instance.new("RemoteEvent")
remote.Name = "Expedition"
remote.Parent = ReplicatedStorage
local states: { [Player]: State } = {}

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function drainAt(position: Vector3): number
	local worst = 0
	for _, zone in coldZones:GetChildren() do
		if zone:IsA("BasePart") then
			local offset = zone.CFrame:PointToObjectSpace(position)
			local half = zone.Size / 2
			if math.abs(offset.X) <= half.X and math.abs(offset.Y) <= half.Y and math.abs(offset.Z) <= half.Z then
				worst = math.max(worst, tonumber(zone:GetAttribute("Drain")) or 0)
			end
		end
	end
	return worst
end

local function campNear(position: Vector3): number?
	for _, camp in camps:GetChildren() do
		if camp:IsA("BasePart") and (camp.Position - position).Magnitude <= CAMP_REACH then
			return tonumber(camp.Name)
		end
	end
	return nil
end

local function returnToCamp(player: Player, state: State)
	local mark = camps:FindFirstChild(tostring(state.camp))
	local character = player.Character
	local root = rootOf(player)
	if mark and mark:IsA("BasePart") and character and root then
		root.Anchored = false
		character:PivotTo(mark.CFrame + Vector3.new(0, 4, 0))
		state.warmth, state.down = MAX, false
	end
end

local function step(player: Player, state: State)
	local root = rootOf(player)
	if not root or state.down then
		return
	end
	local camp = campNear(root.Position)
	if camp then
		if camp == state.camp + 1 then
			state.camp = camp
			player:SetAttribute("Camp", camp)
		end
		state.warmth = math.min(MAX, state.warmth + REST_RATE * TICK)
	else
		local coat = math.clamp(tonumber(player:GetAttribute("Coat")) or 0, 0, 0.6)
		local storm = if workspace:GetAttribute("Storm") == true then 2 else 1
		state.warmth = math.max(0, state.warmth - drainAt(root.Position) * storm * (1 - coat) * TICK)
	end
	if state.warmth <= 0 then
		state.down = true
		root.Anchored = true -- waits here for a friend or a return to camp
	end
	remote:FireClient(player, "Warmth", state.warmth, state.down, state.camp)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, target: unknown)
	local state = states[player]
	if not state then
		return
	end
	if action == "GiveUp" and state.down then
		returnToCamp(player, state)
	elseif action == "Rescue" and typeof(target) == "Instance" and target:IsA("Player") and target ~= player then
		local friend = states[target]
		local mine, theirs = rootOf(player), rootOf(target)
		if friend and friend.down and not state.down and state.warmth > 30 and mine and theirs then
			if (mine.Position - theirs.Position).Magnitude <= RESCUE_REACH then
				state.warmth -= 20
				friend.warmth, friend.down = 30, false
				theirs.Anchored = false
			end
		end
	end
end)

local function join(player: Player)
	local camp = tonumber(player:GetAttribute("Camp")) or 1 -- load this from the profile first
	states[player] = { warmth = MAX, camp = camp, down = false }
	player.CharacterAdded:Connect(function()
		local state = states[player]
		if state then
			state.warmth, state.down = MAX, false
			task.defer(returnToCamp, player, state)
		end
	end)
end

Players.PlayerAdded:Connect(join)
for _, player in Players:GetPlayers() do
	task.spawn(join, player)
end
Players.PlayerRemoving:Connect(function(player)
	states[player] = nil
end)

task.spawn(function()
	while true do
		task.wait(TICK)
		for player, state in states do
			step(player, state)
		end
	end
end)
```

Camps count only in order, so a launch or teleport past one does not save it. Sharing warmth costs the rescuer something, which makes the rescue a choice.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Cold drain | 0.5 to 2 per second, so a full bar lasts 1 to 3 min |
| Rest at camp | Full in under 10 s |
| First camp | 3 minutes from the start |
| Camps on the first mountain | 4 to 6 |
| Warning | At 30 percent, with sound and frost |
| Coat upgrades | Up to 60 percent less drain |

## Map and interface

- Put the goal on the skyline and keep it in view often.
- Mark routes with cairns, flags or paint, not floating arrows.
- Show warmth, stamina if used, and camp number. Fade them when full.
- Give each leg a different look and sound.

## Money

Passes seen on these games are bigger packs, extra stamina, lights, goggles, supply bottles, flags and backpack colors. `references/games.md` lists real prices. Looks and comfort are safe. Do not make cold so harsh that a paid coat is the way up.

## Common mistakes

- Long empty walking with nothing to notice.
- A fall that erases 30 minutes.
- Meters that drain while nothing else happens.
- Invisible walls on slopes that look climbable.
- Teammates who can only watch someone down.

## Test before launch

- Fall off everywhere, especially near camps.
- Leave while down and rejoin.
- Climb the full route with no upgrades, on a phone.
- Try to fire rescue from far away.

## Related skills

`roblox-terrain`, `roblox-streaming`, `roblox-weather-daynight`, `roblox-movement-abilities`, `roblox-player-data`, `roblox-inventory`, `roblox-road-trip`

## Official docs

- [Environmental terrain](https://create.roblox.com/docs/parts/terrain)
- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
