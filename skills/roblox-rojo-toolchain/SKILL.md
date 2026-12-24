---
name: roblox-rojo-toolchain
description: Set up professional Roblox development with Rojo, Git, Wally, Rokit, linting, formatting and automated publishing. Use for editing in VS Code, version control or team workflows.
license: MIT
metadata:
  category: tools
---

# Rojo toolchain

## Do you need it?

Alone and learning: Studio is enough. Its Script Sync feature can mirror scripts to files. With Git, several programmers or automation: use Rojo for code while maps stay in Studio (partially managed). Fully managed projects suit experienced teams.

## Set up

```toml
# rokit.toml: pin the versions for everyone. Check for current releases
[tools]
rojo = "rojo-rbx/rojo@7.8.1"
wally = "upliftgames/wally@0.3.2"
selene = "Kampfkarren/selene@0.33.0"
stylua = "JohnnyMorganz/StyLua@2.7.0"
```

Then `rokit install`, `rojo plugin install`, and `rojo serve`, and press Connect in the Studio plugin.

```json
{
  "name": "my-game",
  "tree": {
    "$className": "DataModel",
    "ReplicatedStorage": {
      "Shared": { "$path": "src/shared" },
      "Packages": { "$path": "Packages" }
    },
    "ServerScriptService": { "Server": { "$path": "src/server" } },
    "StarterPlayer": {
      "StarterPlayerScripts": { "Client": { "$path": "src/client" } }
    }
  }
}
```

## File names

| File | Becomes |
| --- | --- |
| `Name.luau` | ModuleScript |
| `Name.server.luau` | Script |
| `Name.client.luau` | LocalScript |
| `init.luau` in a folder | The folder becomes that ModuleScript |
| `Name.model.json`, `.rbxm`, `.rbxmx` | Instances |

## Habits

- Never edit synced scripts in Studio. The files win.
- `.gitignore`: `Packages/`, `*.rbxlx.lock`, `*.rbxl.lock`, `sourcemap.json`, `.env`.
- Luau Language Server in the editor gives types and completion with `rojo sourcemap`.
- Small commits and pull requests. Binary `.rbxl` files cannot be merged, so one person edits each at a time.

## Automated checks

On each pull request: `selene src`, `stylua --check src`, and `rojo build -o game.rbxl`. On the main branch, publish to a **test** place through Open Cloud with a key kept in the repository secrets. Publishing to the live place should need a person's approval.

## Related skills

`roblox-project-structure`, `roblox-open-cloud`, `roblox-studio-mcp`

## Official docs

- [Rojo](https://create.roblox.com/docs/projects/rojo)
- [Compare file-based workflows](https://create.roblox.com/docs/projects/file-based-workflows)
- [Third-party tools](https://create.roblox.com/docs/projects/external-tools)
- [Usage guide for place publishing](https://create.roblox.com/docs/cloud/guides/usage-place-publishing)
