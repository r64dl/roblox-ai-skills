---
name: roblox-pets
description: Build pets that follow, hatch from eggs, level up and give bonuses, without lagging the server. Use for pet simulators, companions or mounts.
license: MIT
metadata:
  category: systems
---

# Pets

Do not simulate pets on the server. The server replicates which pets are equipped. Each client moves the models.

```luau
-- Client: all equipped pets follow their owners in formation
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local petModels = ReplicatedStorage:WaitForChild("Pets")
local folder = Instance.new("Folder")
folder.Name = "ClientPets"
folder.Parent = workspace

type Pet = { model: Model, cframe: CFrame }
local active: { [Player]: { Pet } } = {}

local function rebuild(player: Player)
	for _, pet in active[player] or {} do
		pet.model:Destroy()
	end
	active[player] = {}
	local equipped = player:GetAttribute("EquippedPets") -- for example "Cat,Dog,Cat"
	if typeof(equipped) ~= "string" then
		return
	end
	for name in string.gmatch(equipped, "[^,]+") do
		local template = petModels:FindFirstChild(name)
		if template and template:IsA("Model") then
			local model = template:Clone()
			model.Parent = folder
			table.insert(active[player], { model = model, cframe = CFrame.new() })
		end
	end
end

local function track(player: Player)
	player:GetAttributeChangedSignal("EquippedPets"):Connect(function()
		rebuild(player)
	end)
	rebuild(player)
end

Players.PlayerAdded:Connect(track)
Players.PlayerRemoving:Connect(function(player)
	for _, pet in active[player] or {} do
		pet.model:Destroy()
	end
	active[player] = nil
end)
for _, player in Players:GetPlayers() do
	track(player)
end

RunService.PreRender:Connect(function(dt)
	local alpha = 1 - math.exp(-8 * dt)
	for player, pets in active do
		local character = player.Character
		if character then
			local base = character:GetPivot()
			for index, pet in pets do
				local column = (index - 1) % 3 - 1
				local row = (index - 1) // 3
				local hop = math.abs(math.sin(os.clock() * 8 + index)) * 0.6
				local goal = base * CFrame.new(column * 4, hop - 1, 5 + row * 4)
				pet.cframe = pet.cframe:Lerp(goal, alpha)
				pet.model:PivotTo(pet.cframe)
			end
		end
	end
end)
```

Pet parts must be anchored with collisions, touch and query off. Hide other players' pets when far away, and offer a setting to hide them completely.

## Systems

- **Hatching**: the server rolls, removes the cost and saves. The client then plays the egg animation with the known result.
- **Paid eggs** must show odds and follow the paid random item rules. See `roblox-paid-random-items`.
- **Bonuses**: add pet multipliers together rather than multiplying them, or numbers explode.
- **Upgrades**: merging duplicates gives a use for common pets.
- **Storage**: save `{ uid, id, level }` per pet, with a capacity limit.
- **Auto-delete** and multi-equip ("equip best") become essential after 50 hatches.

## Related skills

`roblox-loot-tables`, `roblox-inventory`, `roblox-paid-random-items`, `roblox-simulator`

## Official docs

- [Paid random items policy guidelines](https://create.roblox.com/docs/production/monetization/paid-random-items)
- [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService)
