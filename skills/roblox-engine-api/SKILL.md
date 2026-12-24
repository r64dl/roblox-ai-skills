---
name: roblox-engine-api
description: Look up any Roblox engine class, property, method, event, datatype, enum, library or global with its exact name and signature. Use before writing code against an API you are not certain about.
license: MIT
metadata:
  category: foundations
---

# Engine api

An offline index of the whole engine API: member names, types, parameters, defaults, return types, security level and deprecation. It has no explanations, so open the linked docs page when behaviour matters.

## Look something up

Do not read the files whole. Search them:

```bash
cd <this skill folder>
python3 scripts/find_api.py TweenService            # one class, datatype, enum or library
python3 scripts/find_api.py Humanoid.MoveTo         # one member, inherited members included
python3 scripts/find_api.py --search raycast        # every name containing a word
```

Without Python, use grep:

```bash
grep -n -A60 "^## TweenService$" references/classes-*.md
grep -n -i "raycast" references/*.md
```

## Files

| File | Contents |
| --- | --- |
| `references/index.md` | Every name, listed under the file that holds it |
| `references/classes-01.md` and on | Classes in alphabetical order |
| `references/datatypes.md` | `CFrame`, `Vector3`, `UDim2`, `RaycastParams` and the rest, with constructors and operators |
| `references/enums.md` | Every enum item and its value |
| `references/libraries.md` | `task`, `table`, `string`, `math`, `buffer`, `vector` and more |
| `references/globals.md` | `require`, `typeof`, `game`, `workspace` and more |
| `references/services.md` | Every service |
| `references/deprecated.md` | Everything not to use in new code |

## Read the entries correctly

- A class lists only its own members. If a member is missing, follow **Inherits** upwards: `Part` > `FormFactorPart` > `BasePart` > `PVInstance` > `Instance` > `Object`.
- `[yields]`: the call pauses the thread. Wrap network calls in `pcall`.
- `[read-only]`: you cannot assign it.
- `[Plugin only]`: works in Studio plugins and the command bar, not in a game.
- `[RobloxScript only]`, `[RobloxEngine only]`, `[not scriptable]`: never usable from your scripts. Do not suggest them.
- `[deprecated]`: find the replacement on the docs page.
- `[not replicated]`: changes do not travel between server and client.
- A class marked **not creatable** cannot be made with `Instance.new`.

## Rules

1. If a name is not in the index, assume it does not exist. Do not invent it. It may also be newer than the index, so check the docs.
2. The Studio version at the top of each file says how fresh the data is.
3. Prefer the `Async` version of a method when both exist.

## Related skills

`roblox-start-here`, `roblox-studio-mcp`

## Official docs

- [Roblox Engine classes](https://create.roblox.com/docs/reference/engine/classes)
- [Roblox Engine API reference](https://create.roblox.com/docs/reference/engine/overview)
