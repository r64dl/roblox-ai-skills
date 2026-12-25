# Plus one incremental games: deeper design

## World table

```luau
export type World = {
	id: string,
	gate: number,
	wins: number,
	stepBonus: number,
	length: number,
	hazard: string,
}

local WORLDS: { World } = {
	{ id = "Meadow", gate = 0, wins = 1, stepBonus = 1, length = 600, hazard = "gaps" },
	{ id = "Factory", gate = 25, wins = 3, stepBonus = 3, length = 1200, hazard = "crushers" },
	{ id = "Clouds", gate = 200, wins = 10, stepBonus = 8, length = 2200, hazard = "wind" },
}

local function bestWorld(wins: number): World
	local best = WORLDS[1]
	for _, world in WORLDS do
		if wins >= world.gate and world.gate >= best.gate then
			best = world
		end
	end
	return best
end

return bestWorld
```

## Finishing a course

Award wins only when the server sees the player pass the checkpoints in order, and not faster than the course could be run.

```luau
type Run = { next: number, started: number }

local runs: { [Player]: Run } = {}

local function reach(player: Player, index: number, count: number, fastest: number): boolean
	local now = os.clock()
	if index == 1 then
		runs[player] = { next = 2, started = now }
		return false
	end
	local run = runs[player]
	if not run or run.next ~= index then
		return false
	end
	run.next += 1
	if index < count then
		return false
	end
	runs[player] = nil
	return now - run.started >= fastest
end

return reach
```

Clear the entry when the player leaves or respawns.

## Making the number felt

Change field of view a little, add wind sound, lengthen the trail and change the running animation at thresholds. A new aura at 100 and a new form at 1,000 matter more than a longer number.

## Variants

- Jump: height gates and a tower that can be seen from spawn.
- Shrink: walking makes the body smaller and gaps become doors. Check camera and collisions at each size.
- Throw: training adds power, and the throw lands on a distance track (`roblox-projectiles`).
- Carried object: something rolls in front of the player and grows with steps.

## Progression past speed

Speed alone runs out, because very fast characters become hard to control. When a player nears the top, move the growth to something else: a win multiplier from pets, a second stat such as jump or stamina, or a new form that changes how the course is played. Gate each world on wins so players replay the previous finish a few times, but no more than a few. If analytics show people running one short course dozens of times, lower the gate or raise the reward of the longer course.

Rebirth should return the player to speed quickly. A multiplier of one extra step per rebirth feels strong early and modest later, which keeps the curve in hand. Show the steps needed for the next rebirth as a bar at the top of the screen.

## Courses that reward speed

Design each course so faster players do something different, not only finish sooner: a long jump that skips a section, or a shortcut that needs momentum. Mark these plainly so a player can return to them after training.

## Content plan

- Launch: three worlds, two treadmills per world, one egg per world, rebirth.
- Each later world brings a new hazard and a new look, such as a material and a sky.
- A daily shortcut or a timed race gives veterans a reason to run well.

## Server size and social play

Eight to twenty keeps the track lively. Turn off player collisions so fast players do not shove others (`roblox-collision-groups`). Show each player's speed above their head and keep a wins leaderboard.

## Performance

- Long worlds need instance streaming, with the next stretch loaded ahead. At high speed, test for falling through unloaded floor, and slow the course or widen the streaming radius.
- Moving hazards should be animated on clients from a shared clock.
- Pool the +1 popups and merge several into one at high rates.

## Controls

The thumbstick is nearly the whole game. Add auto run for tired thumbs, a large jump button and camera that stays behind the runner. On gamepad, keep jump on A and shop on Y.

## Accessibility

Provide settings to reduce field of view changes, speed lines and flashing trails. Mark hazards by shape and motion.

## First three updates

1. Week 1: fix the spot where most players quit.
2. Week 3: a new world.
3. Week 6: races against other players and a season trail.

## Checklist

- [ ] First +1 within two seconds of moving.
- [ ] First course done within two minutes.
- [ ] Steps and wins computed on the server.
- [ ] No jump requires payment.
