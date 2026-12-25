---
name: roblox-anime-sports
description: Build an ability-based sports game where styles give special shots, dashes, a charged awakening meter and dramatic moments on top of soccer, volleyball, basketball or other ball rules. Use for super-powered sports.
license: MIT
metadata:
  category: games-sports
---

# Ability based sports

This is a sport with superpowers. The normal rules give structure, and each player's style gives them one or two moments to be the hero of the match.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Style design, awakening, acquisition and content are in `references/design.md`.

Build your own world, characters and styles. Many games in this genre copy a known sports anime, and copied names, looks and moves can get a game removed. Read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Core loop

1. Pick a style and a side.
2. Play the base sport: move, pass, receive, shoot.
3. Spend a cooldown ability at the right moment.
4. Fill the awakening meter through good play, then unleash it.
5. Win, earn currency, try or upgrade styles.

Matches of 3 to 6 minutes let players try several styles in a sitting.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Soccer strikers | Solo breakthroughs | Dribble and shot powers |
| Volleyball | Set up and finisher | Readable spikes and blocks |
| Basketball | Ankle breakers and dunks | Counters on defense |
| Racket or table sports | Trick shots | Ball clarity |
| Career story | Becoming a star | Missions between matches |

## Build order

1. The base sport with no powers. It must already be fun (`roblox-soccer`, `roblox-volleyball`, `roblox-basketball`).
2. One movement ability and one ball ability.
3. A counter for each.
4. The awakening meter.
5. Four styles with different roles, then a way to unlock them.
6. Ranked play and seasons.

## The key system

Abilities as data, validated in one place. The server owns cooldowns and the meter, and an ability is a function that changes movement or the ball only when its rules are met.

```luau
-- ServerScriptService/Styles.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

type Ability = {
	cooldown: number,
	cost: number,
	needsBall: boolean,
	run: (player: Player, root: BasePart, ball: BasePart) -> (),
}

local ball = workspace:WaitForChild("Ball") :: BasePart
local remote = Instance.new("RemoteEvent")
remote.Name = "Style"
remote.Parent = ReplicatedStorage

local REACH = 7

local function curveShot(_player: Player, root: BasePart, target: BasePart)
	local forward = root.CFrame.LookVector
	local side = root.CFrame.RightVector
	target:SetNetworkOwner(nil)
	target.AssemblyLinearVelocity = forward * 95 + side * 35 + Vector3.new(0, 12, 0)
	task.spawn(function()
		for _ = 1, 10 do
			task.wait(0.06)
			if target:GetAttribute("Touched") then
				return
			end
			target.AssemblyLinearVelocity -= side * 7
		end
	end)
end

local function burst(player: Player, root: BasePart, _ball: BasePart)
	-- The owner client moves its own character, so ask it to dash.
	remote:FireClient(player, "Dash", root.CFrame.LookVector)
end

local ABILITIES: { [string]: Ability } = {
	Burst = { cooldown = 6, cost = 0, needsBall = false, run = burst },
	Crescent = { cooldown = 14, cost = 0, needsBall = true, run = curveShot },
	Zenith = { cooldown = 2, cost = 100, needsBall = true, run = curveShot },
}

local readyAt: { [Player]: { [string]: number } } = {}
local meter: { [Player]: number } = {}

local function setMeter(player: Player, value: number)
	meter[player] = math.clamp(value, 0, 100)
	player:SetAttribute("Meter", meter[player])
end

local function owns(player: Player, name: string): boolean
	local list = player:GetAttribute("Loadout")
	return typeof(list) == "string" and table.find(string.split(list, ","), name) ~= nil
end

remote.OnServerEvent:Connect(function(player: Player, name: unknown)
	if typeof(name) ~= "string" then
		return
	end
	local ability = ABILITIES[name]
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not ability or not root or not root:IsA("BasePart") or not owns(player, name) then
		return
	end
	local now = os.clock()
	local times = readyAt[player] or {}
	readyAt[player] = times
	if now < (times[name] or 0) or (meter[player] or 0) < ability.cost then
		return
	end
	if ability.needsBall and (root.Position - ball.Position).Magnitude > REACH then
		return
	end
	times[name] = now + ability.cooldown
	setMeter(player, (meter[player] or 0) - ability.cost)
	ball:SetAttribute("Touched", false)
	if ability.needsBall then
		ball:SetAttribute("Caster", player.UserId)
	end
	remote:FireAllClients("Cast", player, name)
	ability.run(player, root, ball)
end)

ball.Touched:Connect(function(part)
	local model = part:FindFirstAncestorOfClass("Model")
	local player = model and Players:GetPlayerFromCharacter(model)
	if player and player.UserId ~= ball:GetAttribute("Caster") then
		ball:SetAttribute("Touched", true)
	end
end)

local award = Instance.new("BindableEvent")
award.Name = "Award" -- your match code fires this for passes, saves and steals
award.Parent = script
award.Event:Connect(function(player: Player, amount: number)
	setMeter(player, (meter[player] or 0) + amount)
end)

Players.PlayerRemoving:Connect(function(player)
	readyAt[player] = nil
	meter[player] = nil
end)
```

Set the `Loadout` attribute from saved data on the server, such as `"Burst,Crescent"`. The curve stops when anyone other than the caster touches the ball. The sample assumes the ball is loose, so release it from any dribble hold before casting.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Movement ability cooldown | 5 to 8 s |
| Ball ability cooldown | 12 to 20 s |
| Awakening | About once or twice per player per match |
| Wind up on big moves | 0.3 to 0.6 s, visible to all |
| Launch styles | 4 to 6, all reasonable |
| First new style | Within 3 matches |

## Map and interface

- Ability buttons with cooldown sweeps near the action button.
- Each style has one color and one silhouette effect.
- Short cut-ins only, never covering the ball.
- A practice court with every style free to try.

## Money

These games mostly sell spin skips, extra style slots, cosmetics for awakenings and goals, emotes and sounds, private servers and coin boosts. `references/games.md` lists real prices. Random style spins that cost Robux must show their odds, and a pity rule helps (`roblox-paid-random-items`). Never let a paid style be the only one that wins ranked.

## Common mistakes

- Powers so long that the sport disappears.
- No counterplay, so matches decide on rarity.
- Unreadable effects with ten auras at once.
- Balancing by rarity instead of role.
- Borrowed anime names and hairstyles.

## Test before launch

- Fire abilities without owning them, without the ball and during cooldown.
- Change style during a match.
- Every ability against every counter.
- Full server awakenings on a phone.
- Play one match with only the free style and see if you can matter.

## Related skills

`roblox-abilities`, `roblox-soccer`, `roblox-volleyball`, `roblox-basketball`, `roblox-vfx`, `roblox-paid-random-items`

## Official docs

- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
