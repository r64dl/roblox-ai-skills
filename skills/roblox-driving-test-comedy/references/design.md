# Pass the test comedy: deeper design

## Instructor lines

Lines are content. Store several per event, never repeat the last one and climb in intensity as points rise.

```luau
export type Mood = "calm" | "worried" | "panic"

local LINES: { [string]: { [Mood]: { string } } } = {
	cone = {
		calm = { "That cone had a family.", "We will pretend the cone moved." },
		worried = { "Another one? Are you collecting them?", "The cones are talking about you." },
		panic = { "STOP. THE. CONES.", "I am writing to my mother." },
	},
}

local function moodFor(points: number, failAt: number): Mood
	local share = points / failAt
	return if share < 0.4 then "calm" elseif share < 0.75 then "worried" else "panic"
end

local lastIndex: { [string]: number } = {}

local function line(event: string, mood: Mood, rng: Random): string
	local set = LINES[event] and LINES[event][mood]
	if not set then
		return ""
	end
	local key = event .. mood
	local index = rng:NextInteger(1, #set)
	if index == lastIndex[key] and #set > 1 then
		index = index % #set + 1
	end
	lastIndex[key] = index
	return set[index]
end

return { line = line, moodFor = moodFor }
```

The instructor should also praise. A rare kind word lands harder after shouting.

## The exam room variant

The watcher turns and the player may only act while unseen.

```luau
local function canSee(head: BasePart, target: Vector3, halfAngle: number): boolean
	local to = target - head.Position
	if to.Magnitude > 40 or to.Magnitude < 0.01 then
		return false
	end
	return head.CFrame.LookVector:Dot(to.Unit) >= math.cos(math.rad(halfAngle))
end

return canSee
```

Add a warning before each turn (a cough, a creak) and a short grace period. Check for walls with a raycast if the room has pillars. Keep the theme playful; this is slapstick, not advice about real exams.

## Course design

Build the route as a string of small scenes: a parking bay, a stop sign, a duck crossing, a narrow bridge, a surprise tractor. One new idea per scene, with a visible sign before it. Scripted surprises should be triggered by the server when the car enters a box, and should happen the same way each time so players improve.

| License | New skill | Set piece |
| --- | --- | --- |
| Learner | Steer and stop | Cones in the lot |
| Town | Signs and crossings | A parade of ducks |
| Parking | Reversing | A very tight bay with a proud owner |
| Highway | Merging | A lost shopping cart |
| Specialty | A new vehicle | A boat, a bus or a plane |

## Verdict card

List each fault with a count and a comment, add a silly title for the style of failure, and show the route with marks where things went wrong. Let the player screenshot it without buttons over the middle.

## Progression

- Licenses as a shelf of cards with stars.
- Cosmetics for passing with no faults.
- Jobs after licensing, paying for cars that are only looks or modest handling changes.
- A hard mode with a second examiner.

## Social play and server size

A passenger seat for a friend adds laughter: they see hints the driver cannot, or press a fake brake. Spectators can watch a test from a viewing stand. Servers of 8 to 12 with several start bays avoid queues. Give each test car its own lane or turn off collisions between cars during tests.

## Performance

- Scan only the zones near the car if the course grows large.
- Animate instructor and passers-by on the client.
- Reset cones by saved CFrame instead of recreating them.
- Set the car's network owner to the driver after seating and back after the test (`roblox-network-ownership`).

## Controls and accessibility

- Keyboard and gamepad use the `VehicleSeat` defaults. Check that touch controls appear and are comfortable.
- A steering assist option for young players.
- Subtitles for every shout, with a volume slider.
- Reduced shake.
- Signs use shapes and words as well as color.

## First three updates

1. Week 1: handling complaints and the scene where most fail.
2. Week 3: forty new lines and a second route.
3. Week 6: a new license with a new vehicle.

## Checklist

- [ ] The first reaction comes within twenty seconds.
- [ ] Every penalty names its cause.
- [ ] A clean run is possible on a phone.
- [ ] Retry is immediate.
- [ ] No pass can be bought.
