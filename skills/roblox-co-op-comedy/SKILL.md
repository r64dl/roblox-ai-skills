---
name: roblox-co-op-comedy
description: Build a co-op comedy game where players are chained, carry each other or share one vehicle, with safe ropes, shared checkpoints, rescue moves and solo fallback. Use for two player obbies and wobbly physics parties.
license: MIT
metadata:
  category: games-party
---

# Co-op comedy

The players are the obstacle. A tie, a shared tray or a shared steering wheel means one person's mistake becomes both people's fall, and then both laugh about it. The controls stay simple. The difficulty comes from agreeing when to jump.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Level design, more links between players and controls are in `references/design.md`.

## Core loop

1. Pair up with a friend or a stranger in the lobby.
2. See the next obstacle and agree a plan, often with a countdown.
3. Try it together.
4. Fall in a funny way, or make it.
5. Rescue your partner or restart from a nearby checkpoint.
6. Reach a flag that both must touch, then unlock a silly look.

Retrying must take under three seconds. A fail that costs ten minutes ends friendships and sessions.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Roped pair | Dangling and pulling each other up | The rope and the rescue |
| Carrier and cargo | One clumsy job, two roles | Both roles having something to do |
| Shared vehicle | Arguing over controls | Clear who controls what |
| Ragdoll party | Flopping about | Recovery speed |
| Team puzzle levels | A clever group solution | Level variety and player count scaling |

## Build order

1. Two players, a rope, one gap. Is it funny after ten tries?
2. Shared checkpoint and a fast reset button.
3. A rescue verb: pull, throw or climb back.
4. Ten obstacles, each teaching one idea.
5. Partner matching and a solo helper.
6. Cosmetics for the link, badges and more worlds (`roblox-badges`).

## The key system

The server makes the tie, owns progress and handles one partner leaving. The checkpoint saves only when both players are there, and a reset moves them together. Put numbered parts in a `Checkpoints` folder.

