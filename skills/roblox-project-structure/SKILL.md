---
name: roblox-project-structure
description: Decide where scripts, modules, remotes and assets go in a Roblox place, and which script type to use. Use when starting a project, organizing the Explorer, or debugging code that never runs.
license: MIT
metadata:
  category: foundations
---

# Project structure

## Containers

| Container | Seen by clients | Put here |
| --- | --- | --- |
| `ServerScriptService` | No | Server scripts and server-only modules |
| `ServerStorage` | No | Maps, templates and tools the server clones |
| `ReplicatedStorage` | Yes | Shared modules, remotes, client assets |
| `ReplicatedFirst` | Yes, first | Loading screen only |
| `StarterPlayer.StarterPlayerScripts` | Yes | Client scripts that live for the whole session |
| `StarterPlayer.StarterCharacterScripts` | Yes | Scripts copied into each new character |
| `StarterGui` | Yes | ScreenGuis, copied to `PlayerGui` |
| `Workspace` | Yes | The 3D world |

Anything a client can see can be copied by an exploiter, including ModuleScript source. Keep drop rates, admin lists and secrets in server containers.

## Script types

- `Script` with `RunContext = Server` (or Legacy in a server container) runs on the server.
- `LocalScript` runs on the client, only in client containers or the character.
- `Script` with `RunContext = Client` runs on the client anywhere it replicates, including `ReplicatedStorage`.
- `ModuleScript` runs only when required, once per side. The server and each client hold separate copies, so a table changed on one is not changed on the other.

## A layout that scales

```text
ServerScriptService/
  Main.server          one entry script
  Services/            DataService, ShopService, CombatService
ReplicatedStorage/
  Shared/              Config, Types, Util
  Remotes/             RemoteEvents and RemoteFunctions
  Assets/              models and effects the client clones
StarterPlayer/StarterPlayerScripts/
  Main.client          one entry script
  Controllers/         HudController, InputController
```

One entry script per side makes startup order explicit. Dozens of independent scripts race each other.

## It doesn't run

1. Is it in a container where that script type runs?
2. Is `Enabled` true, and is the ModuleScript actually required?
3. Is it stuck on `WaitForChild`? Look for an "Infinite yield possible" warning.
4. Did an earlier line error? Read Output from the top.
5. In a playtest, are you looking at the server or the client?

## Related skills

`roblox-module-architecture`, `roblox-rojo-toolchain`

## Official docs

- [Script types and locations](https://create.roblox.com/docs/scripting/locations)
- [Data model](https://create.roblox.com/docs/projects/data-model)
- [Services](https://create.roblox.com/docs/scripting/services)
