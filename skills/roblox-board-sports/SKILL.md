---
name: roblox-board-sports
description: Build a skateboarding, snowboarding, skiing, surfing or skating game with air tricks, spins, grabs, grinds, clean landings, lines and combos. Use for skate parks, ski resorts, wave riding or downhill runs.
license: MIT
metadata:
  category: games-sports
---

# Skate, snow and surf

Board sports are about flow. The player keeps speed, reads the ground ahead and adds style where they can. A good session feels like one long sentence.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Terrain, grinds, waves and controls are in `references/design.md`.

## Core loop

1. Drop in and pick up speed.
2. Choose a line through ramps, rails or the wave.
3. Trick in the air, then line the board up to land.
4. Chain into the next feature.
5. Bank the combo, finish the run, buy style, try a new spot.

A downhill run should last 45 to 120 seconds, with a fast way back to the top.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Skate park | Trick chains and clips | Board control, grinds |
| Big mountain | Freedom and views | Speed feel, terrain |
| Jump contest | One big moment | Air control, distance readout |
| Surf | Riding a moving wall | Wave shape and camera |
| Obby on wheels | Racing through stages | Forgiving physics, checkpoints |

## Build order

1. Movement on flat ground and one quarter pipe that feels good with no tricks.
2. Jump, spin, grab and a landing check.
3. Combo and style score.
4. Rails or a second terrain feature.
5. A park or mountain with three lines of rising difficulty.
6. Boards, outfits, challenges, records (`roblox-player-data`).

## The key system

The rider's client moves the character. The server watches airtime, adds up the rotation it sees and checks the landing angle against the direction of travel. Tricks are only paid when the board lands pointing the right way.

```luau
-- ServerScriptService/Tricks.server.luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Air = { time: number, yaw: number, lastYaw: number, grabs: { [string]: boolean } }
type State = { air: Air?, combo: number, chain: number, grounded: number }

local GRABS: { [string]: number } = { Tail = 80, Nose = 80, Method = 120 }

local remote = Instance.new("RemoteEvent")
remote.Name = "Trick"
remote.Parent = ReplicatedStorage
local states: { [Player]: State } = {}

local function yawOf(cf: CFrame): number
	return math.atan2(-cf.LookVector.X, -cf.LookVector.Z)
end

local function turn(from: number, to: number): number
	return (to - from + math.pi) % (2 * math.pi) - math.pi
end

local function onGround(character: Model, root: BasePart): boolean
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { character }
	return workspace:Raycast(root.Position, Vector3.new(0, -4.5, 0), params) ~= nil
end

local function land(player: Player, state: State, air: Air, root: BasePart)
	local travel = root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)
	local facing = root.CFrame.LookVector * Vector3.new(1, 0, 1)
	if air.time < 0.35 then
		return
	end
	if travel.Magnitude > 8 and facing.Magnitude > 0.1 then
		local straight = math.abs(facing.Unit:Dot(travel.Unit))
		if straight < 0.8 or root.CFrame.UpVector.Y < 0.6 then
			state.combo, state.chain = 0, 0
			remote:FireClient(player, "Bail")
			return
		end
	end
	local points = 30 * air.time
	points += 100 * math.floor(math.abs(air.yaw) / math.pi + 0.3)
	for name in air.grabs do
		points += GRABS[name] or 0
	end
	state.chain = math.min(state.chain + 1, 8)
	state.combo += points
	state.grounded = 0
	remote:FireClient(player, "Combo", math.floor(state.combo), state.chain)
end

local function step(player: Player, dt: number)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not character or not root or not root:IsA("BasePart") or player:GetAttribute("Riding") ~= true then
		states[player] = nil
		return
	end
	local state: State = states[player] or { air = nil, combo = 0, chain = 0, grounded = 0 }
	states[player] = state
	local yaw = yawOf(root.CFrame)
	if not onGround(character, root) then
		local air: Air = state.air or { time = 0, yaw = 0, lastYaw = yaw, grabs = {} }
		air.time += dt
		air.yaw += turn(air.lastYaw, yaw)
		air.lastYaw = yaw
		state.air = air
		return
	end
	local air = state.air
	if air then
		state.air = nil
		land(player, state, air, root)
	end
	state.grounded += dt
	if state.grounded > 2 and state.combo > 0 then
		local earned = math.floor(state.combo * state.chain)
		player:SetAttribute("Style", (tonumber(player:GetAttribute("Style")) or 0) + earned)
		remote:FireClient(player, "Banked", earned)
		state.combo, state.chain = 0, 0
	end
end

remote.OnServerEvent:Connect(function(player: Player, name: unknown)
	local state = states[player]
	if state and state.air and typeof(name) == "string" and GRABS[name] and state.air.time > 0.15 then
		state.air.grabs[name] = true -- each grab counts once per jump
	end
end)

RunService.Heartbeat:Connect(function(dt)
	for _, player in Players:GetPlayers() do
		step(player, math.min(dt, 0.1))
	end
end)

Players.PlayerRemoving:Connect(function(player)
	states[player] = nil
end)
```

Set the `Riding` attribute from the server when a board is equipped. The server sees a replicated copy of the character, so very fast spins can be under counted. Keep spin speeds moderate and test with delay. Cap style income, since movement is client driven.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Landing tolerance | About 35 degrees either way, forward or backward |
| Spin rate | One full turn in 0.8 s |
| Jump from flat | 0.5 s of air |
| Combo bank | After 2 s on the ground |
| Bail recovery | Under 1.5 s |
| First park | 3 lines: easy, medium, showy |

## Map and interface

- Give every ramp a clear landing and a visible next feature.
- Use color bands and edges so depth reads on snow and water.
- Trick name appears by the rider, combo number above it, nothing else.
- Put a lift, teleport or respawn at every run's end.

## Money

Games here mostly sell extra boards and gear, skip or double jump items, double coins, founder and early area passes, outfits and outfit slots. `references/games.md` lists real prices. In stage races, keep jump boosts off records. Draw your own boards and clothing graphics, and use no real brands or real skaters without permission (see [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)).

## Common mistakes

- Losing speed on every bump.
- Landing rules so strict that spinning is never worth it.
- A character that looks glued on, with no lean or crouch.
- A huge mountain with nothing on it.
- Camera that swings wildly during spins.

## Test before launch

- Spin without moving, hop repeatedly on flat ground, spam grabs.
- Reset, equip and unequip in mid air.
- Ride every line backward.
- Play on a phone for ten minutes.
- Check if a new player can land a half turn within five tries.

## Related skills

`roblox-movement-abilities`, `roblox-animation`, `roblox-camera`, `roblox-terrain`, `roblox-leaderboards`, `roblox-obby`

## Official docs

- [Physics](https://create.roblox.com/docs/physics)
- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Mobile input](https://create.roblox.com/docs/input/mobile)
