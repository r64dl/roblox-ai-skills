---
name: roblox-testing
description: Test Roblox games with playtest modes, multi-client sessions, unit tests and a pre-release checklist. Use before publishing, after a risky change, or when asked to write tests.
license: MIT
metadata:
  category: tools
---

# Testing

## What to use when

| Risk | Test |
| --- | --- |
| Pure logic: damage math, loot odds, level curves | Unit test on a ModuleScript |
| Two players interacting | Server and Clients mode, with 2 or more clients |
| Lag-sensitive features | Network simulator with 150 to 250 ms added |
| UI on phones and TVs | Device simulator, then a real phone |
| Gamepad | Controller emulator |
| Saving | Join, change, leave, rejoin. Also stop the server while playing |
| Purchases | Studio test purchases do not charge Robux |

## Make logic testable

Keep rules in modules that take values and return values. Pass time and randomness in as arguments.

```luau
local Leveling = {}

function Leveling.xpForLevel(level: number): number
	return math.floor(100 * level ^ 1.5)
end

local function test(name: string, passed: boolean)
	if passed then
		print("PASS", name)
	else
		warn("FAIL", name)
	end
end

test("level 1 costs 100", Leveling.xpForLevel(1) == 100)
test("cost always rises", Leveling.xpForLevel(11) > Leveling.xpForLevel(10))
```

For larger suites use Jest-Lua or the older TestEZ, whichever the project has.

## Before every release

- [ ] New player with no data reaches the fun in under a minute
- [ ] Returning player with old data loads without errors
- [ ] Die, reset, and leave in the middle of every main action
- [ ] Spam-click every button, and fire each remote quickly
- [ ] Two players use the same object at the same moment
- [ ] Buy each product, including when the inventory is full
- [ ] Phone: nothing sits under the thumbstick, the jump button or the notch
- [ ] No red errors in Output on client or server
- [ ] Memory is steady after 20 minutes

## Related skills

`roblox-debugging`, `roblox-publishing`

## Official docs

- [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes)
- [Device Simulator](https://create.roblox.com/docs/studio/device-simulator)
- [Network Simulator](https://create.roblox.com/docs/studio/network-simulator)
- [Controller Emulator](https://create.roblox.com/docs/studio/controller-emulator)
