---
name: roblox-action-rpg
description: Build an action RPG with real-time combat, classes, quests, bosses, loot and levels, where the server decides every hit and reward. Use for open world RPGs, sword adventures and roguelite survivor games.
license: MIT
metadata:
  category: games-rpg
---

# Action RPG

An action RPG promises that the character gets stronger and the player gets better, both at once. Fights are live and skill matters, but the numbers on the gear decide how far a player can push.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Stats, enemy design and content plans are in `references/design.md`.

## Core loop

1. Take a goal from a person, a board or the map.
2. Travel to the area. The trip should show the next, harder place.
3. Fight: read the enemy's warning, dodge or block, then strike.
4. Collect experience, coins and a drop.
5. Spend: level a stat, equip gear, unlock a skill.
6. Beat the area boss to open the next region.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Open world adventure | Exploring, hidden bosses | Landmarks and travel |
| Mission based | Short runs with friends | Boss variety and drop screens |
| Hardcore | Real risk, secrets | Combat timing and fair deaths |
| Survivor roguelite | Weapons that fire alone, builds | Upgrade choices and enemy count |
| Gear hunter | The next better item | Item stats that change play |

A hardcore game with permanent loss and a casual farming game want opposite economies. Choose one.

## Build order

1. One weapon against one enemy in a gray room. Tune until hitting feels good (`roblox-melee-combat`).
2. A dodge or block, and an enemy attack with a clear wind-up (`roblox-enemy-ai`).
3. Experience, three stats and saved progress (`roblox-player-data`).
4. Drops and an inventory (`roblox-loot-tables`, `roblox-inventory`).
5. One area with quests and a boss (`roblox-quests`).
6. A second weapon that plays differently.
7. Parties, then trading once the item economy is stable.

## The key system

The client says which skill it used and nothing else. The server checks cooldown and stamina, finds targets in front of the character, works out damage and shares experience among everyone who helped.

