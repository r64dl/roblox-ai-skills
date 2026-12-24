---
name: roblox-network-ownership
description: Control which machine simulates physics to stop jitter, rubber-banding and physics exploits. Use for vehicles, thrown objects, balls, NPC movement or parts that stutter near players.
license: MIT
metadata:
  category: physics
---

# Network ownership

Each unanchored assembly is simulated by one machine. By default Roblox gives nearby assemblies to a player's client. That feels smooth for the owner, and lets that owner cheat with the object.

## Choose the owner

| Object | Owner | Why |
| --- | --- | --- |
| Player's own vehicle | The driver | Instant response |
| Shared ball, puck, payload | Server (`nil`) | Fairness, no fights |
| NPCs | Server (`nil`) | No stutter as players come near |
| Projectile that matters | Server, with client-side visuals | Trust |
| Decorative debris | Leave automatic, or make it on the client | Cheap |

```luau
local function giveToServer(model: Model)
	for _, item in model:GetDescendants() do
		if item:IsA("BasePart") and item:CanSetNetworkOwnership() then
			item:SetNetworkOwner(nil)
		end
	end
end

print(giveToServer)
```

- Call it on the server, after the assembly is unanchored and in Workspace. Anchored parts, or parts welded to one, raise an error, which is why the check is there.
- One call on any part covers its whole assembly.
- To return to normal, call `SetNetworkOwnershipAuto()`.

## Security

An owner can teleport or fling what they own, and can report touches that never happened. So check speed and distance on the server for anything that scores or damages, and never pay out from `Touched` alone. Competitive games should consider server authority.

## Jitter checklist

1. Is ownership flipping between two nearby players? Set it explicitly.
2. Is a script setting `CFrame` on a part physics also moves? Pick one method.
3. Is the server moving an object that a client owns?
4. Are the parts very light and hitting heavy ones? Bring the masses closer.

## Related skills

`roblox-physics-constraints`, `roblox-server-authority`, `roblox-anti-cheat`

## Official docs

- [Network ownership](https://create.roblox.com/docs/physics/network-ownership)
- [Network ownership, movement validation, and physics](https://create.roblox.com/docs/scripting/security/network-ownership)
