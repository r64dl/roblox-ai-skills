# Room by room horror: deeper design

## Room templates

Build rooms as models with an entry attachment and an exit attachment, then chain them. Tag what each room contains.

```luau
export type RoomDef = {
	name: string,
	weight: number,
	closets: number,
	minDoor: number,
	locked: boolean,
}

local function nextRoom(pool: { RoomDef }, door: number, last: string, needCloset: boolean, rng: Random): RoomDef?
	local choices: { RoomDef } = {}
	local total = 0
	for _, room in pool do
		if room.minDoor <= door and room.name ~= last and (not needCloset or room.closets > 0) then
			table.insert(choices, room)
			total += room.weight
		end
	end
	local roll = rng:NextNumber() * total
	for _, room in choices do
		roll -= room.weight
		if roll <= 0 then
			return room
		end
	end
	return choices[1]
end

return { nextRoom = nextRoom }
```

Keep only a few rooms behind and ahead. Close and lock the door behind the group, but never with a player on the wrong side.

## A creature is one rule

| Creature idea | Tell | Right answer |
| --- | --- | --- |
| Corridor rusher | Lights flicker, rising roar | Hide in a closet |
| Watcher | A whisper behind you | Turn and look at it |
| Sleeper | Snoring | Crouch and stay quiet |
| Shy one | Appears when stared at | Look away |
| Host of commands | A voice gives orders | Obey only the right phrasing |
| Hide punisher | Heartbeat in the closet | Leave at the right moment |

Introduce each alone, in a safe setup, before combining two. A rule about looking can be judged from the camera direction the client reports, which a cheater can fake, so accept that for single player scares and do not tie rewards to it.

## Chases

A chase is a level, not an AI. Lay a fixed route with a few forks, obstacles that are read a second early and a creature that moves along the path at a tuned speed, slightly behind a good player. Play the same layout until it is learned. Add checkpoints so a late mistake does not repeat a minute of running.

## Open map variant

For collect and flee games, use one map with patrol points. The stalker searches, chases on sight and gives up after losing view (`roblox-npc-pathfinding`). Items appear in a random subset of spots. Each stage adds a second creature or removes a safe place.

## Pacing

Quiet rooms outnumber scary ones. After a rush, give a calm stretch with loot or a joke. Put a puzzle or shop room at regular door numbers so players have a goal. A director that tracks time since the last scare produces better rhythm than pure chance.

## Testing fear and fairness

Watch new players without speaking. Note the door where each one dies and what they say next. A surprised laugh followed by a retry is good. A silent leave means the tell was missed or the walk back was too long. Change one creature at a time and record how many players pass it on their first meeting. Aim for most groups to survive it by their second or third try.

## Progression

Coins from the deepest door reached, cosmetics, badges for surviving each creature, harder modifiers chosen by the party. A journal of creature rules, filled by dying to them, turns failure into collection.

## Server size and social play

A lobby of up to 30 with party pads, then a reserved server for each run (`roblox-teleport-matchmaking`). Items that help others, such as a shared light or a revive, make friends useful. Latecomers spectate.

## Performance

- Destroy old rooms and everything connected to them.
- Preload creature meshes and sounds in the lobby.
- Play creature motion and effects on the client.
- Keep lights per room low and test on a weak phone.

## Touch and gamepad

One interact button that changes label: open, take, hide, leave. Flashlight on a second button. Never require precise aiming at a small drawer during a warning. On gamepad, interact on X and flashlight on Y.

## Accessibility

Every audio tell also needs a visual one, and the reverse. Offer reduced flashing and shake, captions with direction and a volume slider for stingers.

## First three updates

1. Week 1: fix unfair rooms, look at the doors where runs end.
2. Week 3: ten rooms and one creature.
3. Week 6: a second floor or chapter with its own chase.

## Checklist for a designer

- [ ] Each death can be explained in one sentence.
- [ ] Each creature has both a sound and a sight tell.
- [ ] A retry starts within ten seconds.
- [ ] The whole run is possible without purchases.
- [ ] Creatures are your own.