```luau
-- ServerScriptService/Combat.server.luau
-- Enemies are models in workspace.Enemies with a Humanoid, HumanoidRootPart and XP attribute.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Skill = { cooldown: number, stamina: number, range: number, halfAngle: number, power: number }

local SKILLS: { [string]: Skill } = {
	Slash = { cooldown = 0.5, stamina = 0, range = 8, halfAngle = 60, power = 1 },
	Cleave = { cooldown = 4, stamina = 30, range = 10, halfAngle = 100, power = 2.2 },
	Lunge = { cooldown = 6, stamina = 25, range = 14, halfAngle = 25, power = 1.8 },
}
local MAX_STAMINA, REGEN = 100, 12

type State = { ready: { [string]: number }, stamina: number, stamped: number }

local remote = Instance.new("RemoteEvent")
remote.Name = "UseSkill"
remote.Parent = ReplicatedStorage

local states: { [Player]: State } = {}
local credit: { [Model]: { [Player]: number } } = setmetatable({}, { __mode = "k" }) :: any

local function levelUp(player: Player, gained: number)
	local level = tonumber(player:GetAttribute("Level")) or 1
	local xp = (tonumber(player:GetAttribute("XP")) or 0) + gained
	while level < 100 and xp >= 50 * level ^ 1.5 do
		xp -= math.floor(50 * level ^ 1.5)
		level += 1
	end
	player:SetAttribute("Level", level)
	player:SetAttribute("XP", math.floor(xp))
end

local function reward(enemy: Model)
	local shares = credit[enemy]
	credit[enemy] = nil
	if not shares then
		return
	end
	local humanoid = enemy:FindFirstChildOfClass("Humanoid")
	local maxHealth = humanoid and humanoid.MaxHealth or 1
	local xp = tonumber(enemy:GetAttribute("XP")) or 0
	for player, damage in shares do
		if player.Parent == Players and damage >= maxHealth * 0.1 then
			levelUp(player, xp) -- everyone who did a fair part gets full experience
		end
	end
end

local function strike(player: Player, root: BasePart, skill: Skill)
	local folder = workspace:FindFirstChild("Enemies")
	if not folder then
		return
	end
	local strength = tonumber(player:GetAttribute("Strength")) or 1
	local damage = skill.power * (10 + strength * 2)
	local facing = root.CFrame.LookVector
	for _, enemy in folder:GetChildren() do
		local humanoid = enemy:FindFirstChildOfClass("Humanoid")
		local target = enemy:FindFirstChild("HumanoidRootPart")
		if not enemy:IsA("Model") or not humanoid or humanoid.Health <= 0 then
			continue
		end
		if not target or not target:IsA("BasePart") then
			continue
		end
		local offset = target.Position - root.Position
		if offset.Magnitude > skill.range + target.Size.Magnitude / 2 then
			continue
		end
		if offset.Magnitude > 3 and facing:Angle(offset.Unit) > math.rad(skill.halfAngle) then
			continue
		end
		local dealt = math.min(damage, humanoid.Health)
		local shares = credit[enemy] or {}
		credit[enemy] = shares
		shares[player] = (shares[player] or 0) + dealt
		humanoid:TakeDamage(dealt)
		if humanoid.Health <= 0 then
			reward(enemy)
		end
	end
end

remote.OnServerEvent:Connect(function(player: Player, name: unknown)
	if typeof(name) ~= "string" then
		return
	end
	local skill = SKILLS[name]
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not skill or not humanoid or humanoid.Health <= 0 or not root or not root:IsA("BasePart") then
		return
	end
	local now = os.clock()
	local state: State = states[player] or { ready = {}, stamina = MAX_STAMINA, stamped = now }
	states[player] = state
	state.stamina = math.min(MAX_STAMINA, state.stamina + (now - state.stamped) * REGEN)
	state.stamped = now
	if now < (state.ready[name] or 0) or state.stamina < skill.stamina then
		return
	end
	state.ready[name] = now + skill.cooldown
	state.stamina -= skill.stamina
	player:SetAttribute("Stamina", math.floor(state.stamina))
	strike(player, root, skill)
end)

Players.PlayerRemoving:Connect(function(player)
	states[player] = nil
end)
```

The facing direction comes from a character the client controls, so aim is trusted but range, timing and damage are not. Play animations and effects on the client at once, and let health bars follow the server.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Normal enemy | Dies in 3 to 6 hits at equal level |
| Enemy wind-up | 0.5 to 0.8 s, longer for heavy hits |
| First level | Under 1 minute |
| Level 10 | About 30 to 45 minutes |
| Boss fight | 90 seconds to 4 minutes for a small party |
| Drop chance for a key item | 5 to 10%, with a guarantee after about 25 kills |

## Map and interface

- Build regions that differ in color and skyline, so a screenshot names the place.
- Keep health, stamina, three or four skill buttons and one tracked quest on screen.
- Mark boss attacks on the floor with shape as well as color.
- Put a respawn point near every boss door.

## Money

Games of this type mostly sell double experience or mastery, extra storage and loadout slots, drop bonuses, fast travel or boats, and in many, rerolls for a random ability. `references/games.md` lists real prices. Sell speed and room, keep every region and boss reachable without paying, and follow `roblox-paid-random-items` for anything random that costs Robux or a currency bought with Robux.

## Common mistakes

- Health bars that grow while attacks stay the same, so harder only means longer.
- Deaths from hits the player could not see coming.
- One stat that is always best.
- Quests that are all "defeat 20".
- Saving only when the player leaves.

## Test before launch

- Fire the skill remote 100 times a second. Damage must not rise.
- Kill a boss with two players, one of whom leaves just before it dies.
- Fight with 200 ms of delay on a phone.
- Play from a new save to the second region without help.
- Compare each build's time to kill the same boss.

## Related skills

`roblox-melee-combat`, `roblox-abilities`, `roblox-enemy-ai`, `roblox-loot-tables`, `roblox-quests`, `roblox-player-data`, `roblox-secure-remotes`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)
