---
name: roblox-luau-types
description: Add Luau type annotations, generics and strict mode so mistakes surface before playtesting. Use when typing modules, fixing type errors, or setting up --!strict.
license: MIT
metadata:
  category: foundations
---

# Luau types

## Modes

`--!strict` checks everything, `--!nonstrict` checks only what is clear, and `--!nocheck` turns checking off. Put the directive on the first line. Use strict in new modules.

## Patterns

```luau
--!strict
export type Rarity = "Common" | "Rare" | "Legendary"

export type Item = {
	id: string,
	rarity: Rarity,
	stack: number?, -- optional
}

local function firstWhere<T>(list: { T }, test: (T) -> boolean): T?
	for _, value in list do
		if test(value) then
			return value
		end
	end
	return nil
end

local items: { Item } = { { id = "sword", rarity = "Common" } }
local rare = firstWhere(items, function(item)
	return item.rarity == "Rare"
end)

if rare then -- narrowing removes the nil
	print(rare.id)
end
```

- `{ T }` is an array and `{ [string]: number }` is a dictionary.
- Use string unions instead of free strings for states and rarities.
- `export type` makes a type usable from another module as `Module.Item`.
- `typeof(value)` in a type position reuses an inferred type.
- `value :: Type` is a cast. It performs no check at runtime.

## Data from outside is `unknown`

Types vanish at runtime. A remote handler annotated `amount: number` still receives whatever the client sends. Annotate it `unknown` and narrow it:

```luau
--!strict
local function parseAmount(value: unknown): number?
	if typeof(value) ~= "number" then
		return nil
	end
	if value ~= value or value < 1 or value > 100 then
		return nil
	end
	return math.floor(value)
end

print(parseAmount(5))
```

## Common errors

- *Value of type 'X?' could be nil*: check it, or use `assert(value, "why it must exist")`.
- *Key not found in Instance*: `WaitForChild` returns `Instance`. Cast to the class you know: `folder:WaitForChild("Buy") :: RemoteEvent`.
- Do not silence a whole file with `any`. Cast at the one place that needs it.

## Related skills

`roblox-luau-essentials`, `roblox-oop-patterns`

## Official docs

- [Type checking](https://create.roblox.com/docs/luau/type-checking)
