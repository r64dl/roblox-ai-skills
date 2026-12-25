# Facility roleplay: deeper design

## Teams with different verbs

A team needs something to do that no other team can, plus a reason to care about the others.

```luau
export type Team = {
	id: string,
	level: number,
	cap: number,
	goal: string,
	pay: number,
}

local TEAMS: { Team } = {
	{ id = "Detainee", level = 0, cap = 20, goal = "Reach an exit", pay = 100 },
	{ id = "Researcher", level = 2, cap = 6, goal = "Finish three tests", pay = 60 },
	{ id = "Security", level = 3, cap = 7, goal = "Keep the wing calm", pay = 50 },
	{ id = "Director", level = 4, cap = 1, goal = "Approve tests and call drills", pay = 70 },
}

local function openTeam(counts: { [string]: number }, wanted: string): boolean
	for _, team in TEAMS do
		if team.id == wanted then
			return (counts[wanted] or 0) < team.cap
		end
	end
	return false
end

return { list = TEAMS, openTeam = openTeam }
```

Pay for doing the team goal, not for hurting others. Balance caps as a share of the server when it is not full.

## Creatures with rules

The best containment creatures are puzzles. Give each one rule that players can discover and teach each other.

| Rule idea | What containment staff do | What goes wrong |
| --- | --- | --- |
| Moves only when nobody looks | Keep two watchers on it | One gets distracted |
| Follows the loudest sound | Keep the room quiet | A radio turns on |
| Grows in darkness | Keep lamps powered | Power cut |
| Copies the last tool used | Use harmless tools | Someone brings a hammer |

Check "nobody looks" on the server with the dot product between each watcher's head direction and the creature, plus one raycast for walls, a few times a second. Never trust a client that says it is looking.

## Capture without misery

Being caught should lead somewhere. Put a detention wing with a lock puzzle, a friend who can help, or a timer of under a minute. Carrying and cuffing move another player's character, so allow them only between players in opposing teams, give a struggle option and release automatically.

## Routine and disruption

Schedule calm on purpose: meals, tests, yard time. Then draw one disruption from a list, such as a power cut, a creature breach, a drill or a supply truck. Announce it with text and sound, and let the server end it even if nobody resolves it.

## Moderation and tone

This genre attracts rough play. Decide what is out of bounds and enforce it in code where you can.

- No torture scenes, no blood pools, no experiments shown on children or on realistic people.
- Use cartoon or clean effects for defeat.
- Filter any typed announcement, or offer preset announcements only.
- Provide report and block tools, and do not let a high rank kick or ban.
- Real tragedies, real prisons and real hate symbols stay out.

Fill in the content questionnaire honestly, since violence and fear affect who can play.

## Server size and performance

Thirty to fifty players fills a site. Use streaming for long corridors. Each door script here is event driven, so hundreds of doors cost nothing while idle. Creatures are the expensive part: update pathfinding only when the target moves far, and run line of sight a few times a second.

## Devices and accessibility

Proximity prompts cover doors on every device. Keep alarms from strobing: fade lights slowly and offer a reduced flash setting. Give the siren a caption.

## Laying out the site

Draw the building as rings. The outer ring holds spawns and safe rooms, the middle ring holds labs, cells and the canteen, and the core holds whatever must not get out. Each ring needs a higher clearance than the one outside it, so a breach reads as a story moving outward. Put a window between rooms where watching is fun, such as an observation deck above a test chamber. Give escapers a slow safe route and a fast risky one, and make both visible to guards from somewhere. Place the security room near the middle with a board that shows which doors are open. After each lockdown, reset doors, cards and creatures from one server function, so no round starts half broken.

## First three updates

1. Fix routes that players abuse, add a second detention puzzle.
2. A new wing with one new creature rule.
3. A saved personnel file with badges for contained breaches and clean escapes.

## Checklist

- [ ] Each team has a goal it can finish without fighting.
- [ ] No state can trap a player for more than a minute.
- [ ] Clearance is read only from server data.
- [ ] The site name, logo and creatures are your own.

Popular games here often borrow from shared fiction with its own license terms. Invent your own setting, or read those terms carefully, and see the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).
