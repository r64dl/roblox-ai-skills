---
name: roblox-tactical-shooter
description: Build a team tactical shooter with slow deliberate fights, downed and revive states, squads, objectives, loadout classes and mission or large battle modes. Use for police raid, milsim or capture the point games.
license: MIT
metadata:
  category: games-shooter
---

# Tactical and military shooters

Tactical shooters reward the team that talks, waits and covers each other. A single mistake is costly, but a teammate can often fix it, and that rescue is what players remember.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Objectives, classes and tone are in `references/design.md`.

## Core loop

1. Choose a class and a squad.
2. Plan a route to the objective.
3. Advance using cover.
4. Make contact, suppress, flank.
5. Revive, resupply and take the point.
6. Debrief with a score for teamwork.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Co-op raid | Careful room clearing | Enemy reactions, arrest option |
| Large battle | Frontlines and vehicles | Spawning, roles |
| Trench or siege | Holding ground | Map lanes, building |
| Open mission | Freedom of approach | Distinct sites |
| Small team rounds | One life stakes | Fair maps, short rounds |

## Build order

1. One building, one weapon, two squad mates. Is slow movement tense?
2. Hit checks on the server (`roblox-guns-hitscan`).
3. Downed and revive.
4. One objective and a win rule.
5. Three classes with real differences.
6. Vehicles and progression (`roblox-vehicles`, `roblox-player-data`).

## The key system

Lethal damage puts a player down instead of defeating them. A teammate holds a prompt to revive, the server confirms team and distance, and a bleed out timer prevents endless waiting. Weapons call `Damage`.

```luau
-- ServerScriptService/Downed.server.luau
local ServerStorage = game:GetService("ServerStorage")
local Players = game:GetService("Players")

local BLEED_SECONDS, REVIVE_HEALTH = 30, 35
local down: { [Humanoid]: number } = {}
local serial = 0

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function knockDown(player: Player, humanoid: Humanoid, root: BasePart)
	serial += 1
	local id = serial
	down[humanoid] = id
	humanoid.Health = 1
	humanoid.WalkSpeed, humanoid.JumpPower, humanoid.JumpHeight = 3, 0, 0
	player:SetAttribute("Downed", true)

	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "Revive"
	prompt.ActionText = "Revive"
	prompt.HoldDuration = 4
	prompt.MaxActivationDistance = 8
	prompt.Parent = root

	local function clear()
		down[humanoid] = nil
		prompt:Destroy()
		player:SetAttribute("Downed", nil)
	end

	prompt.Triggered:Connect(function(medic)
		local medicRoot = rootOf(medic)
		if down[humanoid] ~= id or medic == player or medic.Team ~= player.Team then
			return
		end
		if not medicRoot or medic:GetAttribute("Downed") or (medicRoot.Position - root.Position).Magnitude > 10 then
			return
		end
		clear()
		humanoid.Health = REVIVE_HEALTH
		humanoid.WalkSpeed, humanoid.JumpPower, humanoid.JumpHeight = 16, 50, 7.2
		medic:SetAttribute("Revives", (tonumber(medic:GetAttribute("Revives")) or 0) + 1)
	end)

	task.delay(BLEED_SECONDS, function()
		if down[humanoid] == id then
			clear()
			humanoid.Health = 0
		end
	end)

	humanoid.Died:Once(function()
		if down[humanoid] == id then
			clear()
		end
	end)
end

local function damage(victim: Player, amount: number)
	local character = victim.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = rootOf(victim)
	if not humanoid or not root or humanoid.Health <= 0 or amount ~= amount or amount <= 0 then
		return
	end
	if down[humanoid] or amount < humanoid.Health then
		humanoid:TakeDamage(amount)
	else
		knockDown(victim, humanoid, root)
	end
end

local api = Instance.new("BindableEvent")
api.Name = "Damage"
api.Parent = ServerStorage
api.Event:Connect(damage)

Players.PlayerRemoving:Connect(function(player)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		down[humanoid] = nil
	end
end)
```

Default health regeneration also runs while downed, so replace the `Health` script if you want it to stay at one. Weapon scripts must refuse shots from a player with `Downed`. Restore your own class speeds, not fixed numbers, and hide a player's own revive prompt on their client.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Time to down | 2 to 4 body hits |
| Bleed out | 30 s |
| Revive hold | 4 s |
| Squad size | 4 to 6 |
| Walk back to action | Under 30 s |

## Map and interface

- Every objective needs three approaches and cover along each.
- Show teammates through simple markers, never enemies.
- Keep the screen plain: ammo, squad health, objective.

## Money

Listed games sell camo and skins, emotes, extra experience and cash, classes or faction kits, vehicles and strong weapons. Sell camo, voices and emotes. Paid tanks or launchers make free players targets.

## Common mistakes

- Realism that means long walks and instant defeat.
- No reason to stay with the squad.
- Enemies that see through walls.
- Real conflicts, real extremist symbols or current events as themes.

## Test before launch

- Revive across teams, from far away and while downed.
- Damage a downed player until defeat.
- Leave while downed.
- Play a match as the losing side.

Watch two new players share a mission. If neither learns that reviving exists before the first defeat, show the prompt during a short practice room at the start.

Also test the objective with one side outnumbered and confirm the match can still end by timer.

## Related skills

`roblox-guns-hitscan`, `roblox-fps-viewmodel`, `roblox-enemy-ai`, `roblox-vehicles`, `roblox-round-system`, `roblox-content-policy`

## Official docs

- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
- [Teams](https://create.roblox.com/docs/players/teams)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