```luau
-- ServerScriptService/Tether.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Pair = { a: Player, b: Player, stage: number, rope: RopeConstraint?, lastReset: number }

local ROPE_LENGTH, REACH, COOLDOWN = 12, 16, 3
local checkpoints = workspace:WaitForChild("Checkpoints")
local pairOf: { [Player]: Pair } = {}

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function tie(pair: Pair)
	if pair.rope then
		pair.rope:Destroy()
		pair.rope = nil
	end
	local rootA, rootB = rootOf(pair.a), rootOf(pair.b)
	if not rootA or not rootB then
		return
	end
	local function anchor(root: BasePart): Attachment
		local found = root:FindFirstChild("TetherPoint")
		if found and found:IsA("Attachment") then
			return found
		end
		local made = Instance.new("Attachment")
		made.Name = "TetherPoint"
		made.Parent = root
		return made
	end
	local rope = Instance.new("RopeConstraint")
	rope.Attachment0 = anchor(rootA)
	rope.Attachment1 = anchor(rootB)
	rope.Length = ROPE_LENGTH
	rope.Visible = true
	rope.Parent = rootA
	pair.rope = rope
end

local function toCheckpoint(pair: Pair)
	local mark = checkpoints:FindFirstChild(tostring(pair.stage))
	if not mark or not mark:IsA("BasePart") then
		return
	end
	for offset, player in { pair.a, pair.b } do
		local character = player.Character
		local root = rootOf(player)
		if character and root then
			root.AssemblyLinearVelocity = Vector3.zero
			character:PivotTo(mark.CFrame + Vector3.new(offset * 3 - 4.5, 4, 0))
		end
	end
end

local function unpair(player: Player)
	local pair = pairOf[player]
	if not pair then
		return
	end
	if pair.rope then
		pair.rope:Destroy()
	end
	pairOf[pair.a], pairOf[pair.b] = nil, nil
	local other = if pair.a == player then pair.b else pair.a
	other:SetAttribute("Partner", nil)
end

local function makePair(a: Player, b: Player)
	if a == b or pairOf[a] or pairOf[b] then
		return
	end
	local stage = math.min(tonumber(a:GetAttribute("Stage")) or 1, tonumber(b:GetAttribute("Stage")) or 1)
	local pair: Pair = { a = a, b = b, stage = stage, rope = nil, lastReset = 0 }
	pairOf[a], pairOf[b] = pair, pair
	a:SetAttribute("Partner", b.UserId)
	b:SetAttribute("Partner", a.UserId)
	toCheckpoint(pair)
	tie(pair)
end

local reset = Instance.new("RemoteEvent")
reset.Name = "TetherReset"
reset.Parent = ReplicatedStorage
reset.OnServerEvent:Connect(function(player: Player)
	local pair = pairOf[player]
	if pair and os.clock() - pair.lastReset >= COOLDOWN then
		pair.lastReset = os.clock()
		toCheckpoint(pair)
	end
end)

task.spawn(function()
	while true do
		task.wait(0.25)
		for player, pair in pairOf do
			if player ~= pair.a then
				continue
			end
			local rope = pair.rope
			local far = rope and rope.Attachment1
			if not rope or not rope.Parent or not far or not far:IsDescendantOf(workspace) then
				tie(pair) -- someone respawned
				toCheckpoint(pair)
			end
			local mark = checkpoints:FindFirstChild(tostring(pair.stage + 1))
			local rootA, rootB = rootOf(pair.a), rootOf(pair.b)
			if mark and mark:IsA("BasePart") and rootA and rootB then
				if (rootA.Position - mark.Position).Magnitude < REACH and (rootB.Position - mark.Position).Magnitude < REACH then
					pair.stage += 1
					pair.a:SetAttribute("Stage", pair.stage)
					pair.b:SetAttribute("Stage", pair.stage)
				end
			end
		end
	end
end)

Players.PlayerRemoving:Connect(unpair)

local invite = Instance.new("BindableEvent")
invite.Name = "MakePair" -- fire after both players accept in your lobby
invite.Parent = script
invite.Event:Connect(makePair)
```

Each client owns its own character's physics, so each feels the rope from its side and lag makes it springy. Test with real distance between players before tuning length. Space checkpoints so that they cannot be skipped by being flung.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Rope length | 10 to 16 studs |
| Gap in the first stage | Half a normal jump's reach |
| Time between checkpoints | 30 to 90 s of clean play |
| Reset cooldown | 3 s |
| First fall that needs rescue | Within the first two minutes, over something soft |

## Map and interface

- Make paths wide enough for two side by side at the start.
- Color each partner and mark an off-screen partner with an arrow.
- Show stage, reset, a ping marker and a three count button. Little else.
- Put scenery far below so a fall looks big but restarts fast.

## Money

Passes seen on these games are rope or chain skins, revives, coins multipliers, checkpoint flags, gravity or speed items and troll gear. `references/games.md` lists real prices. Skins for the tie are ideal because both players see them. A skip or revive affects the partner too, so ask both before using it. Keep sabotage items out of normal play, or let players turn them off.

## Common mistakes

- No answer when one partner leaves. Offer a new partner or a bot, and keep the stage.
- One role that only waits.
- Long falls to the very start with no checkpoint choice.
- Ragdoll states that last so long that nobody can act.
- A rope that can be used to drag an unwilling stranger. Require both to accept, and let either untie.

## Test before launch

- One player resets, dies and leaves mid jump.
- Two players with high delay try the hardest gap.
- A third player tries to push the pair.
- Finish the first stages with no voice or text chat, using only markers.

## Related skills

`roblox-obby`, `roblox-physics-constraints`, `roblox-ragdoll`, `roblox-network-ownership`, `roblox-player-data`, `roblox-anti-cheat`, `roblox-teamwork-obby`

## Official docs

- [RopeConstraint](https://create.roblox.com/docs/reference/engine/classes/RopeConstraint)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
