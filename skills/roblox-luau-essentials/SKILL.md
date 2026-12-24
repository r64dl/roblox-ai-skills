---
name: roblox-luau-essentials
description: Write correct, modern Luau and avoid habits from standard Lua, Python or JavaScript. Use when writing, fixing or explaining any Luau script.
license: MIT
metadata:
  category: foundations
---

# Luau essentials

## Syntax worth using

```luau
local coins = 10
coins += 5 -- compound assignment
local label = `You have {coins} coins` -- string interpolation
local rank = if coins > 100 then "Rich" else "New" -- if expression

for index, name in { "Sword", "Bow" } do -- generalized iteration, no pairs needed
	if name == "Bow" then
		continue
	end
	print(index, name, label, rank)
end
```

## Facts that prevent bugs

- Arrays start at 1. `#t` is only reliable for arrays without gaps.
- Only `nil` and `false` are falsy. `0` and `""` are truthy.
- `a and b or c` gives `c` when `b` is falsy. Use an if expression.
- `~=` is not-equal. There is no `!=`.
- Tables are passed by reference. `table.clone` is shallow, so nested tables stay shared.
- Setting a key to `nil` removes it. In arrays use `table.remove`, which shifts the rest, or swap with the last item and pop when order is irrelevant.
- Removing items while iterating forward skips elements. Loop backwards: `for i = #list, 1, -1 do`.
- `math.random` works, but `Random.new()` gives an independent, seedable generator.
- `string.split(s, ",")` splits literally. `string.find`, `match` and `gsub` use Lua patterns, not regex. Escape magic characters with `%`.
- Numbers are 64-bit floats. Integers are exact up to 2^53.
- A `local function` can call itself. `local f = function` cannot see `f` inside its body.

## Useful library calls

| Need | Call |
| --- | --- |
| Clamp, round, interpolate | `math.clamp`, `math.round`, `math.lerp` |
| Search an array | `table.find(list, value)` |
| Preallocate | `table.create(count, value)` |
| Make read-only | `table.freeze(t)` (shallow) |
| Real type of a Roblox value | `typeof(value)`; `type` only says `userdata` or `vector` |
| Wall-clock time | `os.time()` in UTC seconds, `DateTime.now()` for formatting |
| Measure elapsed time | `os.clock()` |

## Errors

`pcall` returns `false, message` on failure. Use `xpcall` with `debug.traceback` when the stack matters.

```luau
local function risky(): number
	error("nope")
end

local ok, result = xpcall(risky, debug.traceback)
if not ok then
	warn(result)
end
```

Do not swallow errors. A `pcall` with an ignored result hides the bug you will be asked to find next week.

## Related skills

`roblox-luau-types`, `roblox-task-scheduling`

## Official docs

- [Luau](https://create.roblox.com/docs/luau)
- [Tables](https://create.roblox.com/docs/luau/tables)
- [Control structures](https://create.roblox.com/docs/luau/control-structures)
- [Strings](https://create.roblox.com/docs/luau/strings)
