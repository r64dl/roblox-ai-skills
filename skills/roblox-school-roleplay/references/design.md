# School roleplay: deeper design

## What roleplay players need from you

Roleplay runs on props, places and permission to pretend. Your systems should hand players a prompt and then get out of the way. A test for any feature is whether two friends could use it to start a scene nobody planned.

## Roles as data

Keep every role in one table so adding a librarian takes one row and no new code.

```luau
export type Role = {
	id: string,
	seats: number?,
	tools: { string },
	doors: { string },
	unlockAt: number,
}

local ROLES: { Role } = {
	{ id = "Student", tools = { "Backpack" }, doors = { "Class" }, unlockAt = 0 },
	{ id = "Teacher", seats = 3, tools = { "Chalk", "Register" }, doors = { "Class", "Staff" }, unlockAt = 30 },
	{ id = "Nurse", seats = 1, tools = { "Bandage" }, doors = { "Class", "Clinic" }, unlockAt = 20 },
	{ id = "Coach", seats = 1, tools = { "Whistle" }, doors = { "Class", "Gym" }, unlockAt = 20 },
}

local function canUse(role: Role, door: string): boolean
	return table.find(role.doors, door) ~= nil
end

return { list = ROLES, canUse = canUse }
```

A small credit requirement for staff roles, such as three lessons attended, keeps a brand new visitor from taking the only teacher seat and leaving. Free the seat when its holder is idle for several minutes.

## Lessons that take two minutes

| Subject | Activity | Why it suits roleplay |
| --- | --- | --- |
| Math | Teacher picks a sum, students tap answers | Hands up moments |
| Science | Drag two jars to a beaker for a color burst | Shared reaction |
| Art | Paint on a small grid, pin it in the hallway | Lasting evidence |
| Music | Follow a four note pattern together | Sounds like a class |
| Gym | Relay between cones | Movement after sitting |

Every activity must work with no teacher. The board can run it, and a player teacher only adds choice and praise. Check answers on the server and ignore any that arrive after the period ends.

## Clubs and homework

Clubs give quieter players a smaller group. Start with three: gardening, where a shared plot grows over several days, a newspaper, where members pin filtered headlines, and a sports team with a scoreboard. Homework is a single optional errand, such as photographing three statues, that pays the same as one lesson.

## Consequences without cruelty

Skipping class is fun only if being caught is harmless. A hall monitor can hand out a slip that sends the player to a detention room with a tiny puzzle that lets them leave early. Never lock a player anywhere for more than 30 seconds, and never give another player the button that does it without a cooldown and a way to decline.

## Moderation

School games attract young players, so plan safety as a feature.

- Use the built-in text chat. Filter every string that others can read, including club names and pinned notes.
- Give every player a block list for roleplay actions such as carry or hug, and default those to ask first.
- Do not add gestures, seats or rooms that suggest romance.
- Never ask for real names, real schools, ages or locations, and remove such prompts from your own dialogue.
- Admin tools need a log and a short list of people (`roblox-admin-commands`).
- Answer the content questionnaire again when you add bullying scenes, fights or scary events.

## Progression

Credit buys outfits, bags, locker decorations and dorm furniture. A report card with attendance streaks per subject gives collectors a goal. Do not let credit buy power over other players.

## Server size and performance

Twenty to thirty five players keeps the hallway busy. Turn on streaming for a large campus. Classrooms full of chairs and books add many parts, so anchor them, merge the static ones into meshes and turn off shadows on small props. Seats that players fight over are physics hot spots, so use a few real `Seat` objects and pose the rest.

## Devices and accessibility

Use proximity prompts for doors, seats and props, because they already work with keyboard, touch and gamepad. Keep the role menu to large buttons that a gamepad can move between. The bell needs a screen flash and text as well as sound. Offer a setting that hides other players' radios.

## First three updates

1. Fix the walk to class, add a second floor shortcut and two new lesson boards.
2. A school fair weekend with booths that players run.
3. Dorm rooms that save, with visiting by invitation only.

## Checklist

- [ ] A new player knows where to go within 15 seconds.
- [ ] Every lesson works with no teacher online.
- [ ] No role can hold, move or mute another player.
- [ ] All shared text passes through filtering.
- [ ] A visitor who ignores the bell still has something to do.

## Look and originality

Design your own school name, crest and uniforms. Do not copy a school from a show or film. See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).
