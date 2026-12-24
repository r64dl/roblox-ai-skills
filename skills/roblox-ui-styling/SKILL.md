---
name: roblox-ui-styling
description: Style UI with StyleSheets, tokens, themes and selectors instead of setting properties one by one. Use for design systems, light and dark themes, or restyling many screens at once.
license: MIT
metadata:
  category: ui
---

# Ui styling

StyleSheets work like CSS. A `StyleRule` has a `Selector` and properties. Tokens are attributes on a sheet, and rules refer to them as `"$TokenName"`. A `StyleLink` applies one sheet to a ScreenGui.

```luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local function sheet(name: string, tokens: { [string]: any }): StyleSheet
	local new = Instance.new("StyleSheet")
	new.Name = name
	for key, value in tokens do
		new:SetAttribute(key, value)
	end
	new.Parent = ReplicatedStorage
	return new
end

local function rule(parent: Instance, selector: string, properties: { [string]: any }): StyleRule
	local new = Instance.new("StyleRule")
	new.Selector = selector
	new:SetProperties(properties)
	new.Parent = parent
	return new
end

local theme = sheet("DarkTheme", {
	Surface = Color3.fromRGB(28, 30, 38),
	Accent = Color3.fromRGB(88, 166, 255),
	AccentHover = Color3.fromRGB(120, 186, 255),
	Text = Color3.fromRGB(240, 240, 245),
	Radius = UDim.new(0, 10),
})

local design = sheet("Design", {})
local derive = Instance.new("StyleDerive")
derive.StyleSheet = theme
derive.Parent = design

rule(design, "TextLabel, TextButton", { TextColor3 = "$Text", TextSize = 18 })
rule(design, ".Panel", { BackgroundColor3 = "$Surface" })
rule(design, ".Panel::UICorner", { CornerRadius = "$Radius" })
rule(design, ".Primary", { BackgroundColor3 = "$Accent" })
rule(design, ".Primary:Hover", { BackgroundColor3 = "$AccentHover" })

local function applyTo(gui: ScreenGui)
	local link = Instance.new("StyleLink")
	link.StyleSheet = design
	link.Parent = gui
end

print(applyTo)
```

## Selectors

| Selector | Matches |
| --- | --- |
| `TextButton` | A class |
| `.Primary` | A CollectionService tag |
| `#CloseButton` | An instance name |
| `:Hover`, `:Press` | Interaction state |
| `::UICorner` | A modifier object created for you |
| `Frame > TextLabel` | Direct children |

- A property set directly on an instance beats the sheet. Clear local overrides if a rule seems ignored.
- Switch themes by pointing the `StyleDerive` at another theme sheet with the same token names.
- Name tokens by purpose (`Surface`, `Danger`), not by color.
- Style queries can react to screen size and input type. See the docs.
- Animate with tweens as usual. Sheets set the resting state.

## Related skills

`roblox-ui-layout`, `roblox-ui-design`

## Official docs

- [UI styling](https://create.roblox.com/docs/ui/styling)
- [CSS Comparisons](https://create.roblox.com/docs/ui/styling/css-comparisons)
- [Style Editor](https://create.roblox.com/docs/ui/styling/editor)
