---
name: roblox-server-authority
description: Set up and write code for Roblox's server authority model with prediction, rollback and BindToSimulation. Use for competitive shooters, racing, sports or fighting games that need cheat-resistant movement.
license: MIT
metadata:
  category: physics
---

# Server authority

The server simulates the real game. Clients send only inputs, predict the result at once, and roll back and replay when the server disagrees.

## Is it right for this game?

Good for shooters, racing, sports and combat, where speed and fly hacks ruin play. Usually unnecessary for tycoons, simulators and social games. Retrofitting an existing game means moving movement and combat code into the simulation, so choose early. Check the docs for its current status and limits before committing.

## Setup

Set `Workspace.AuthorityMode` to `Server` in Studio. That also turns on next-generation replication, the Input Action System for player scripts, deferred signals, fixed simulation and streaming.

## Core pattern

The same module runs on both sides:

```luau
-- ReplicatedStorage/Simulation (ModuleScript), required by a server and a client script
local RunService = game:GetService("RunService")
local Players = game:GetService("Players")
local Simulation = {}

function Simulation.start()
	RunService:BindToSimulation(function(deltaTime: number)
		for _, player in Players:GetPlayers() do
			local character = player.Character
			local context = player:FindFirstChild("PlayContext", true)
			local sprint = context and context:FindFirstChild("Sprint") :: InputAction?
			local humanoid = character and character:FindFirstChildOfClass("Humanoid")
			if sprint and humanoid then
				humanoid.WalkSpeed = if sprint:GetState() then 24 else 16
			end
		end
	end)
end

return Simulation
```

## Rules

- Inputs that affect play come from `InputAction` objects placed under the `Player`, not from `UserInputService`.
- Store synced state in attributes of predicted instances, and write them only inside the bound function. Only the first 64 attributes sync, and names and string values are limited to 50 characters.
- Inside it, use only members marked with simulation access. `Destroy` is not allowed. Set an attribute and remove the instance later, outside the simulation.
- Use `time()` for timing. `os.clock()` and `tick()` do not rewind.
- The function can run several times for one frame. Never play sounds, fire remotes or give rewards inside it.
- Play effects from `RenderStepped` by watching state, and be ready to cancel an effect that was mispredicted.
- Client network ownership is not available, and `Tool` is not fully supported. Weld models and track them with attributes.
- Smooth corrections by hiding the simulated part and letting a visual copy follow it.

Clients never report results, but they still choose inputs. Clamp and sanity-check directions and rates.

## Related skills

`roblox-input`, `roblox-network-ownership`, `roblox-anti-cheat`

## Official docs

- [Server authority model](https://create.roblox.com/docs/projects/server-authority)
- [Server authority techniques](https://create.roblox.com/docs/projects/server-authority/techniques)
- [Input Action System](https://create.roblox.com/docs/input/input-action-system)
