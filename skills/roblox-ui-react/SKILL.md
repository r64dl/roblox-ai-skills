---
name: roblox-ui-react
description: Build UI declaratively with React for Luau, covering components, state, effects and structure. Use when a project uses React or Roact, or when UI state is getting hard to manage by hand.
license: MIT
metadata:
  category: ui
---

# Ui react

Use it when screens depend on lots of changing state. For one or two static menus, plain instances are simpler. Install React and ReactRoblox through Wally. If the project uses Roact, Fusion or Vide, stay with that.

```luau
--!nocheck
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")
local React = require(ReplicatedStorage.Packages.React)
local ReactRoblox = require(ReplicatedStorage.Packages.ReactRoblox)
local e = React.createElement

local function useAttribute(instance, name, default)
	local value, setValue = React.useState(instance:GetAttribute(name))
	React.useEffect(function()
		setValue(instance:GetAttribute(name))
		local connection = instance:GetAttributeChangedSignal(name):Connect(function()
			setValue(instance:GetAttribute(name))
		end)
		return function()
			connection:Disconnect()
		end
	end, { instance, name })
	return if value == nil then default else value
end

local function CoinLabel()
	local coins = useAttribute(Players.LocalPlayer, "Coins", 0)
	return e("TextLabel", {
		Size = UDim2.fromOffset(160, 40),
		Text = `{coins} coins`,
	}, {
		Corner = e("UICorner", { CornerRadius = UDim.new(0, 8) }),
	})
end

local container = Instance.new("ScreenGui")
container.ResetOnSpawn = false
container.Parent = Players.LocalPlayer.PlayerGui
ReactRoblox.createRoot(container):render(e(CoinLabel))
```

## Rules

- Hooks run at the top of a component, never inside an `if` or a loop.
- Every effect that connects something returns a cleanup function.
- Do not change state tables in place. Clone, edit, then set.
- Give list children stable keys, such as the item id. The key also becomes the instance name.
- Events use `[React.Event.Activated]`, and property changes use `[React.Change.AbsoluteSize]`.
- Fast-changing values (a health bar, a drag) belong in `React.useBinding`, which updates without a re-render.
- Split into small presentational components that take props, and a few containers that read game state.
- Do not edit instances React owns from other scripts. The next render undoes it.

## Related skills

`roblox-ui-layout`, `roblox-ui-styling`, `roblox-rojo-toolchain`

## Official docs

- [User interface](https://create.roblox.com/docs/ui)
- [Reuse code](https://create.roblox.com/docs/scripting/module)
