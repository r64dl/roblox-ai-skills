# Themed night roleplay: deeper design

## Events as a deck

The director draws events so nights differ. Each has a weight, a minimum group and a comfort level.

```luau
export type NightEvent = { id: string, intensity: number, minPlayers: number, seconds: number }

local EVENTS: { NightEvent } = {
	{ id = "OwlLights", intensity = 1, minPlayers = 1, seconds = 20 },
	{ id = "MissingMarshmallows", intensity = 1, minPlayers = 1, seconds = 60 },
	{ id = "KnockOnCabin", intensity = 2, minPlayers = 2, seconds = 30 },
	{ id = "FogRolls", intensity = 2, minPlayers = 1, seconds = 45 },
	{ id = "TallShadow", intensity = 3, minPlayers = 3, seconds = 25 },
}

local function pick(players: number, maxIntensity: number, last: string, rng: Random): NightEvent?
	local pool: { NightEvent } = {}
	for _, event in EVENTS do
		if players >= event.minPlayers and event.intensity <= maxIntensity and event.id ~= last then
			table.insert(pool, event)
		end
	end
	if #pool == 0 then
		return nil
	end
	return pool[rng:NextInteger(1, #pool)]
end

return { pick = pick }
```

Raise the allowed intensity across a night and drop it before morning. Silence after an event is part of the scare.

## The visitor

One original character with readable habits beats a crowd of monsters. It stands at the edge of the light, moves only between trees, leaves small gifts or takes a pillow. Let players learn what it wants, and give the story a kind ending that they can unlock together. Run it on the server, send its position, and let clients add sound and shimmer.

## Day tasks that matter at night

| Day task | Night effect |
| --- | --- |
| Gather wood | A bigger safe circle |
| Fix the lantern | A light you can carry |
| Cook dinner | Courage returns faster |
| Hang chimes | Warning of the visitor |

## Evening, the quiet center

The evening phase is where this type differs from plain survival. Ring a bell, light the lanterns and give everyone a seat by the fire. A story card can be read by a player or by the narrator, with choices the group votes on, and the chosen ending can change one event later that night. Add shared activities with no score, such as toasting marshmallows or naming the constellations. Players who came only to roleplay should be able to stay here happily, and the night should feel like something that interrupts a good time.

## Roles

Counselors can ring the bell and start a story circle, guides know a path, campers explore. No role may lock, move or command another player. Cap special roles and keep them free.

## Comfort and safety

- Offer a gentle mode on each client: no sudden sounds, a brighter night and no screen effects.
- Never flash the screen rapidly. Caption every important sound.
- Avoid gore, restraint, self harm and anything that frames young characters in danger from adults.
- Sleeping is a seat animation in shared rooms. No private beds with other players, no changing areas.
- Provide report, block and a way to leave any group activity.
- Fill in the content questionnaire, and update it when a new event adds fear.

## Progression

Camp badges, a memory book of seen events, cabin decorations and new story cards. Rewards for showing up across several nights work better than rewards for surviving alone.

## Server size and performance

Eight to twenty players keeps the circle personal. Night lighting is the main cost: a handful of shadow casting lights at most, no shadows on lanterns players carry. Stream the forest and use few, shared tree meshes.

## Devices and accessibility

Prompts cover doors, wood and seats. A flashlight needs a large toggle and a gamepad button. Test brightness on a phone outdoors.

## Pacing one night

Write the night as a curve. The first minute is for checking lanterns and chatting. In the second, one small odd thing happens that only some players notice. The middle holds the main event, which the group must answer together, such as rebuilding the fire or finding a missing flag. The last minute is calm while the sky lightens, and the morning summary names what each helper did. Never stack two loud moments. Record when players leave: a spike just after a scare means it was too sharp, and a slow drain during quiet means the calm needs something to do.

## First three updates

1. Better night readability, three events.
2. A lake area with a canoe task.
3. A story chapter told across a weekend, replayable afterwards.

## Checklist

- [ ] The daytime is pleasant on its own.
- [ ] Losing courage costs under a minute.
- [ ] Comfort settings change what the player sees and hears.
- [ ] The visitor and the camp are your own creations.

Do not borrow film monsters or other games' creatures. See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).
