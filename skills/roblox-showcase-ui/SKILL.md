---
name: roblox-showcase-ui
description: Build premium character, unit or skin selection screens with a 3D stage, a card grid, rarity, upgrade tiers and one clear buy button. Use for shops, rosters, lockers and gacha collections.
license: MIT
metadata:
  category: art
---

# Showcase UI

The item is the star. The interface is a dark frame that points to it and to **one** button.

## Layout for a wide screen

| Zone | Place | Share of the screen | Content |
| --- | --- | --- | --- |
| Stage | Left and center | 60% width | Live 3D character on a podium, arrows on both sides |
| Identity | Top left, over the stage | 20% width | Rarity, name, one or two lines of story |
| Action panel | Bottom, under the stage | 58% width, 25% height | Ability, upgrade tiers, price, main button |
| Roster | Right | 38% width, full height | Title, progress, currency, scrolling card grid |

Reading order: character, name, ability, price, button. Leave the middle of the stage free of panels.

On phones held sideways, keep the same zones with 2 card columns. In portrait, put the stage on top (45%), the action panel under it, and the roster in a drawer.

## Style that looks expensive

- **Near-black panels** `#0E0C0B` at 85 to 95% opacity, so the scene shows faintly.
- **One metal accent**, such as gold `#D9A441`. Thin 1 to 2 pixel borders, titles, scroll bar, price.
- **Solid bright fill only on the main button** and the selected tier. Outlines for everything else.
- Warm white text `#F6EBD8`, not pure white. Second text at 65%.
- A serif such as `Merriweather` for mystery and luxury, a heavy sans for action games. One family, three sizes.
- Corner radius 10 to 14 outside, less inside. Gaps of 12, padding of 16.
- Stage lighting in the same accent color, with spotlights, a pedestal or a themed backdrop. The stage and the UI must look like one design.

## Card states

Every card needs all of these. Show them with more than color alone:

| State | Look |
| --- | --- |
| Owned | Full color, no lock |
| Locked | Dimmed 40%, lock badge, price |
| Selected | Thick bright border, lighter card, slightly larger |
| Equipped | Check badge and the word "Equipped" |
| Cannot afford | Price in muted red, button shows how much is missing |
| New | Small dot |

Rarity is a 3-pixel line under the portrait plus the word on the detail view. Portraits share one crop: eyes at 40% of the height, the same light and the same background, or the grid looks messy.

## Action panel

- One line for limits: `3 uses per match · recharges in 40 s`.
- Ability name, then one sentence with a **number** in it.
- Tier buttons 1 to 5. Current filled, next outlined in green, later ones locked.
- "Next:" line that shows exactly what changes.
- Price directly above the button. The button says the action: `Unlock`, `Equip`, `Upgrade`.
- Never hide the price, and never use a fake countdown.

## Code for the roster

