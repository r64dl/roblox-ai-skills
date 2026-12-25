---
name: roblox-ninja
description: Build a ninja game with hand sign technique casting, a chakra-like focus meter, substitution dodges, stealth, clan styles and missions, using original characters and lore. Use for ninja arenas, open world ninja RPGs and technique fighting.
license: MIT
metadata:
  category: games-action
---

# Ninja and technique games

A ninja fight feels clever. The attacker commits to a technique the defender can recognize, the defender answers with timing or a vanishing trick, and movement across roofs and trees ties it together.

`references/games.md` lists real games with links, prices and thumbnail notes. `references/design.md` covers technique data, movement, stealth, missions, clans and controls.

Many games in this genre copy one famous manga. Do not copy its names, villages, headbands, eye powers, beasts or characters. Build your own world and read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Core loop

1. Take a mission or enter an arena.
2. Travel fast over rooftops.
3. Open with thrown tools and close strikes.
4. Weave signs for a technique, spending focus.
5. Answer the enemy's technique with a dodge or substitution.
6. Earn scrolls and ranks, and learn new techniques.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Arena fighter | Clashes and awakenings | Counters and clarity |
| Open world RPG | Clans, elements, long growth | Missions and places |
| Ninja roleplay | A village, a team, a story | Social tools |
| Obstacle course | Movement mastery | Controls and checkpoints |
| Click and grow | Numbers and islands | Visible progress |

## Build order

1. Movement: double jump, dash, wall run (`roblox-movement-abilities`).
2. Melee and thrown tools (`roblox-projectiles`).
3. One three-sign technique and focus.
4. Substitution.
5. Missions against computer enemies (`roblox-quests`, `roblox-enemy-ai`).
6. More techniques and clan styles.

## The key system

Signs are a short input sequence. Longer sequences are stronger and easier to interrupt. The server tracks the sequence, its timing and the cost, and substitution is a timed escape that uses a charge.

```luau
-- ServerScriptService/Techniques.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

type Technique = { id: string, cost: number, cooldown: number }
type Ninja = { signs: string, lastSign: number, focus: number, swaps: number, swapUntil: number, ready: { [string]: number } }

local TECHNIQUES: { [string]: Technique } = {
	AB = { id = "PaperCranes", cost = 20, cooldown = 6 },
	ACB = { id = "MistStep", cost = 30, cooldown = 10 },
	CABC = { id = "BambooCage", cost = 55, cooldown = 18 },
}
local SIGN_GAP, SIGN_MIN, SWAP_WINDOW = 1.2, 0.12, 0.35

local remote = Instance.new("RemoteEvent")
remote.Name = "Technique"
remote.Parent = ReplicatedStorage
local cast = Instance.new("BindableEvent")
cast.Name = "TechniqueCast"
cast.Parent = game:GetService("ServerStorage")

local ninjas: { [Player]: Ninja } = {}

local function alive(player: Player): boolean
	local humanoid = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	return humanoid ~= nil and humanoid.Health > 0
end

local function clear(player: Player, ninja: Ninja)
	ninja.signs = ""
	player:SetAttribute("Signs", "")
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	local ninja = ninjas[player]
	if not ninja or not alive(player) then
		return
	end
	local now = os.clock()
	if action == "Sign" and (value == "A" or value == "B" or value == "C") then
		if now - ninja.lastSign < SIGN_MIN then
			return
		end
		if now - ninja.lastSign > SIGN_GAP or #ninja.signs >= 4 then
			ninja.signs = ""
		end
		ninja.signs ..= value :: string
		ninja.lastSign = now
		player:SetAttribute("Signs", ninja.signs)
	elseif action == "Release" then
		local technique = TECHNIQUES[ninja.signs]
		local fresh = now - ninja.lastSign <= SIGN_GAP
		clear(player, ninja)
		if not technique or not fresh or ninja.focus < technique.cost or now < (ninja.ready[technique.id] or 0) then
			return
		end
		ninja.focus -= technique.cost
		ninja.ready[technique.id] = now + technique.cooldown
		player:SetAttribute("Focus", math.floor(ninja.focus))
		cast:Fire(player, technique.id)
	elseif action == "Swap" and ninja.swaps > 0 and now > ninja.swapUntil then
		ninja.swaps -= 1
		ninja.swapUntil = now + SWAP_WINDOW
		clear(player, ninja)
		player:SetAttribute("Swaps", ninja.swaps)
	end
end)

local hurt = Instance.new("BindableFunction")
hurt.Name = "HurtNinja"
hurt.Parent = game:GetService("ServerStorage")
hurt.OnInvoke = function(victim: Player, amount: number): boolean
	local ninja = ninjas[victim]
	local character = victim.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not ninja or not character or not humanoid then
		return false
	end
	if os.clock() <= ninja.swapUntil then
		ninja.swapUntil = 0
		character:PivotTo(character:GetPivot() * CFrame.new(0, 0, 14))
		remote:FireAllClients("Substituted", victim)
		return false
	end
	clear(victim, ninja)
	humanoid:TakeDamage(amount)
	return true
end

local function join(player: Player)
	ninjas[player] = { signs = "", lastSign = 0, focus = 100, swaps = 2, swapUntil = 0, ready = {} }
end
Players.PlayerAdded:Connect(join)
for _, player in Players:GetPlayers() do
	join(player)
end
Players.PlayerRemoving:Connect(function(player)
	ninjas[player] = nil
end)

task.spawn(function()
	local swapTimer = 0
	while true do
		local step = task.wait(0.25)
		swapTimer += step
		for player, ninja in ninjas do
			ninja.focus = math.min(100, ninja.focus + 6 * step)
			player:SetAttribute("Focus", math.floor(ninja.focus))
			if swapTimer >= 20 and ninja.swaps < 2 then
				ninja.swaps += 1
				player:SetAttribute("Swaps", ninja.swaps)
			end
		end
		if swapTimer >= 20 then
			swapTimer = 0
		end
	end
end)
```

All damage goes through `HurtNinja`, so hits interrupt signs and substitution works against everything. Check that the landing spot is clear before moving the character, or a wall will catch them.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Signs per technique | 2 to 4 |
| Time to weave | About 0.3 s per sign |
| Focus | 100, refills 6 per second |
| Substitution | 2 charges, 0.35 s window, 20 s refill |
| Server size | 12 to 20 |

## Map and interface

- Roofs, branches and water reward movement.
- Show woven signs above the caster so others can read them.
- A scroll screen lists each sequence you know, so memory is optional.
- Mission boards near spawn.

## Money

Games checked here sell extra element or clan slots, roll skips, faster rolls, doubled drops and mastery, emotes, private servers and course helpers. Clan rolls bought with money are paid random items, so publish odds (`roblox-paid-random-items`). Sell variety and looks before strength.

## Common mistakes

- Sequences too long to use on a phone.
- A technique with no answer.
- Substitution so frequent that nobody can be hit.
- Rare clan rolls that decide every fight.
- Borrowed lore that gets the game removed.

## Test before launch

- Send signs faster than a person could and release without signs.
- Get hit mid sequence.
- Substitute next to a wall and on a ledge.
- Cast every technique on touch.

## Related skills

`roblox-abilities`, `roblox-movement-abilities`, `roblox-melee-combat`, `roblox-projectiles`, `roblox-quests`, `roblox-secure-remotes`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Animation](https://create.roblox.com/docs/animation)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
