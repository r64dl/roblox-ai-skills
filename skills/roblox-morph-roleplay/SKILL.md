---
name: roblox-morph-roleplay
description: Build a morph or character roleplay game with a server-checked costume catalog, unlocks, hidden morph hunting, factions and ability-light roleplay. Use for creature, robot, animal or original character roleplay.
license: MIT
metadata:
  category: games-roleplay
---

# Morph and character roleplay

The costume is the game. Players join to become something else, show it to others and make that character act. A great morph game has forms people want, a quick way to switch and places that suit each form.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Rig choices, the catalog and roleplay tools are in `references/design.md`.

Design your own characters. Many listed games are built on web series, cartoons and memes owned by others, and copying them risks removal. Read the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Core loop

1. Spawn in a hub and pick a free form.
2. Explore and find a hidden or earnable form.
3. Become it and try its idle, emote and one action.
4. Gather with others in the same or opposing group.
5. Unlock the next form, color or size.

A first unlock should happen within three minutes.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Faction roleplay | Two sides, big forms | Silhouettes and team color |
| Morph hunt | Finding secrets | Hiding places, a catalog |
| Animal family | Packs, growing up | Movement and idle animation |
| Evolve and battle | A ladder of forms | See `roblox-battlegrounds` |
| Character creator | Making an original | Color and part choices |

## Build order

1. Three very different costumes and one swap pad. Do testers show them to each other?
2. Server catalog and unlock rules.
3. Animations and one sound per form.
4. Hidden morph spots and a catalog screen.
5. Saved unlocks (`roblox-player-data`).
6. Color and size options.

## The key system

This keeps the player's own character for movement and welds a costume over it. The server checks that the form exists and is owned, rate limits swaps and restores the avatar exactly. Each costume is a model in `ServerStorage.Morphs` with a `PrimaryPart` placed where the root part should be and every part welded to it.

```luau
-- ServerScriptService/Morphs.server.luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")
local Players = game:GetService("Players")

local FREE: { [string]: boolean } = { MossGolem = true, TeapotKnight = true }
local templates = ServerStorage:WaitForChild("Morphs")

local remote = Instance.new("RemoteEvent")
remote.Name = "Morph"
remote.Parent = ReplicatedStorage

local unlocked: { [Player]: { [string]: boolean } } = {}
local lastSwap: { [Player]: number } = {}
local hidden: { [Model]: { [Instance]: number } } = {}

local function reveal(character: Model)
	local old = character:FindFirstChild("Costume")
	if old then
		old:Destroy()
	end
	local saved = hidden[character]
	if saved then
		for item, value in saved do
			if item:IsA("BasePart") then
				item.Transparency = value
			elseif item:IsA("Decal") then
				item.Transparency = value
			end
		end
	end
	hidden[character] = nil
end

local function wear(character: Model, template: Model)
	local root = character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return
	end
	reveal(character)
	local saved: { [Instance]: number } = {}
	for _, item in character:GetDescendants() do
		if item:IsA("BasePart") then
			saved[item :: Instance] = item.Transparency
			item.Transparency = 1
		elseif item:IsA("Decal") then
			saved[item :: Instance] = item.Transparency
			item.Transparency = 1
		end
	end
	hidden[character] = saved

	local costume = template:Clone()
	costume.Name = "Costume"
	local base = costume.PrimaryPart
	if not base then
		costume:Destroy()
		reveal(character)
		return
	end
	for _, part in costume:GetDescendants() do
		if part:IsA("BasePart") then
			part.Anchored = false
			part.CanCollide = false
			part.CanTouch = false
			part.Massless = true
		end
	end
	costume:PivotTo(root.CFrame)
	local weld = Instance.new("WeldConstraint")
	weld.Part0 = root
	weld.Part1 = base
	weld.Parent = base
	costume.Parent = character
end

remote.OnServerEvent:Connect(function(player: Player, id: unknown)
	if typeof(id) ~= "string" or os.clock() - (lastSwap[player] or -5) < 2 then
		return
	end
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not character or not humanoid or humanoid.Health <= 0 then
		return
	end
	if id == "" then
		lastSwap[player] = os.clock()
		reveal(character)
		return
	end
	local owned = FREE[id] or (unlocked[player] and unlocked[player][id])
	local template = templates:FindFirstChild(id)
	if not owned or not template or not template:IsA("Model") then
		return
	end
	lastSwap[player] = os.clock()
	wear(character, template)
end)

for _, spot in workspace:WaitForChild("MorphSpots"):GetChildren() do
	local prompt = spot:FindFirstChildWhichIsA("ProximityPrompt", true)
	local id = spot:GetAttribute("Morph")
	if prompt and typeof(id) == "string" then
		prompt.Triggered:Connect(function(player)
			local set = unlocked[player] or {}
			set[id] = true
			unlocked[player] = set
			remote:FireClient(player, "Unlocked", id)
		end)
	end
end

local function watch(player: Player)
	player.CharacterRemoving:Connect(function(character)
		hidden[character] = nil
	end)
end
Players.PlayerAdded:Connect(watch)
for _, player in Players:GetPlayers() do
	watch(player)
end

Players.PlayerRemoving:Connect(function(player)
	unlocked[player], lastSwap[player] = nil, nil
end)
```

Accessories that finish loading after a swap would show through. Apply morphs only after the avatar has loaded, or hide late parts with `DescendantAdded`. Load and save `unlocked` with your data system.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Free forms at launch | 6, very different from each other |
| Total forms | 25 to 40 |
| Swap cooldown | 2 seconds |
| Hidden forms | A third of the catalog |
| Largest size | About 3 times an avatar, fewer doors blocked |
| Server size | 20 to 40 |

## Map and interface

- Give each family of forms a home area.
- Show the catalog as pictures, with dark outlines and a hint for locked forms.
- Keep a clear button to return to your own avatar.
- Widen doors to fit your biggest costume, or stop big forms at the hub edge.

## Money

Listed games sell early access characters, form packs, skipping swap timers, size and color changes, plush props, vehicles and in some cases weapons. Sell forms and looks. Keep strong abilities out of paid forms, and keep a good free set for every faction.

## Common mistakes

- Trusting the client with which form to wear.
- Costume parts with mass or collision, which fling players.
- Forms that only differ in color.
- No emotes or actions, so there is nothing to perform.
- Uploading ripped meshes from another game or show.

## Test before launch

- Request a locked form and a name that does not exist.
- Swap while sitting, falling and dying.
- Return to your avatar and compare every part's look.
- Stand twenty of the largest forms together on a phone.

## Related skills

`roblox-avatar-appearance`, `roblox-characters`, `roblox-animation`, `roblox-ugc-accessories`, `roblox-player-data`, `roblox-content-policy`

## Official docs

- [Characters](https://create.roblox.com/docs/characters)
- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