```luau
--!strict
local TweenService = game:GetService("TweenService")

export type Entry = { id: string, name: string, price: number, rarity: string, image: string, owned: boolean }

local PANEL, GOLD, TEXT = Color3.fromRGB(14, 12, 11), Color3.fromRGB(217, 164, 65), Color3.fromRGB(246, 235, 216)
local RARITY: { [string]: Color3 } = {
	Rare = Color3.fromRGB(84, 140, 230),
	Legendary = Color3.fromRGB(235, 180, 70),
	Mythic = Color3.fromRGB(214, 62, 72),
}

local function add(className: string, parent: Instance, props: { [string]: any }): any
	local new = Instance.new(className) :: any
	for key, value in props do
		new[key] = value
	end
	new.Parent = parent
	return new
end

local function comma(value: number): string
	local text = tostring(math.floor(value))
	local count
	repeat
		text, count = string.gsub(text, "^(-?%d+)(%d%d%d)", "%1,%2")
	until count == 0
	return text
end

local function label(parent: Instance, text: string, size: number, color: Color3, order: number): TextLabel
	return add("TextLabel", parent, {
		Text = text, TextSize = size, TextColor3 = color, LayoutOrder = order,
		FontFace = Font.fromEnum(Enum.Font.Merriweather),
		BackgroundTransparency = 1, TextXAlignment = Enum.TextXAlignment.Left,
		TextTruncate = Enum.TextTruncate.AtEnd, Size = UDim2.new(1, 0, 0, size + 6),
	})
end

-- Builds the grid and returns a function that selects a card by id.
local function roster(parent: GuiObject, entries: { Entry }, onSelect: (Entry) -> ()): (string) -> ()
	local grid: ScrollingFrame = add("ScrollingFrame", parent, {
		Name = "Roster", Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, BorderSizePixel = 0,
		CanvasSize = UDim2.new(), AutomaticCanvasSize = Enum.AutomaticSize.Y,
		ScrollBarThickness = 6, ScrollBarImageColor3 = GOLD,
	})
	add("UIPadding", grid, { PaddingLeft = UDim.new(0, 6), PaddingRight = UDim.new(0, 14), PaddingTop = UDim.new(0, 6), PaddingBottom = UDim.new(0, 6) })
	local layout = add("UIGridLayout", grid, {
		CellPadding = UDim2.fromOffset(12, 12), CellSize = UDim2.new(1 / 3, -8, 0, 210), SortOrder = Enum.SortOrder.LayoutOrder,
	})
	-- fewer columns when the panel is narrow
	local function resize()
		local columns = math.clamp(grid.AbsoluteSize.X // 150, 2, 4)
		local width = (grid.AbsoluteSize.X - 20 - 12 * (columns - 1)) / columns
		layout.CellSize = UDim2.fromOffset(math.floor(width), math.floor(width + 58))
	end
	grid:GetPropertyChangedSignal("AbsoluteSize"):Connect(resize)

	local strokes: { [string]: UIStroke } = {}
	local function select(id: string)
		for key, stroke in strokes do
			local chosen = key == id
			TweenService:Create(stroke, TweenInfo.new(0.12), {
				Color = if chosen then Color3.fromRGB(255, 232, 150) else Color3.fromRGB(70, 62, 54),
				Thickness = if chosen then 3 else 1,
			}):Play()
		end
	end

	for order, entry in entries do
		local card: TextButton = add("TextButton", grid, {
			Name = entry.id, Text = "", AutoButtonColor = false, LayoutOrder = order, BackgroundColor3 = PANEL,
		})
		add("UICorner", card, { CornerRadius = UDim.new(0, 10) })
		strokes[entry.id] = add("UIStroke", card, { ApplyStrokeMode = Enum.ApplyStrokeMode.Border, Color = Color3.fromRGB(70, 62, 54), Thickness = 1 })
		add("UIPadding", card, { PaddingLeft = UDim.new(0, 8), PaddingRight = UDim.new(0, 8), PaddingTop = UDim.new(0, 8), PaddingBottom = UDim.new(0, 6) })
		add("UIListLayout", card, { SortOrder = Enum.SortOrder.LayoutOrder, Padding = UDim.new(0, 2) })

		local portrait: ImageLabel = add("ImageLabel", card, {
			Image = entry.image, LayoutOrder = 1, Size = UDim2.new(1, 0, 1, -58), BackgroundColor3 = Color3.fromRGB(32, 28, 26),
			BorderSizePixel = 0, ScaleType = Enum.ScaleType.Crop,
			ImageColor3 = if entry.owned then Color3.new(1, 1, 1) else Color3.fromRGB(150, 150, 150),
		})
		add("Frame", portrait, {
			Name = "Rarity", BorderSizePixel = 0, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1),
			Size = UDim2.new(1, 0, 0, 3), BackgroundColor3 = RARITY[entry.rarity] or TEXT,
		})
		label(card, entry.name, 16, TEXT, 2)
		label(card, if entry.owned then "Owned" else comma(entry.price), 14, GOLD, 3)
		card.Activated:Connect(function()
			select(entry.id)
			onSelect(entry)
		end)
	end
	resize()
	return select
end

return roster
```

Prices in this list are only for display. The server looks up the price and the balance itself when someone buys.

## 3D stage

Use the real world with a scripted camera instead of a `ViewportFrame` when you can: you get real light, shadows and particles. Move the character off center with the camera, so that it stands in the middle of the free area and not behind the roster. Idle animation, slow turn on drag, and swap with a 0.2-second fade or a puff of light.

## Motion

Panels slide in 20 to 30 pixels over 0.2 seconds, 0.05 seconds apart. Changing the selection updates the stage at once, and text fades in 0.1 seconds. The main button answers a press within one frame.

## Rights

Use your own characters. Names and pictures from anime, films or other games need a licence, even when many other games use them, and can get a game removed.

## Check

- Cover the text. Do you still know what is selected, what is locked and which button matters?
- Are the longest name and the largest price fully visible on a small phone?
- Can it be used with a gamepad, and with touch targets of 44 pixels or more?
- Is anything important under the Roblox menu button at the top left?

## Related skills

`roblox-ui-design`, `roblox-ui-layout`, `roblox-shop`, `roblox-cross-platform`

## Official docs

- [Viewport frames](https://create.roblox.com/docs/ui/viewport-frames)
- [List and flex layouts](https://create.roblox.com/docs/ui/list-flex-layouts)
- [Grid and table layouts](https://create.roblox.com/docs/ui/grid-table-layouts)
- [Intellectual property for avatar items](https://create.roblox.com/docs/marketplace/intellectual-property)
