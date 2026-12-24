---
name: roblox-attributes-tags
description: Drive behavior from tags and attributes using CollectionService so one script controls many objects. Use when scripts are duplicated inside models, or for configurable and designer-friendly objects.
license: MIT
metadata:
  category: foundations
---

# Attributes tags

Tag the objects, put settings in attributes, and write one script that handles every tagged object, including ones added later or streamed in.

```luau
local CollectionService = game:GetService("CollectionService")
local TAG = "KillBrick"
local active: { [Instance]: RBXScriptConnection } = {}

local function setup(instance: Instance)
	if not instance:IsA("BasePart") then
		warn(`{instance:GetFullName()} is tagged {TAG} but is not a part`)
		return
	end
	local damage = instance:GetAttribute("Damage") or 100
	active[instance] = instance.Touched:Connect(function(hit)
		local character = hit.Parent
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if humanoid then
			humanoid:TakeDamage(damage)
		end
	end)
end

local function teardown(instance: Instance)
	if active[instance] then
		active[instance]:Disconnect()
		active[instance] = nil
	end
end

CollectionService:GetInstanceAddedSignal(TAG):Connect(setup)
CollectionService:GetInstanceRemovedSignal(TAG):Connect(teardown)
for _, instance in CollectionService:GetTagged(TAG) do
	task.spawn(setup, instance)
end
```

## Attributes

- They hold simple values: strings, booleans, numbers, vectors, colors, `UDim2`, `CFrame`, `EnumItem` and similar. They cannot hold tables.
- Set by the server, they replicate to clients. Set by a client, they stay local.
- React with `instance:GetAttributeChangedSignal("Name")`.
- They suit public values such as health bars and levels. Exploiters can read them, so do not store hidden answers there.
- Prefer them to `ValueBase` objects such as `IntValue`. The exception is `leaderstats`, which needs value objects.
- Names allow letters, numbers, `_`, `-`, `.` and `/`, up to 100 characters, and cannot start with `RBX`.

## Related skills

`roblox-module-architecture`, `roblox-streaming`

## Official docs

- [Properties and attributes](https://create.roblox.com/docs/scripting/attributes)
- [CollectionService](https://create.roblox.com/docs/reference/engine/classes/CollectionService)
