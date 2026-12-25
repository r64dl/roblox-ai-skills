---
name: roblox-teamwork-obby
description: Build a co-op or two player obby with pressure plate gates, partner pairing, shared checkpoints, tethers, roles and a plan for leavers. Use for duo obbies, carry puzzles or team escapes.
license: MIT
metadata:
  category: games-obby
---

# Teamwork obbies

Each player holds something the other needs. A good level makes partners talk: stand there, wait, now jump. A bad one leaves one person standing on a button, bored, while the other plays.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Level patterns, matching and tethers are in `references/design.md`.

## Core loop

1. Find a partner: a friend, a pad that pairs two, or solo with a helper.
2. Read the obstacle together.
3. Split jobs: one holds, one crosses, then swap.
4. Both arrive and both get the checkpoint.
5. Celebrate, and start a room with a new idea.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Buttons and gates | Solving together | Clear links from plate to door |
| Tethered climb | Shared falls | Stable rope physics |
| Carry and be carried | Trust | Control for the carried player |
| Asymmetric roles | Feeling needed | Equal fun on both sides |
| Team chase escape | Panic together | Fair chaser |

## Build order

1. One gate and one checkpoint with two players.
2. Pairing and leaver handling.
3. Five rooms, each with one idea.
4. Pings and emotes for players without chat or a shared language.
5. A solo path or helper.
6. More rooms, then three or four player sets.

## The key system

Pairs are made on pads. A gate opens only while enough different living players stand on its plates, and a checkpoint counts only when both partners are there.

```luau
-- ServerScriptService/Coop.server.luau
local Players = game:GetService("Players")

-- workspace.Gates: models with a "Door" part and a folder "Plates"
-- workspace.TeamPoints: parts named "1", "2", ... and workspace.PairPads: small parts
local gates = workspace:WaitForChild("Gates")
local points = workspace:WaitForChild("TeamPoints")
local pads = workspace:WaitForChild("PairPads")

local partner: { [Player]: Player } = {}

local function playersOn(part: BasePart): { Player }
	local found: { Player } = {}
	local seen: { [Player]: boolean } = {}
	local size = part.Size + Vector3.new(0, 6, 0)
	for _, hit in workspace:GetPartBoundsInBox(part.CFrame, size) do
		local model = hit:FindFirstAncestorOfClass("Model")
		local player = model and Players:GetPlayerFromCharacter(model)
		local humanoid = model and model:FindFirstChildOfClass("Humanoid")
		if player and humanoid and humanoid.Health > 0 and not seen[player] then
			seen[player] = true
			table.insert(found, player)
		end
	end
	return found
end

local function unpair(player: Player)
	local other = partner[player]
	partner[player] = nil
	player:SetAttribute("PartnerId", nil)
	if other then
		partner[other] = nil
		other:SetAttribute("PartnerId", nil)
	end
end

local function updatePads()
	for _, pad in pads:GetChildren() do
		if not pad:IsA("BasePart") then
			continue
		end
		local free: { Player } = {}
		for _, player in playersOn(pad) do
			if not partner[player] then
				table.insert(free, player)
			end
		end
		local a, b = free[1], free[2]
		if a and b then
			partner[a], partner[b] = b, a
			a:SetAttribute("PartnerId", b.UserId)
			b:SetAttribute("PartnerId", a.UserId)
		end
	end
end

local function updateGate(gate: Instance)
	local door = gate:FindFirstChild("Door")
	local plates = gate:FindFirstChild("Plates")
	if not door or not door:IsA("BasePart") or not plates then
		return
	end
	local pressed = 0
	local used: { [Player]: boolean } = {}
	local total = 0
	for _, plate in plates:GetChildren() do
		if plate:IsA("BasePart") then
			total += 1
			for _, player in playersOn(plate) do
				if not used[player] then
					used[player] = true
					pressed += 1
					break
				end
			end
		end
	end
	local needed = math.min(total, math.max(1, #Players:GetPlayers()))
	local now = os.clock()
	if total > 0 and pressed >= needed then
		gate:SetAttribute("OpenUntil", now + 4)
	end
	local open = now < (tonumber(gate:GetAttribute("OpenUntil")) or 0)
	door.CanCollide = not open
	door.Transparency = if open then 0.8 else 0
end

local function updatePoints()
	for _, point in points:GetChildren() do
		local number = tonumber(point.Name)
		if not number or not point:IsA("BasePart") then
			continue
		end
		local here: { [Player]: boolean } = {}
		local list = playersOn(point)
		for _, player in list do
			here[player] = true
		end
		for _, player in list do
			local other: Player? = partner[player]
			local reached = tonumber(player:GetAttribute("TeamStage")) or 0
			if number == reached + 1 and (other == nil and #Players:GetPlayers() == 1 or other and here[other]) then
				player:SetAttribute("TeamStage", number)
			end
		end
	end
end

Players.PlayerRemoving:Connect(unpair)

while true do
	task.wait(0.15)
	updatePads()
	for _, gate in gates:GetChildren() do
		updateGate(gate)
	end
	updatePoints()
end
```

The short open time after a plate is released forgives delay. A partner whose saved stage is behind advances one step at a time, so decide whether leaders may walk back to help. Your respawn script reads `TeamStage`. As written, someone without a partner advances only when alone in the server, so add the helper from `references/design.md` or a partner queue for busy servers.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Partners | 2 |
| Door stays open after release | 3 to 5 s |
| Room length | 1 to 3 minutes |
| Role swap | At least every other room |
| Checkpoint | Every room |
| Server size | 12 to 20 |

## Map and interface

- Color the plate and its door alike, and draw a line between them.
- Keep partners in each other's view.
- Show partner direction, name and a ping button.
- Offer Find Partner and Leave Partner buttons.

## Money

Passes seen here are coils, extra jumps, infinite revives, tether or vehicle skins and trails. Keep gear from skipping the cooperation, or one player leaves the other behind. Private servers for friends are a popular free offer in this type; check the current private server options.

## Common mistakes

- No answer when the partner leaves.
- One role that only waits.
- Puzzles that need voice.
- Rope physics that throws players for no visible reason.
- A griefer closing doors on strangers.

## Test before launch

- One player, two players and a full server.
- Partner leaves mid-gate and mid-jump.
- Both die on a plate.
- 250 ms delay on one side only.

## Related skills

`roblox-obby`, `roblox-teleport-matchmaking`, `roblox-physics-constraints`, `roblox-social-features`, `roblox-network-ownership`, `roblox-player-data`

## Official docs

- [Mechanical constraints](https://create.roblox.com/docs/physics/mechanical-constraints)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Collisions](https://create.roblox.com/docs/workspace/collisions)
