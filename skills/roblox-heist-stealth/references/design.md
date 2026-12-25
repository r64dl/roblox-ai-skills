# Heists and stealth: deeper design

## Job data

Describe jobs as data, so a new one is mostly building.

```luau
export type LootDef = { name: string, value: number, weight: number, noise: number }

export type JobDef = {
	id: string,
	name: string,
	guards: number,
	cameras: number,
	quota: number,
	policeDelay: number,
	loot: { LootDef },
}

export type JobState = {
	alarmed: boolean,
	secured: number,
	carried: { [number]: LootDef },
	disabled: { [string]: boolean },
}

local function payout(job: JobDef, state: JobState, crew: number): number
	if state.secured < job.quota then
		return 0
	end
	local silent = if state.alarmed then 1 else 1.4
	return math.floor(state.secured * silent / math.max(crew, 1))
end

return payout
```

A silent bonus gives skilled crews a goal without punishing new ones.

## Loot bags

The server attaches the bag, sets the walking speed and remembers who holds it. Dropping or being caught puts it back in the world at that spot. Take the item out of the world in the same step as marking it carried, so two players cannot both get it. Count value only when the bag enters the exit zone on the server.

## Tasks under pressure

| Task | How it plays | Good because |
| --- | --- | --- |
| Lockpick | Time taps on a ring | Short and tense |
| Drill | Place it, defend it, restart jams | Gives the crew a shared clock |
| Hacking | One reads symbols, one presses | Forces talking |
| Laser corridor | Jump and crouch timing | Physical and readable |

The server records when a task started and refuses a finish that comes too fast. The person doing the task should still see the room.

## Crew roles

Soft roles work better than locked classes: a lookout who sees guards on a map, a technician with faster hacking, a carrier with a bigger bag, a talker who holds civilians' attention. Anyone can do anything, only slower, so a missing role never blocks the job.

## The loud phase

When the alarm sounds, change the game rather than ending it. Doors lock, a timer starts, officers arrive in waves from marked entrances and the getaway van moves to a new spot. Keep violence cartoonish: stuns, nets and arrests work well for a young audience. If you add firearms, answer the maturity questionnaire truthfully (`roblox-content-policy`).

## City variant

In cops and robbers, players are the guards. Set rules that protect both sides: robbers get a head start and a visible escape, police cannot camp the release point, and an arrest takes a short channel that the target can see and break.

## Designing a floor

Draw the plan on paper first. Mark patrol loops, camera arcs and safe spots, then check that every guarded door has a gap that a patient player can use. Place the first guard where players can watch from safety before acting. Put a short cut behind a task, so skill saves time on later runs. Keep rooms bright enough to read and use darkness as a marked hiding place, not as a way to confuse. After testing, move the spot where most teams are caught only if they cannot explain what happened there.

## Content plan

- Launch: a corner shop to teach, a jewellery store, one bank with two entrances.
- Randomize keycard places, patrol routes and vault codes, so memory does not replace skill.
- Each new job adds one rule, such as pressure floors or a guard dog that smells.
- A hideout shows earnings and lets crews gather between jobs.

## Server size and social play

Crews of two to four in their own server or a separated area work best. Use a lobby with pads or a list, then teleport (`roblox-teleport-matchmaking`). Keep solo play possible with fewer guards and lighter bags. Add quick pings for guard here and wait, since many players do not chat.

## Performance

- Skip guards far from every player, and test sight ten times a second, not every frame.
- Compute patrol routes once and follow the points.
- Draw vision cones on the client from guard position and facing.
- Reset a job by cloning a clean copy of the level.

## Controls

On touch, give crouch, interact and drop their own buttons, and make hold actions forgiving of small thumb movement. On gamepad, put crouch on B and interact on X, and let players cancel any task by moving.

## Accessibility

Pair the suspicion color with a rising sound and an icon shape. Offer slower task timing. Avoid flashing alarm lights across the whole screen.

## First three updates

1. Week 1: fix unfair sight lines found in play, and tune police delay.
2. Week 3: a new job with one new mechanic.
3. Week 6: daily contracts with modifiers, and mask cosmetics.

## Checklist

- [ ] Players can tell why they were spotted.
- [ ] Alarm changes the plan but leaves a way to win.
- [ ] Loot, tasks and payouts are decided on the server.
- [ ] Every crew member has something to do in each phase.
