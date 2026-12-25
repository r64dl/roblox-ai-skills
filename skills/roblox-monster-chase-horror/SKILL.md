---
name: roblox-monster-chase-horror
description: Build room by room monster horror with numbered doors, fair tells, hiding spots, keys, chases and co-op runs. Use for door progression horror, mascot monster escapes and chapter chase games.
license: MIT
metadata:
  category: games-survival
---

# Room by room monster horror

Players move forward through rooms while creatures test one rule each. The scare is loud, but the reason to replay is learning: every death should teach the player what to do next time.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Room data, creature design and controls are in `references/design.md`. For general fear craft, read `roblox-horror`.

## Core loop

1. Open the next door.
2. Scan the room for loot, a key and hiding places.
3. Notice a tell: a flicker, a hum, a sudden hush.
4. Respond with the right rule.
5. Reach a set piece chase or puzzle.
6. Die or escape, learn, and run again.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Endless hotel run | Mastering creature rules | Tells, room variety, pacing |
| Chapter escape | A story and a finale | Scripted moments, puzzles |
| Collect and flee | Grabbing items past a stalker | One open map, patrols |
| Command game | Obeying a creepy host | Clear instructions, timing |
| Mascot co-op | Cute characters that turn | Roles, floors, personality |

Design your own creatures. Copies of well-known hotel, mascot or toy factory monsters are both risky and forgettable.

## Build order

1. Ten rooms in a row, doors that open, one creature and a closet.
2. Room generation from a set of templates, checked for dead ends.
3. Keys and locked doors.
4. A second creature with the opposite rule.
5. One chase sequence with a rehearsed route.
6. A death screen that explains the rule.
7. Lobby, parties and saved unlocks.

## The key system

The server runs the threat: the warning, the rush and the check of who is safe. Hiding is a server record of who is in which closet, not a client animation.

```luau
-- ServerScriptService/Rush.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local WARNING, PASS_TIME, REACH = 4, 2, 9

local remote = Instance.new("RemoteEvent")
remote.Name = "Hide"
remote.Parent = ReplicatedStorage

local hiding: { [Player]: Model } = {}
local occupant: { [Model]: Player } = {}
local running = false

local function leave(player: Player)
	local closet = hiding[player]
	if closet then
		occupant[closet] = nil
		hiding[player] = nil
		player:SetAttribute("Hidden", false)
	end
end

remote.OnServerEvent:Connect(function(player: Player, closet: unknown)
	if closet == nil then
		leave(player)
		return
	end
	if typeof(closet) ~= "Instance" or not closet:IsA("Model") or closet:GetAttribute("Closet") ~= true then
		return
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not closet:IsDescendantOf(workspace) or not root or not root:IsA("BasePart") then
		return
	end
	if hiding[player] or occupant[closet] then
		return -- one player per closet
	end
	if (root.Position - closet:GetPivot().Position).Magnitude > REACH then
		return
	end
	hiding[player], occupant[closet] = closet, player
	player:SetAttribute("Hidden", true)
end)

local function isSafe(player: Player, root: BasePart): boolean
	local closet: Model? = hiding[player]
	return closet ~= nil and (root.Position - closet:GetPivot().Position).Magnitude <= REACH
end

local function rush(rooms: { Model }, inPlay: { Player })
	if running or #rooms == 0 then
		return
	end
	running = true
	for _, room in rooms do
		room:SetAttribute("Flicker", true)
	end
	task.wait(WARNING)
	local hit: { [Player]: boolean } = {}
	for _, room in rooms do
		if not room.Parent then
			continue
		end
		room:SetAttribute("Rushing", true)
		local boxCFrame, size = room:GetBoundingBox()
		local ending = os.clock() + PASS_TIME / #rooms
		repeat
			for _, player in inPlay do
				local character = player.Character
				local humanoid = character and character:FindFirstChildOfClass("Humanoid")
				local root = humanoid and humanoid.RootPart
				if player.Parent == Players and humanoid and root and humanoid.Health > 0 and not hit[player] then
					local at = boxCFrame:PointToObjectSpace(root.Position)
					local inside = math.abs(at.X) <= size.X / 2 and math.abs(at.Z) <= size.Z / 2
					if inside and not isSafe(player, root) then
						hit[player] = true
						player:SetAttribute("LastDeath", "Rush")
						humanoid.Health = 0
					end
				end
			end
			task.wait(0.1)
		until os.clock() >= ending
		room:SetAttribute("Rushing", false)
		room:SetAttribute("Flicker", false)
	end
	running = false
end

Players.PlayerRemoving:Connect(leave)
Players.PlayerAdded:Connect(function(player)
	player.CharacterRemoving:Connect(function()
		leave(player)
	end)
end)

local trigger = Instance.new("BindableFunction")
trigger.Name = "Rush" -- the room director invokes this with rooms in travel order
trigger.OnInvoke = rush
trigger.Parent = game:GetService("ServerStorage")
```

Clients read `Flicker` and `Rushing` to play lights, sound and the creature model. Disable walking while hidden and move the camera inside the closet.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Warning time | 4 s at first, never under 2.5 s |
| First creature | After 8 to 10 quiet doors |
| Closets | At least one within a few seconds in any rush room |
| Run length | 20 to 40 doors at launch |
| Chase | 45 to 90 s with checkpoints |
| Party size | 1 to 4 |

## Map and interface

- Number every door. It is the score and the way friends compare.
- Keep interaction prompts large and close.
- Give each creature its own sound and light change.
- The death screen shows one hint, then offers a fast retry.
- Show teammates and let the eliminated watch.

## Money

Passes and products seen in `references/games.md` include revives, flashlights, radar, night vision, emotes, skins, bundles and admin powers in private runs. Cap revives, keep the game finishable without buying and never aim a scare at pushing a purchase at the moment of death with a countdown. Random crates follow `roblox-paid-random-items`.

## Common mistakes

- A death with no tell.
- Too many hiding spots, or none where it matters.
- The same room order every run.
- Long unskippable intros on retries.
- Extreme gore or imagery that does not suit the maturity you declared.

## Test before launch

- Spam the closet remote and hide from across the room.
- Die while hidden and leave while hidden. The closet must free up.
- Time the warning with a slow walker on a phone.
- Run with four players and count closets.
- Fill in the content maturity questionnaire truthfully.

## Related skills

`roblox-horror`, `roblox-procedural-generation`, `roblox-enemy-ai`, `roblox-cutscenes`, `roblox-audio`, `roblox-content-policy`

## Official docs

- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
- [Audio](https://create.roblox.com/docs/audio)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
