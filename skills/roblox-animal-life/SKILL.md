---
name: roblox-animal-life
description: Build an animal life simulator where players live as wolves, cats, birds or insects, follow scents, form packs, find food, raise young and roleplay in the wild. Use for feral survival and pet-eye-view games.
license: MIT
metadata:
  category: games-rpg
---

# Animal life

Players want to be something that is not a person. They move on four legs, read the world by smell and sound, belong to a group and tell their own stories. A convincing body and a believable habitat matter more than a long list of systems.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Species, families and content are in `references/design.md`. For creatures whose main story is growing huge or flying, see `roblox-dragon-dinosaur`.

## Core loop

1. Choose an animal and markings.
2. Sniff out food, water or friends.
3. Act like the animal: stalk, climb, dig, groom, carry.
4. Return to the den with what you found.
5. Grow, earn new markings or help the group.
6. Meet a change: a season, a storm, a rival.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Wild survival | Predator and prey tension | Senses and hiding |
| Clan roleplay | Stories and names | Poses, markings, chat |
| Mischievous pet | Knocking things off shelves | Physics that feels funny |
| Colony | Building an underground home | Digging and ant trails |
| Evolution clicker | Bigger forms fast | Clear upgrades |

## Build order

1. One animal that feels right to move: turn, jump, sit, lie down (`roblox-procedural-animation`, `roblox-animation`).
2. A habitat with cover at that animal's height.
3. Food and water.
4. Scent, then packs.
5. A den and young.
6. A second animal that experiences the same map differently.

## The key system

Smell is what a human avatar cannot do. The server drops a trail point as each animal moves and, when asked, returns only nearby points, with their age. A packmate is named; a stranger is only a kind of animal.

```luau
-- ServerScriptService/Scent.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Mark = { position: Vector3, at: number }

local LIFE, EVERY, KEEP = 90, 1.5, 60 -- seconds a mark lasts, sample rate, marks per animal
local SNIFF_RANGE, SNIFF_COOLDOWN, PACK_MAX = 120, 4, 8

local remote = Instance.new("RemoteFunction")
remote.Name = "Animal"
remote.Parent = ReplicatedStorage

local trails: { [Player]: { Mark } } = {}
local packOf: { [Player]: { [Player]: boolean } } = {}
local invites: { [Player]: Player } = {} -- invited player to inviter
local nextSniff: { [Player]: number } = {}

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function sniff(player: Player)
	local root = rootOf(player)
	local now = os.clock()
	if not root or now < (nextSniff[player] or 0) then
		return nil
	end
	nextSniff[player] = now + SNIFF_COOLDOWN
	local found = {}
	local pack = packOf[player]
	for other, marks in trails do
		if other == player then
			continue
		end
		local known = pack ~= nil and pack[other] == true
		local sent = 0
		for index = #marks, 1, -1 do -- newest first
			local mark = marks[index]
			local age = now - mark.at
			if age > LIFE or sent >= 8 then
				break
			end
			if (mark.position - root.Position).Magnitude <= SNIFF_RANGE then
				sent += 1
				table.insert(found, {
					position = mark.position,
					strength = 1 - age / LIFE,
					kind = other:GetAttribute("Species"),
					name = if known then other.DisplayName else nil,
				})
			end
		end
	end
	return found
end

local function join(player: Player, inviter: Player): boolean
	if invites[player] ~= inviter or packOf[player] or inviter.Parent ~= Players then
		return false
	end
	invites[player] = nil
	local pack: { [Player]: boolean } = packOf[inviter] or { [inviter] = true }
	local size = 0
	for _ in pack do
		size += 1
	end
	if size >= PACK_MAX then
		return false
	end
	pack[player] = true
	packOf[inviter], packOf[player] = pack, pack
	return true
end

local function leave(player: Player)
	local pack = packOf[player]
	packOf[player] = nil
	if pack then
		pack[player] = nil
		local last = next(pack)
		if last and next(pack, last) == nil then
			packOf[last] = nil -- a pack of one is no pack
		end
	end
end

remote.OnServerInvoke = function(player: Player, action: unknown, other: unknown): any
	if action == "Sniff" then
		return sniff(player)
	elseif action == "Leave" then
		leave(player)
		return true
	end
	if typeof(other) ~= "Instance" or not other:IsA("Player") or other == player then
		return false
	end
	if action == "Invite" and not packOf[other] then
		invites[other] = player
		return true -- tell the other client through your own event
	elseif action == "Accept" then
		return join(player, other)
	end
	return false
end

Players.PlayerRemoving:Connect(function(player)
	leave(player)
	trails[player], invites[player], nextSniff[player] = nil, nil, nil
	for invited, inviter in invites do
		if inviter == player then
			invites[invited] = nil
		end
	end
end)

while true do
	task.wait(EVERY)
	for _, player in Players:GetPlayers() do
		local root = rootOf(player)
		if not root then
			continue
		end
		local marks = trails[player] or {}
		trails[player] = marks
		local last = marks[#marks]
		if not last or (last.position - root.Position).Magnitude > 6 then
			table.insert(marks, { position = root.Position, at = os.clock() })
		end
		if #marks > KEEP then
			table.remove(marks, 1)
		end
	end
end
```

On the client, draw each point as a small drifting wisp that fades with `strength`. Water crossings or rain can wipe marks, which gives prey a way out.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Walk, trot, sprint | Three speeds, sprint limited by 6 to 10 s of stamina |
| Hunger | 8 to 10 minutes, slow in roleplay versions |
| Young to adult | 10 to 20 minutes |
| Pack size | Up to 8 |
| Scent life | 60 to 120 s |

## Map and interface

- Build at animal height: logs to crawl under, tall grass, ledges.
- Hide most of the interface. Show needs only when low.
- Give each region a sound a player can steer by.

## Money

Games of this type mostly sell rare coats and species, markings, packs of seasonal looks, faster growth and more coins. `references/games.md` lists real prices. Sell looks first; a paid predator that wins every fight drives prey players away.

## Common mistakes

- A human walk on a fox body.
- Predators farming new players.
- Roleplay crowded out by forced combat.
- Custom names shown without filtering.

## Test before launch

- Invite someone who then leaves.
- Sniff with 40 animals and measure the reply size.
- Walk every slope and tunnel as each species.
- Check calls and poses on touch.

## Related skills

`roblox-characters`, `roblox-procedural-animation`, `roblox-creature-design`, `roblox-social-features`, `roblox-text-filtering`, `roblox-dragon-dinosaur`

## Official docs

- [Characters](https://create.roblox.com/docs/characters)
- [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote)
- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
