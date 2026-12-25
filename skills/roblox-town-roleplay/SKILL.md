---
name: roblox-town-roleplay
description: Build a town or family roleplay game with claimable houses, door permissions, jobs, vehicles, outfits, props, filtered name signs and moderation. Use for city life, family, daycare and dollhouse roleplay.
license: MIT
metadata:
  category: games-roleplay
---

# Town and family roleplay

There is no win. Players bring the story and the game supplies the stage: a home, a job, a car, a costume and things to do with friends. The best towns make a story possible within seconds and keep others from spoiling it.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Props, houses, safety and events are in `references/design.md`.

## Core loop

1. Arrive and choose who to be today.
2. Claim a house and make it yours.
3. Pick up props and vehicles.
4. Meet others: family, shop, school, hospital.
5. Join a town event.
6. Change the story whenever you like.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Open city life | Freedom and friends | Variety of places and props |
| Family and baby care | Looking after each other | Consent and care items |
| House building | Designing a dream home | Placement tools |
| Realistic cars and town | Driving and services | Vehicles and emergency jobs |
| Dollhouse stories | Moving people and objects | Simple, direct touch |

## Build order

1. One street with three enterable buildings.
2. Outfits and roles in a fast menu (`roblox-avatar-appearance`).
3. House claiming with door rules.
4. Twenty props that do something.
5. Vehicles (`roblox-vehicles`).
6. Block, report and personal space options before opening to the public (`roblox-moderation-bans`).

## The key system

A house has one owner who decides who enters. The server keeps the list, moves uninvited players out and filters the house sign for each viewer.

```luau
-- ServerScriptService/Houses.server.luau
-- workspace.Houses holds models with a part "Area" (covers the inside), "Outside", and "Door".
-- Each Door has a ProximityPrompt. Each Area is invisible and has CanCollide off.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TextService = game:GetService("TextService")

type House = { model: Model, owner: Player?, guests: { [Player]: boolean }, open: boolean }

local remote = Instance.new("RemoteEvent")
remote.Name = "House"
remote.Parent = ReplicatedStorage

local houses: { [Model]: House } = {}
local lastSign: { [Player]: number } = {}

local function allowed(house: House, player: Player): boolean
	return house.open or house.owner == nil or house.owner == player or house.guests[player] == true
end

local function houseOf(player: Player): House?
	for _, house in houses do
		if house.owner == player then
			return house
		end
	end
	return nil
end

local function free(house: House)
	house.owner, house.open = nil, false
	table.clear(house.guests)
	house.model:SetAttribute("OwnerId", nil)
	remote:FireAllClients("Sign", house.model, "")
end

local function claim(player: Player, house: House)
	if house.owner or houseOf(player) then
		return
	end
	house.owner = player
	house.model:SetAttribute("OwnerId", player.UserId)
end

local function setSign(player: Player, house: House, raw: string)
	local now = os.clock()
	if now - (lastSign[player] or -10) < 5 or #raw > 40 then
		return
	end
	lastSign[player] = now
	local ok, result = pcall(function()
		return TextService:FilterStringAsync(raw, player.UserId)
	end)
	if not ok or house.owner ~= player then
		return -- never show unfiltered text
	end
	for _, viewer in Players:GetPlayers() do
		local good, text = pcall(function()
			return result:GetNonChatStringForUserAsync(viewer.UserId)
		end)
		if good and house.owner == player then
			remote:FireClient(viewer, "Sign", house.model, text)
		end
	end
end

for _, model in workspace:WaitForChild("Houses"):GetChildren() do
	local door = model:FindFirstChild("Door")
	local prompt = door and door:FindFirstChildOfClass("ProximityPrompt")
	if model:IsA("Model") and prompt then
		local house: House = { model = model, owner = nil, guests = {}, open = false }
		houses[model] = house
		prompt.Triggered:Connect(function(player)
			claim(player, house)
		end)
	end
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	local house = houseOf(player)
	if not house then
		return
	end
	if action == "Guest" and typeof(value) == "Instance" and value:IsA("Player") then
		house.guests[value] = if house.guests[value] then false else true
	elseif action == "Open" and typeof(value) == "boolean" then
		house.open = value
	elseif action == "Sign" and typeof(value) == "string" then
		setSign(player, house, value)
	elseif action == "Leave" then
		free(house)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	lastSign[player] = nil
	for _, house in houses do
		house.guests[player] = nil
		if house.owner == player then
			free(house)
		end
	end
end)

while true do
	task.wait(0.5)
	for model, house in houses do
		local area = model:FindFirstChild("Area")
		local outside = model:FindFirstChild("Outside")
		if not area or not area:IsA("BasePart") or not outside or not outside:IsA("BasePart") then
			continue
		end
		for _, player in Players:GetPlayers() do
			local character = player.Character
			local root = character and character:FindFirstChild("HumanoidRootPart")
			if not character or not root or not root:IsA("BasePart") or allowed(house, player) then
				continue
			end
			local offset = area.CFrame:PointToObjectSpace(root.Position)
			local half = area.Size / 2
			if math.abs(offset.X) < half.X and math.abs(offset.Y) < half.Y and math.abs(offset.Z) < half.Z then
				character:PivotTo(outside.CFrame + Vector3.new(0, 3, 0))
			end
		end
	end
end
```

Players who join later do not see signs set earlier. Store the filter result and send it to newcomers, or call `setSign` again. A seated intruder stays welded to the seat, so unseat them before moving them.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Time from join to first prop | Under 30 seconds |
| Houses | At least 1 per 2 players |
| Server size | 16 to 30 |
| Town event | Every 10 to 15 minutes, optional |
| Sign length | 40 characters |

## Map and interface

- Homes, school, shops, hospital and a park within a short walk.
- One menu for outfit, props, house and vehicle, with large pictures.
- Keep the screen mostly empty.

## Money

Games of this type mostly sell premium houses and vehicles, theme packs, VIP, land, baby or family extras and music. `references/games.md` lists real prices. Never sell tools whose main use is to disturb others.

## Common mistakes

- Props that fling or trap other players.
- Too few houses, so latecomers have no story.
- Admin style powers for sale with no limits.
- Unfiltered signs, names or music choices.

## Test before launch

- Claim two houses at once.
- Leave while a guest is inside.
- Type unwanted words on the sign with a test account.
- Play on a phone with 30 players.

## Related skills

`roblox-text-filtering`, `roblox-moderation-bans`, `roblox-chat`, `roblox-vehicles`, `roblox-building`, `roblox-content-policy`

## Official docs

- [Text filtering](https://create.roblox.com/docs/ui/text-filtering)
- [TextService](https://create.roblox.com/docs/reference/engine/classes/TextService)
- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
