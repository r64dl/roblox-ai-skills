---
name: roblox-debugging
description: Find the cause of Roblox script errors, silent failures and multiplayer-only bugs. Use when something errors, does nothing, or works in Studio but not in the live game.
license: MIT
metadata:
  category: tools
---

# Debugging

## Method

1. **Reproduce** it and write down the exact steps.
2. **Read the first error** in Output, not the last. Later ones are often fallout. The blue text shows script and line.
3. **Pick the side.** Toggle Client and Server during a playtest. Is the state wrong on the server, or only on one client?
4. **Bisect.** Put a breakpoint or print halfway along the path and see whether the value is still right.
5. **Fix the cause**, then repeat the original steps. Remove the debug prints.

## Error messages

| Message | Usually means |
| --- | --- |
| attempt to index nil with 'X' | The thing before `.X` does not exist yet or was never found |
| X is not a valid member of Y | Typo, wrong parent, or not replicated yet. Use `WaitForChild` on the client |
| Infinite yield possible on ...:WaitForChild | Wrong name, never created, or out of streaming range |
| attempt to call a nil value | Misspelled function, or defined below where it is used |
| Script timeout: exhausted allowed execution time | A loop without a yield |
| Requested module experienced an error while loading | Open that module. The real error is above this line |
| Module code did not return exactly one value | Missing `return` at the end |

## Works in Studio, fails live

- API access: Studio needs "Enable Studio Access to API Services" for data stores. Live servers do not.
- Timing: real clients join with latency, so a missing `WaitForChild` shows up. Use the network simulator.
- Animations and audio must be owned by, or shared with, the game's owner. Group games need group-owned assets.
- The place was saved but not published, or old servers are still running the old version.
- Streaming removed the instance on that client.

Read live errors with F9 (Developer Console), or in the Error Report on Creator Hub.

## Do not

- Wrap the failing line in `pcall` to hide it.
- Add `task.wait(1)` until it works. Wait for the actual condition.
- Change several things at once.

## Related skills

`roblox-testing`, `roblox-client-server`, `roblox-studio-mcp`

## Official docs

- [Debugging](https://create.roblox.com/docs/studio/debugging)
- [Developer Console](https://create.roblox.com/docs/studio/developer-console)
- [Output](https://create.roblox.com/docs/studio/output)
