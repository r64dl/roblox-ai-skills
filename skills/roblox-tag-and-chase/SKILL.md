---
name: roblox-tag-and-chase
description: Build tag games and playground chases with server-checked tags, lag-fair ranges, no tag-backs, bomb timers, freeze tag and musical chairs. Use for tag, hot potato, dodgeball and infection modes.
license: MIT
metadata:
  category: games-party
---

# Tag and playground games

Children invented these games long ago, and they need no tutorial: run, chase, pass it on. Your work is to make the touch feel fair and the running space interesting.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Mode rules, maps and controls are in `references/design.md`.

## Core loop

1. Someone is it, loudly and visibly.
2. Everyone runs, dodges and uses the map.
3. A tag passes the role with a short stun or shield.
4. A timer ends the round: an explosion of confetti, a winner, a swap.
5. Start again within ten seconds.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Bomb tag or hot potato | Panic at the last second | Timer clarity |
| Infection | A growing threat | Balance of speed |
| Freeze tag | Rescuing friends | Unfreeze safety |
| Musical chairs | A sudden scramble | Seat claiming |
| Dodgeball | Aim and catch | Throw hit checks |

## Build order

1. Two players, one tag, gray arena. Does it feel fair to both?
2. Timer, elimination and restart (`roblox-round-system`).
3. A map with loops, height and shortcuts.
4. One movement toy, such as a jump pad or dash (`roblox-movement-abilities`).
5. Wins and cosmetics (`roblox-player-data`).
6. More modes on the same tag rules.

## The key system

The server decides every tag. With delay, the tagger sees their target slightly in the past, so the server keeps half a second of positions and checks the target where the tagger saw them.

```luau
-- ServerScriptService/BombTag.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

type Sample = { at: number, position: Vector3 }

local RANGE, NO_TAGBACK, FUSE = 7, 1.5, 20

local remote = Instance.new("RemoteEvent")
remote.Name = "Tag"
remote.Parent = ReplicatedStorage

local history: { [Player]: { Sample } } = {}
local holder: Player? = nil
local previous: Player? = nil
local passedAt, explodesAt = 0, 0

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if humanoid and humanoid.Health > 0 and root and root:IsA("BasePart") and not player:GetAttribute("Out") then
		return root
	end
	return nil
end

local function give(player: Player?)
	if holder then
		holder:SetAttribute("Bomb", false)
	end
	previous, holder, passedAt = holder, player, os.clock()
	if player then
		player:SetAttribute("Bomb", true)
	end
end

local function positionAt(player: Player, when: number): Vector3?
	local samples = history[player]
	if not samples then
		return nil
	end
	for i = #samples, 1, -1 do
		if samples[i].at <= when then
			return samples[i].position
		end
	end
	return if samples[1] then samples[1].position else nil
end

remote.OnServerEvent:Connect(function(player: Player, target: unknown)
	if player ~= holder or typeof(target) ~= "Instance" or not target:IsA("Player") then
		return
	end
	local now = os.clock()
	if target == player or now - passedAt < 0.4 or (target == previous and now - passedAt < NO_TAGBACK) then
		return
	end
	local mine, theirs = rootOf(player), rootOf(target)
	if not mine or not theirs then
		return
	end
	local rewind = math.min(player:GetNetworkPing() * 2 + 0.05, 0.4)
	local seen = positionAt(target, now - rewind) or theirs.Position
	if (mine.Position - seen).Magnitude <= RANGE then
		give(target)
	end
end)

local function alive(): { Player }
	local list = {}
	for _, player in Players:GetPlayers() do
		if rootOf(player) then
			table.insert(list, player)
		end
	end
	return list
end

RunService.Heartbeat:Connect(function()
	local now = os.clock()
	for _, player in Players:GetPlayers() do
		local root = rootOf(player)
		if root then
			local samples = history[player] or {}
			history[player] = samples
			table.insert(samples, { at = now, position = root.Position })
			while samples[1] and now - samples[1].at > 0.6 do
				table.remove(samples, 1)
			end
		end
	end
	local players = alive()
	if #players < 2 then
		give(nil)
		return
	end
	local current = holder
	if not current or not rootOf(current) then
		give(players[math.random(#players)])
		explodesAt = now + FUSE
	elseif now >= explodesAt then
		current:SetAttribute("Out", true)
		give(nil)
	end
	ReplicatedStorage:SetAttribute("FuseLeft", math.max(math.ceil(explodesAt - now), 0))
end)

Players.PlayerRemoving:Connect(function(player)
	history[player] = nil
	if holder == player then
		give(nil)
	end
	if previous == player then
		previous = nil
	end
end)
```

Your round script clears `Out` when a new round starts. A leaving holder gets a fresh fuse for the next one.

## Starting numbers

Starting points to test.

| Thing | Start with |
| --- | --- |
| Tag range | 6 to 8 studs |
| Stun or shield after a tag | 0.4 s and no tag-back for 1.5 s |
| Tagger speed bonus | 0 to 8% |
| Fuse | 15 to 25 s, hidden in the last seconds as an option |
| Arena size | Cross it in 6 to 10 s |
| Players per bomb | 8 |

## Map and interface

- Loops beat dead ends. Give every hiding corner two exits.
- Make the holder glow, with an icon and ticking sound.
- Show an off-screen arrow to the threat.
- Keep a spectator view for those who are out.

## Money

Common sales are trails, effects, chairs, potato skins, double rewards, revives and abilities. `references/games.md` lists real prices. A paid revive or immunity changes who wins, so keep such items out of ranked rounds and show when they are used.

## Common mistakes

- Trusting a client that says it touched someone.
- Using `Touched` alone, which misses fast runners.
- Instant tag-backs.
- Out players waiting for minutes.
- Speed items that the chaser cannot match.

## Test before launch

- Tag with 250 ms of delay, both as chaser and chased.
- Reset while holding the bomb.
- Fire the remote at a player across the map.
- Play with two players and with thirty.

## Related skills

`roblox-round-system`, `roblox-movement-abilities`, `roblox-projectiles`, `roblox-collision-groups`, `roblox-level-design`, `roblox-anti-cheat`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
