---
name: roblox-raycasting
description: Detect what is in front, under or around something using raycasts, shapecasts and overlap queries. Use for hit detection, ground checks, line of sight, placement, interaction or hitboxes.
license: MIT
metadata:
  category: world
---

# Raycasting

| Question | Call |
| --- | --- |
| What does this line hit? | `workspace:Raycast(origin, direction, params)` |
| What does a moving ball or box hit? | `workspace:Spherecast`, `Blockcast`, `Shapecast` |
| What is inside this area now? | `GetPartBoundsInBox`, `GetPartBoundsInRadius`, `GetPartsInPart` |

```luau
local function groundBelow(character: Model, distance: number): RaycastResult?
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { character }
	return workspace:Raycast(character:GetPivot().Position, Vector3.new(0, -distance, 0), params)
end

local function humanoidsIn(cframe: CFrame, size: Vector3, ignore: Instance): { Humanoid }
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { ignore }
	local seen: { [Humanoid]: boolean } = {}
	local found = {}
	for _, part in workspace:GetPartBoundsInBox(cframe, size, params) do
		local model = part:FindFirstAncestorOfClass("Model")
		local humanoid = model and model:FindFirstChildOfClass("Humanoid")
		if humanoid and not seen[humanoid] then -- a body has many parts, count it once
			seen[humanoid] = true
			table.insert(found, humanoid)
		end
	end
	return found
end

print(groundBelow, humanoidsIn)
```

## Facts

- The second argument is a direction **with length**, not an end point. Use `target - origin`.
- A ray starting inside a part does not hit that part. Shapecasts also ignore parts they already overlap at the start.
- Results are `nil` on a miss. Check before reading `.Instance`.
- `CanQuery = false` hides a part from queries. It only applies when `CanCollide` is false.
- Accessories are hit too, so walk up to the character model rather than using `hit.Parent`.
- Create `RaycastParams` once and reuse it when casting every frame.
- A client can only hit what has streamed in.

## See your rays

Draw a thin anchored neon part from origin to hit for 1 second while debugging. Most ray bugs are obvious once visible.

## Related skills

`roblox-guns-hitscan`, `roblox-melee-combat`, `roblox-collision-groups`

## Official docs

- [Raycasting](https://create.roblox.com/docs/workspace/raycasting)
- [Collisions](https://create.roblox.com/docs/workspace/collisions)
