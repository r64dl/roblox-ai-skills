---
name: roblox-inventory
description: Build inventories, hotbars, equipment, stacking and item definitions stored safely in player data. Use for backpacks, loot, equipment slots or items with unique stats.
license: MIT
metadata:
  category: systems
---

# Inventory

## Data model

Separate the **definition** (shared, in code) from the **owned item** (small, saved).

```luau
--!strict
export type Definition = { name: string, maxStack: number, rarity: string, kind: string }
export type Stack = { id: string, count: number, uid: string?, level: number? }
export type Inventory = { capacity: number, slots: { Stack } }

local Definitions: { [string]: Definition } = {
	Wood = { name = "Wood", maxStack = 99, rarity = "Common", kind = "Material" },
	Sword = { name = "Iron Sword", maxStack = 1, rarity = "Rare", kind = "Weapon" },
}

local Inventory = {}

function Inventory.count(inventory: Inventory, id: string): number
	local total = 0
	for _, stack in inventory.slots do
		if stack.id == id then
			total += stack.count
		end
	end
	return total
end

-- Returns how many did not fit
function Inventory.add(inventory: Inventory, id: string, amount: number): number
	local definition = Definitions[id]
	if not definition or amount < 1 then
		return amount
	end
	for _, stack in inventory.slots do
		if amount <= 0 then
			break
		end
		if stack.id == id and stack.count < definition.maxStack then
			local moved = math.min(amount, definition.maxStack - stack.count)
			stack.count += moved
			amount -= moved
		end
	end
	while amount > 0 and #inventory.slots < inventory.capacity do
		local moved = math.min(amount, definition.maxStack)
		table.insert(inventory.slots, { id = id, count = moved })
		amount -= moved
	end
	return amount
end

-- All or nothing
function Inventory.remove(inventory: Inventory, id: string, amount: number): boolean
	if amount < 1 or Inventory.count(inventory, id) < amount then
		return false
	end
	for index = #inventory.slots, 1, -1 do
		local stack = inventory.slots[index]
		if stack.id == id then
			local taken = math.min(amount, stack.count)
			stack.count -= taken
			amount -= taken
			if stack.count == 0 then
				table.remove(inventory.slots, index)
			end
			if amount == 0 then
				break
			end
		end
	end
	return true
end

return Inventory
```

- Give items with their own stats a `uid` from `HttpService:GenerateGUID(false)`. Refer to them by uid, never by slot number, because slots move.
- Save ids and numbers only. Names, icons and base stats come from the definition, so balance changes reach existing items.
- Never rename or reuse an id that players own. Keep a definition for retired items.

## Sync

Send the whole inventory once on join, then send changes. The client renders and asks: `Equip(uid)`, `Drop(uid, count)`. The server checks ownership and capacity.

## Equipping

On equip, the server clones the `Tool` or model from `ServerStorage`. For fully custom weapons, hide the default bar with `StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.Backpack, false)`.

## Edge cases

Inventory full when a purchase arrives (use an overflow mailbox), dropping the equipped item, dying in the middle of a trade, and two devices on one account.

## Related skills

`roblox-player-data`, `roblox-trading`, `roblox-shop`, `roblox-loot-tables`

## Official docs

- [In-game tools](https://create.roblox.com/docs/players/tools)
- [Properties and attributes](https://create.roblox.com/docs/scripting/attributes)
