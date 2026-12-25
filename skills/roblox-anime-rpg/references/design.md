# Anime style RPG: deeper design

## Invent a power source

Write three sentences before any code: where power comes from, what it costs, and who is afraid of it. For example, people trade memories for living ink that fights beside them. Every technique, villain and place can grow from that, and none of it belongs to anyone else.

| Piece | Make it yours by |
| --- | --- |
| Power source | A cost that shapes play |
| Lineages | Families with a playstyle, not only a bonus |
| Transformation | A silhouette change players read from far off |
| Villains | A goal that conflicts with the village |
| Uniforms | Your own shapes and colors |

## Data model

```luau
export type Technique = {
	name: string,
	cooldown: number,
	energy: number,
	power: number,
	shape: "Cone" | "Line" | "Circle",
	breaksGuard: boolean,
}

export type Lineage = { name: string, rarity: number, energyBonus: number, passive: string }

export type Profile = {
	version: number,
	lineage: string,
	storedLineages: { string },
	mastery: { [string]: number },
	loadout: { string },
	rerolls: number,
	sinceRare: number,
	arc: number,
}

return {}
```

## Guard, dodge and the triangle

Depth comes from three answers that beat each other. A normal hit is stopped by guarding. A guard-breaking technique beats guarding but has a long wind-up. A dodge beats the slow technique and loses to the quick string. Give the dodge a short protected moment and its own cooldown, and end any stun chain after a fixed count so the victim can act.

## Lineage rolls with fairness

```luau
local rng = Random.new()

local function rollLineage(sinceRare: number): (string, number)
	if sinceRare >= 49 or rng:NextNumber() < 0.03 then
		return "Tidewright", 0
	elseif rng:NextNumber() < 0.25 then
		return "Emberkeeper", sinceRare + 1
	end
	return "Wayfarer", sinceRare + 1
end

return rollLineage
```

The second test is only reached when the first fails, so the real middle chance is 0.97 times 0.25, about 24%. Show the true numbers to players, including the guarantee at the fiftieth roll.

## Arcs

Each arc is a small season of story: a place, a mentor lesson that teaches one mechanic, three mission types, a midpoint loss and a villain fight with a scene. Make scenes skippable. Launch with one complete arc, and ship the second only when most players who started the first can finish it.

## Mastery

Give mastery per technique, earned by landing it, not by pressing it. Unlock a variation at milestones (wider, faster or a follow-up) so that practice changes behavior and not only damage.

## PvP

Keep it opt-in with safe zones. Normalize level and lineage bonuses in ranked duels. Never let a purchase be active there. Judge hits on the server and allow a little for delay (`roblox-anti-cheat`).

## Server size and social play

12 to 30 players for a world, 1 to 4 for missions. Schools, squads or crews give players a reason to return: a shared room, a weekly squad goal and a banner built from your own shapes.

## Performance

Effects are the main cost. Build them on clients, pool emitters, cap how many play at once and drop detail for far fights. Keep humanoid enemy counts near 20 to 30 per area.

## Controls and accessibility

On touch, place the hit button under the right thumb, techniques in an arc, and transform apart from them so it is not pressed by mistake. On gamepad, hold a shoulder button to turn face buttons into techniques. Provide settings for flash, shake and effect strength, and caption spoken lines.

## First three updates

1. Balance and combat fixes.
2. A new lineage with a new behavior, not a stronger number.
3. The second arc with one new transformation.

## Checklist

- [ ] No name, face, move or song from an existing series.
- [ ] A free player can get every lineage in time.
- [ ] Each technique can be avoided somehow.
- [ ] Effects never hide the enemy's wind-up.
- [ ] Content maturity answers match your combat and story (`roblox-content-policy`).

## Missions that are not only fighting

Alternate the job so the world feels lived in: escort a mentor through an ambush, track a creature by the marks it leaves, hold a shrine while a ritual finishes, or win a sparring test using only guard and dodge. A mission needs a start line of dialogue, one twist in the middle and a result screen that shows which technique gained mastery. Keep them to 3 to 6 minutes so a player can say yes to one more. Give the server the objective state, so a teammate who disconnects does not freeze the mission for everyone else.

## Teaching the combat

Teach one idea per lesson and let the player feel it fail first. A dummy that guards shows why the breaker exists. A sparring partner with a slow, glowing strike shows why the dodge exists. Keep a practice yard open afterward, with damage numbers and a reset button, where players can test a new loadout without risking a mission. Show the input for each step of a string on screen only until the player has landed it twice.
