---
name: roblox-oop-patterns
description: Build classes, state machines, custom signals and component patterns in Luau. Use when modelling enemies, weapons, vehicles or any object with its own state and lifetime.
license: MIT
metadata:
  category: foundations
---

# Oop patterns

## Typed class

```luau
--!strict
local Door = {}
Door.__index = Door

type Fields = { model: Model, isOpen: boolean }
export type Door = typeof(setmetatable({} :: Fields, Door))

function Door.new(model: Model): Door
	return setmetatable({ model = model, isOpen = false }, Door)
end

function Door.toggle(self: Door)
	self.isOpen = not self.isOpen
	self.model:SetAttribute("Open", self.isOpen)
end

function Door.destroy(self: Door)
	self.model:Destroy()
end

return Door
```

Call it as `door:toggle()`. Give every class that connects events or creates instances a `destroy` method.

## Choose the shape

- **One of it** (shop, data): a plain module with functions. No class needed.
- **Many with behavior**: a class, or tagged instances with one handler.
- **Variants of a thing** (30 swords): one class plus a data table per variant. Do not create a subclass per sword.
- **Mixed abilities**: composition. An enemy has a `Health`, a `Mover` and an `Attack`. Deep inheritance chains break when a flying shopkeeper appears.

## State machine

```luau
local state = "Idle"
local transitions: { [string]: { [string]: boolean } } = {
	Idle = { Chase = true },
	Chase = { Attack = true, Idle = true },
	Attack = { Chase = true, Idle = true },
}
local onEnter: { [string]: () -> () } = {
	Chase = function()
		print("start running")
	end,
}

local function setState(nextState: string): boolean
	if not transitions[state][nextState] then
		return false
	end
	state = nextState
	local enter = onEnter[nextState]
	if enter then
		enter()
	end
	return true
end

print(setState("Chase"), setState("Chase"))
```

Reach for one as soon as you have two booleans that must not both be true, such as `isReloading` and `isShooting`.

## Related skills

`roblox-luau-types`, `roblox-events-cleanup`, `roblox-enemy-ai`

## Official docs

- [Metatables](https://create.roblox.com/docs/luau/metatables)
- [Reuse code](https://create.roblox.com/docs/scripting/module)
