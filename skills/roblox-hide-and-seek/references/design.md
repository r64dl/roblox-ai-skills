# Hide and seek and prop hunt: deeper design

## Map recipe

Build in layers: a large shape that gives direction, furniture that creates shadows, then clutter that matches the prop list.

```luau
export type PropDef = { name: string, size: "small" | "medium" | "large", health: number, copies: number }

local KITCHEN: { PropDef } = {
	{ name = "Mug", size = "small", health = 40, copies = 14 },
	{ name = "Stool", size = "medium", health = 70, copies = 8 },
	{ name = "Fridge", size = "large", health = 120, copies = 3 },
}

return KITCHEN
```

`health` supports a prop hunt variant where seekers must hit a disguise several times: small props are harder to see and easier to catch. `copies` is how many decoys sit on the map. Place them at odd angles so a slightly crooked hider does not look wrong.

Playtest every map by asking where players actually hid. Delete the spot that was never found and add two where nobody went.

## Paint to blend variant

Players color body parts to match the wall. Keep it simple on phones: tap a surface to pick its color, then tap a body part.

```luau
local PARTS = { Head = true, UpperTorso = true, LowerTorso = true, LeftUpperArm = true, RightUpperArm = true }

local function paint(character: Model, partName: unknown, color: unknown)
	if typeof(partName) ~= "string" or not PARTS[partName] or typeof(color) ~= "Color3" then
		return
	end
	local part = character:FindFirstChild(partName)
	if part and part:IsA("BasePart") then
		part.Color = color
	end
end

return paint
```

Hide clothing and accessories for this mode, or paint will not show. Free-form drawing on a body or wall needs moderation, since players can draw anything; limiting paint to whole-part fills avoids most of that.

## Keeping hiders busy

- A whistle button that pays coins when a seeker is near.
- Moving spots during the round for players who dare.
- Small objectives, such as ringing a bell, that pay more the riskier they are.
- Hot and cold hints for the seeker only after a long dry spell.

## The end reveal

When time runs out, hold everyone still and fly a camera to each surviving hider for two seconds, with their name and how close the seeker came. Store that distance during the round: a survival where the seeker stood three studs away is the story players retell. Offer a small award for the closest call and the boldest open spot. The reveal also teaches new players where to hide, so never skip it for survivors.

## Making new hiders succeed

Give first-time players a longer hide phase, highlight two or three good spots faintly for them alone, and suggest a prop that has many copies nearby. Do not mark those spots for the seeker. Let a new player be a hider for their first round, so they learn the map before being asked to search it.

## Seeker comfort

Give the seeker a count of hiders left, a short sprint and, late in the round, a sound ping. Start a seeker with a helper when the server is large. Never let one player be seeker twice in a row unless they ask.

## Roles and rotation

Keep a queue: players who have not sought for the longest go first. If a seeker leaves, promote the next one and add time.

## Progression

Coins for surviving and finding, a collection of taunts and prop skins, badges for unusual spots, and per-map boards for longest survival.

## Server size and social play

Eight to sixteen is ideal. Private servers suit friend groups who want long hide times. Keep friends from being split unless teams are random by design, and remember that voice or chat will reveal spots, which is part of the fun.

## Performance

- Disguises should be a few simple parts.
- Decoy props are anchored, without scripts.
- Spectator cameras run on the client.
- Use streaming carefully: a seeker must see a hider that is close, so keep play spaces compact.

## Touch, gamepad and access

Seekers tag with one button aimed at the screen center. Hiders need rotate, lock in place and taunt. A lock button stops accidental thumbstick wiggles. Do not rely only on color matching for objectives, and show taunt sounds as on-screen arrows.

## First three updates

1. Fix broken spots and clipping props.
2. A new map with its own prop family.
3. A second mode, such as infection or paint.

## Checklist

- [ ] Every prop sits correctly on flat ground.
- [ ] No tag passes through walls.
- [ ] Hiders have something to do while waiting.
- [ ] A round cannot stall when someone leaves.
- [ ] Any player drawing or text can be reported.
