# Co-op comedy: deeper design

## Links between players

| Link | How it works | Comedy source | Watch out for |
| --- | --- | --- | --- |
| Rope | A constraint between two characters | Swinging and dragging | Springiness with lag |
| Carry | One character is welded or constrained to a tray | Tipping | The rider has nothing to do |
| Shared body | Each player drives some controls | Disagreement | Unclear feedback |
| Shared tool | Two hold the ends of a plank or pane | Turning corners | Physics jitter |
| Buttons | One holds, one crosses | Trust | Waiting |

## Shared controls

For one vehicle, do not give physics ownership to two clients. Each player sends an input, and the server adds them up and moves the body.

```luau
export type Role = "steer" | "throttle" | "brake"
export type Inputs = { steer: number, throttle: number, brake: number }

local function apply(inputs: Inputs, role: Role, value: unknown): boolean
	if typeof(value) ~= "number" or value ~= value then
		return false
	end
	local amount = math.clamp(value, -1, 1)
	if role == "steer" then
		inputs.steer = amount
	elseif role == "throttle" then
		inputs.throttle = math.max(amount, 0)
	else
		inputs.brake = math.max(amount, 0)
	end
	return true
end

return { apply = apply }
```

The server takes each player's role from its own table, never from the message. Swap roles at checkpoints so both get the fun job. With two players and four controls, give each two.

A blast or push variant works well too: each player has one button that shoves the shared raft in the direction they face, on a short cooldown. Apply the impulse on the server and keep the raft's network owner on the server, so results match for everyone.

## Carrying

When one player rides, give the rider verbs: lean to balance, call a direction, throw an item, or see a warning the carrier cannot. Drop the rider with a ragdoll when the tray tilts past a limit the server checks, then let either player pick them up with a prompt.

## Designing obstacles

Teach in this order: move together, jump together, one anchors while one swings, one holds a switch, timing against a moving part, then combinations. For each obstacle write the sentence the players will shout, such as "you go first". If there is no sentence, it is a solo obstacle with a rope attached.

Scale for group size by counting the pressure plates needed, not by moving walls.

## Content plan

Launch with one world of 20 to 30 stages, roughly 20 to 40 minutes for a new pair. Add worlds with one new rule each: ice, wind, bouncy floors, darkness with a shared lantern. Hidden collectibles off the path give skilled pairs a reason to return.

## Progression and social play

- Save the stage per player. A pair starts at the lower of the two, and the higher player keeps their own record.
- Keep a friend streak: stages finished with the same partner earn a matching item.
- Let strangers find partners with a pad that shows each waiting player's stage.
- A wave or high five emote at checkpoints gives a way to celebrate without typing.

Servers of 12 to 24 let pairs see each other fail, which is half the fun. Consider turning off collisions between different pairs with a collision group for characters (`roblox-collision-groups`).

## Solo play

Quiet hours happen. Offer a helper that follows the rope rules: it stands where you left it, jumps on command and can be told to hold. Keep it simple, and keep its finishes off the co-op boards.

## Performance

- Ropes are cheap. Many loose ragdoll props are not. Limit debris and remove it after a few seconds.
- Keep obstacles anchored and move them with tweens or constraints on a small number of parts.
- Load distant worlds by streaming or separate places.

## Controls and accessibility

- Jump, move and one partner action, such as pull. All on large buttons on touch and face buttons on gamepad.
- Offer a countdown ping with sound and a big number.
- Let players reduce camera shake and tumbling.
- Keep partner colors distinct in shape as well: a stripe against dots.
- An assist option that widens ledges keeps mixed skill pairs playing.

## Safety

Players tied to strangers need control. Allow untie at any time, report and block through Roblox's own tools, and never force physical contact with someone who did not accept the invite.

## First three updates

1. Week 1: fix the obstacle where most pairs quit, and improve partner matching.
2. Week 3: tie skins and ten stages with one new rule.
3. Week 6: a timed weekly course with its own board.

## Checklist

- [ ] A pair is moving within one minute of joining.
- [ ] A fall restarts in under three seconds.
- [ ] Both roles make decisions.
- [ ] Losing a partner never loses progress.
- [ ] The first five minutes make two testers laugh.
