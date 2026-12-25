# Morph roleplay: deeper design

## Three ways to morph

| Method | Good for | Cost |
| --- | --- | --- |
| Costume welded on the avatar | Props, mascots, robots | Walks like a person |
| `HumanoidDescription` applied by the server | Humanlike outfits | Limited to avatar parts |
| A whole custom character rig | Animals, giants, snakes | You supply animation, camera height and hit size |

Start with the first. Move to custom rigs only for forms that must walk on four legs or fly, and test them alone before adding them to the catalog.

## Catalog data

```luau
export type Morph = {
	id: string,
	name: string,
	family: string,
	unlock: "free" | "found" | "earned" | "pass",
	scale: number,
	emotes: { string },
}

local MORPHS: { Morph } = {
	{ id = "MossGolem", name = "Moss Golem", family = "Wild", unlock = "free", scale = 1.6, emotes = { "Stomp", "Sprout" } },
	{ id = "TeapotKnight", name = "Teapot Knight", family = "Kitchen", unlock = "free", scale = 1, emotes = { "Pour", "Salute" } },
	{ id = "LanternMoth", name = "Lantern Moth", family = "Wild", unlock = "found", scale = 0.8, emotes = { "Flutter" } },
}

local function inFamily(family: string): { Morph }
	local result: { Morph } = {}
	for _, morph in MORPHS do
		if morph.family == family then
			table.insert(result, morph)
		end
	end
	return result
end

return { inFamily = inFamily }
```

## Designing forms people want

- Start from a silhouette. It should be recognisable as a black shape.
- Give each form one motion nobody else has, such as a lid that rattles when you jump.
- Make families of four to six, so groups can form.
- Include small and silly forms. Not everyone wants to be a giant.
- Let players pick two colors. It multiplies your catalog for almost no work.

## Emotes and actions

Play animations through the `Animator`, started by the player's own client on their own character so they replicate. For costumes with moving pieces, animate `Motor6D` joints inside the costume with client tweens, and send only the action name through a rate limited remote. Actions that touch others, such as carry, ride or hug, need the other player to accept, and either side can end them.

## Hunting for morphs

Hidden forms give a solo player something to do. Mix easy finds behind a corner, jumping routes, two player pressure plates and one long riddle. Show a counter per area. Move nothing after launch without telling players, since they share locations.

## Factions

If two sides exist, decide whether they fight. Without fighting, give each side a base and a shared project. With fighting, keep it in marked zones, give spawn protection and let pure roleplayers opt out with one toggle. Large forms should not get large health for free.

## Performance and physics

Costumes multiply by player count. Aim for under 20 parts or a single skinned mesh per form, share textures and switch off shadows on tiny pieces. Keep the templates in `ServerStorage` and clone on demand. Mass, collision and touch are switched off in the sample so a costume cannot push anyone.

## Places that invite acting

A form needs somewhere to be itself. Give a teapot knight a long table and a throne, a moss golem a ruin it can stomp through, and a moth a set of glowing lamps high up. Add props that change when used, such as a bell that any form can ring, and a stage with a spotlight that follows whoever stands on it. Two players who did not plan anything should find a reason to stop and perform. Quiet corners matter too, because many roleplayers build long stories away from the busy hub.

## Devices and accessibility

The catalog needs large tiles and search by family. Gamepad players move with the selection highlight. Offer a camera zoom that fits giant forms, a setting to mute form sounds and a setting to hide other players' particle effects.

## Testing a new form

Before a costume joins the catalog, walk it through every door, sit in every seat and climb every stair it can reach. Check the camera when the form is taller than the ceiling. Stand it beside the smallest form and make sure the small one can still be seen and clicked. Play each sound ten times in a row, since a clever noise becomes tiring quickly. Then watch two testers who have never seen it: if they laugh, pose or name it, keep it. If they swap away within a few seconds, change the outline or the motion, because more detail rarely fixes a dull shape. Keep a list of which forms players pick least and improve those before adding more.

## First three updates

1. Fix clipping, add color choices and a favorite row.
2. A new family with its own area and hidden member.
3. A seasonal hunt with forms that return each year.

## Checklist

- [ ] Every free form is fun on its own.
- [ ] Every swap can be undone.
- [ ] No form blocks another player's path for long.
- [ ] All meshes, sounds and names are yours or licensed.
