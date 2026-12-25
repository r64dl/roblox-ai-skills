# Pet hatching and collecting: deeper design

## Data

```luau
export type PetDef = {
	id: string,
	name: string,
	rarity: string,
	multiplier: number,
	world: number,
}

export type OwnedPet = {
	def: string,
	level: number,
	variant: string?,
	locked: boolean,
}

local VARIANT: { [string]: number } = { Golden = 2, Rainbow = 4 }

local function power(def: PetDef, pet: OwnedPet): number
	local variant = if pet.variant then VARIANT[pet.variant] or 1 else 1
	return def.multiplier * variant * (1 + 0.05 * (pet.level - 1))
end

return power
```

Save the definition id and what differs, never copied stats, so balance changes reach old pets.

## Fusing

```luau
type Held = { def: string, variant: string?, locked: boolean }

local function fuse(pets: { [string]: Held }, ids: { string }, need: number): boolean
	if #ids ~= need then
		return false
	end
	local seen: { [string]: boolean } = {}
	local first = pets[ids[1]]
	for _, id in ids do
		local pet = pets[id]
		if not pet or seen[id] or pet.locked or pet.variant or pet.def ~= first.def then
			return false
		end
		seen[id] = true
	end
	for index = 2, #ids do
		pets[ids[index]] = nil
	end
	first.variant = "Golden"
	return true
end

return fuse
```

The duplicate check matters: without it, one id sent five times makes a golden pet from a single copy. Also remove fused pets from the equipped set.

## Following the player

Pets are decoration and a number. Keep the number on the server and the movement on each client: place pets at offsets behind the owner and ease toward them each frame, with a small hop while walking. Anchored, non colliding parts need no physics. Give each species its own idle motion.

## Designing pets people want

Start with a clear silhouette, big eyes and one defining feature. Within a world, rarer pets should differ in shape, size and behavior, not only glow. Invent your own creatures. Names and looks from games, films or toys belong to their owners.

## Progression

Coins buy eggs, pets raise coins, worlds raise egg prices. Keep the multiplier from growing faster than prices, or old worlds become instant and new ones trivial. An index with rewards per completed page gives common pets a use. Rebirth can reset coins and worlds while keeping pets.

## Hatch ceremony

The hatch is the moment players repeat thousands of times, so it needs to be short and still feel good. Shake the egg, crack it, show the pet with its name and rarity, and let a tap skip ahead. Scale sound and light with rarity, and reserve a full screen moment for the top tier. Start the animation only after the server has answered. When several eggs open at once, show them side by side and highlight the best.

After the reveal, say what changed: the new multiplier if this pet were equipped, and whether it completes an index page. A player who has to open a menu to learn whether the hatch was good will soon stop caring.

## Attachment

Numbers get pets equipped, but character keeps them. Let players name a favorite only if the name is passed through text filtering, give pets small reactions when the owner stops or wins, and keep a first pet useful through leveling so that it need not be thrown away. A display area at spawn where players set out favorites gives rarity an audience and gives common pets a home.

## Content plan

- Launch: three worlds, three eggs, 18 pets, fusing and index.
- Each update: one world or one limited egg with posted odds.
- Raising variant: hunger is better as a bonus than a penalty, so returning players are never scolded.

## Server size and social play

Eight to fifteen players shows off teams without crowding. Shared breakables that pay everyone nearby encourage grouping. A rare hatch announcement is enough social noise. Trading needs a two step confirm, a review screen and logs, and some players may not be allowed to trade paid items.

## Performance

- Build pets from one or two meshes and draw only the equipped ones.
- Hide or simplify other players' pets past a distance, with a setting.
- Virtualize the inventory list so 500 pets do not create 500 frames.

## Controls

Big equip best and hatch buttons, one tap to open the egg panel when near. On gamepad, make the grid selectable and put lock and delete on separate buttons.

## Accessibility

Let players turn off hatch flashes and hide other pets. Label rarity in words.

## First three updates

1. Week 1: pacing fixes where players stall.
2. Week 3: world four.
3. Week 6: a season egg and, if stable, trading (`roblox-trading`).

## Checklist

- [ ] Odds shown match server weights.
- [ ] Each pet has a unique id.
- [ ] Locked pets cannot be fused or deleted.
- [ ] Every world has a pet worth wanting.
