---
name: roblox-tycoon
description: Build tycoons with plots, buy buttons, droppers, income, rebirths and saved progress. Use for factory, base-building or business games.
license: MIT
metadata:
  category: genres
---

# Tycoon

## Data-driven buttons

Each button model has attributes `Id`, `Price`, `Requires` (another Id) and `Unlocks` (the name of a model stored in the template).

```luau
local ServerStorage = game:GetService("ServerStorage")
local Players = game:GetService("Players")

type Profile = { cash: number, bought: { [string]: boolean } }
local profiles: { [Player]: Profile } = {}
local INCOME: { [string]: number } = { Dropper1 = 2, Dropper2 = 6 }

local function setupPlot(plot: Model, owner: Player)
	local profile = profiles[owner]
	local template = ServerStorage.TycoonTemplate
	local buttons = plot:FindFirstChild("Buttons") :: Folder

	local function place(name: string)
		local source = template:FindFirstChild(name)
		if source and source:IsA("Model") then
			local clone = source:Clone()
			-- template items are stored relative to the template's own pivot
			clone:PivotTo(plot:GetPivot() * template:GetPivot():ToObjectSpace(source:GetPivot()))
			clone.Parent = plot
		end
	end

	local function refresh()
		for _, button in buttons:GetChildren() do
			local id, requires = button:GetAttribute("Id"), button:GetAttribute("Requires")
			local visible = not profile.bought[id] and (requires == nil or profile.bought[requires])
			button:SetAttribute("Available", visible) -- clients show or hide it
		end
	end

	for _, button in buttons:GetChildren() do
		local pad = button:FindFirstChild("Pad") :: BasePart
		pad.Touched:Connect(function(hit)
			if hit.Parent ~= owner.Character or not button:GetAttribute("Available") then
				return
			end
			local id, price = button:GetAttribute("Id"), button:GetAttribute("Price")
			if profile.bought[id] or profile.cash < price then
				return
			end
			profile.cash -= price
			profile.bought[id] = true
			place(button:GetAttribute("Unlocks"))
			refresh()
		end)
		if profile.bought[button:GetAttribute("Id")] then
			place(button:GetAttribute("Unlocks")) -- rebuild saved progress
		end
	end
	refresh()
end

task.spawn(function()
	while true do
		task.wait(1)
		for player, profile in profiles do
			local perSecond = 0
			for id in profile.bought do
				perSecond += INCOME[id] or 0
			end
			profile.cash += perSecond
			player:SetAttribute("Cash", profile.cash)
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	profiles[player] = nil
end)
print(setupPlot)
```

Income comes from numbers, not from physical drops reaching a collector. Dropped blocks are only decoration made on clients. That removes lag and exploits.

## Plots

Assign a free plot on join and release and clear it on leave. Send the player there, and show their name on the gate. Server size must not exceed plot count.

## Pacing

| Purchase | Time to afford |
| --- | --- |
| 1 to 3 | 5 to 15 seconds |
| 4 to 10 | 20 to 60 seconds |
| Middle | 2 to 5 minutes |
| Late | 10 to 20 minutes |

Always have one affordable thing and one exciting visible goal. Multiply both cost and income by about 1.15 to 1.3 each step, with costs slightly faster.

## Long term

Rebirth for a permanent multiplier and new content, offline income with a cap, decorations, visiting other plots, and co-op bases.

## Go deeper

Forty real games with numbers and links are in `references/games.md`. For one exact style, open: `roblox-shop-tycoon`, `roblox-theme-park-tycoon`, `roblox-factory-automation`, `roblox-vehicle-collection-tycoon`, `roblox-steal-collect`, `roblox-launch-throw`.

## Related skills

`roblox-economy-balance`, `roblox-player-data`, `roblox-placement-system`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Rewarded Video Playbook: Tycoons](https://create.roblox.com/docs/production/promotion/rewarded-video-playbooks/tycoon)
