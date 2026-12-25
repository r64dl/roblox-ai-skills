---
name: roblox-ape-vr
description: Build arm movement games where players climb and leap by pushing with their hands, in VR and on screens. Use for ape and monkey games, VR tag, climbing horror and hand locomotion chases.
license: MIT
metadata:
  category: games-survival
---

# Hand movement and ape games

The arms are the legs. Players push off the floor, grab walls and fling themselves across gaps. The movement is the game, so it must feel good before anything else exists.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Maps, modes and controls are in `references/design.md`. Read `roblox-vr` for comfort and interface basics.

## Core loop

1. Move with your arms and get a little better each minute.
2. Join a chase, tag or scavenging round.
3. Use walls and speed to escape or catch.
4. Laugh with friends.
5. Unlock colors and hats.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Tag | Mastery and mind games | Movement, arenas |
| Monster facility | Fear while clumsy | Hiding, sound |
| Loot run | Risk for treasure | Carrying with one hand |
| Climbing | Personal progress | Grip and checkpoints |
| Hand sandbox | Toys and silliness | Grabbing, props, moderation |

Make your own animal, style and monsters. Several games in this genre copy the look and names of a well-known VR title. Do not do that.

## Build order

1. A gray room with a floor, a wall and a ledge. Move for ten minutes. Is it fun?
2. The same feel with mouse, touch and gamepad.
3. Tag between two players.
4. One arena with several routes.
5. A monster or second mode.
6. Cosmetics (`roblox-ugc-accessories`).

## The key system

Movement runs on the client that owns the character, because any delay makes people feel sick. The server still owns what matters: who is tagged, and whether movement was possible.

While a hand touches a climbable surface, the body is driven so that the hand stays where it first touched.

```luau
-- StarterPlayerScripts/HandMove.client.luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local VRService = game:GetService("VRService")

local MAX_SPEED, GRAB_RADIUS = 30, 0.7
local player = Players.LocalPlayer
local anchors: { [Enum.UserCFrame]: Vector3? } = {}

local params = OverlapParams.new()
params.FilterType = Enum.RaycastFilterType.Include
params.FilterDescendantsInstances = { workspace:WaitForChild("Climbable") }

local function handPosition(camera: Camera, hand: Enum.UserCFrame): Vector3
	local offset = VRService:GetUserCFrame(hand).Position * camera.HeadScale
	return camera.CFrame:PointToWorldSpace(offset)
end

RunService.PreSimulation:Connect(function(dt: number)
	local camera = workspace.CurrentCamera
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = humanoid and humanoid.RootPart
	if not VRService.VREnabled or not camera or not humanoid or not root or dt <= 0 then
		return
	end
	local push, grips = Vector3.zero, 0
	for _, hand in { Enum.UserCFrame.LeftHand, Enum.UserCFrame.RightHand } do
		local position = handPosition(camera, hand)
		if #workspace:GetPartBoundsInRadius(position, GRAB_RADIUS, params) == 0 then
			anchors[hand] = nil
			continue
		end
		local anchor = anchors[hand] or position
		anchors[hand] = anchor
		push += anchor - position
		grips += 1
	end
	if grips > 0 then
		local velocity = push / grips / dt
		if velocity.Magnitude > MAX_SPEED then
			velocity = velocity.Unit * MAX_SPEED
		end
		root.AssemblyLinearVelocity = velocity -- on release the momentum carries on
	end
end)
```

The server checks tags and watches speed.

```luau
-- ServerScriptService/ApeRules.server.luau
local Players = game:GetService("Players")

local TAG_REACH, SPEED_LIMIT, IMMUNITY = 7, 45, 2
local last: { [Player]: Vector3 } = {}
local safeUntil: { [Player]: number } = {}

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

task.spawn(function()
	while true do
		local dt = task.wait(0.2)
		for _, player in Players:GetPlayers() do
			local root = rootOf(player)
			if not root then
				last[player] = nil
				continue
			end
			local before = last[player]
			if before and (root.Position - before).Magnitude / dt > SPEED_LIMIT then
				player:SetAttribute("Flags", ((player:GetAttribute("Flags") :: number?) or 0) + 1)
			end
			last[player] = root.Position
			if player:GetAttribute("It") ~= true then
				continue
			end
			for _, other in Players:GetPlayers() do
				local target = rootOf(other)
				local free = other ~= player and os.clock() >= (safeUntil[other] or 0)
				if target and free and (target.Position - root.Position).Magnitude <= TAG_REACH then
					player:SetAttribute("It", false)
					other:SetAttribute("It", true)
					safeUntil[player] = os.clock() + IMMUNITY
					break
				end
			end
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	last[player], safeUntil[player] = nil, nil
end)
```

Treat flags as a hint, since knockbacks and respawns can trigger them. The first script leaves the humanoid active; tune it, or use `PlatformStand` with an `AlignOrientation`, until ground contact stops fighting your velocity. Pick the first player who is it in your round script.

## Starting numbers

These are starting points to test on a headset, not measured results.

| Thing | Start with |
| --- | --- |
| Top fling speed | 25 to 35 studs per second |
| Grab radius | 0.5 to 1 stud |
| Tag reach | 6 to 8 studs on the server |
| Immunity after tagging | 2 s |
| Round | 3 to 5 minutes |
| Players | 6 to 12 |

## Map and interface

- Mix low crawl spaces, climbing walls and long jumps.
- Mark grabbable surfaces with a consistent look.
- Put menus on a wrist or a wall panel.
- Offer a practice room next to spawn.

## Money

Passes seen in `references/games.md` include fur colors, dance and cosmetic packs, extra chance to be the monster, double coins and voting perks. Cosmetics are ideal. Never sell longer reach or faster flinging in a mixed lobby. Random skin crates follow `roblox-paid-random-items`.

## Common mistakes

- Camera motion the player did not cause.
- VR only, with screen players left unable to move.
- Sticky hands that jitter on corners.
- Open voice chat places with no reporting plan.

## Test before launch

- Ten minutes on a standalone headset without discomfort.
- The same arena on phone and keyboard.
- Two players with 150 ms delay trying to tag.
- Seated and short players can reach every route.

## Related skills

`roblox-vr`, `roblox-movement-abilities`, `roblox-anti-cheat`, `roblox-moderation-bans`, `roblox-killer-vs-survivors`, `roblox-collision-groups`

## Official docs

- [VR guidelines](https://create.roblox.com/docs/production/publishing/vr-guidelines)
- [VRService](https://create.roblox.com/docs/reference/engine/classes/VRService)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
