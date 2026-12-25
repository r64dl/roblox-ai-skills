# Job and operator simulators: deeper design

## Requests as data

```luau
export type Step = { tool: string, target: string }
export type Request = {
	id: string,
	rank: number,
	line: string,
	clues: { string },
	steps: { Step },
	pay: number,
}

local function stars(request: Request, mistakes: number, seconds: number): number
	local par = #request.steps * 8
	local score = 5 - mistakes
	if seconds > par * 2 then
		score -= 2
	elseif seconds > par then
		score -= 1
	end
	return math.clamp(score, 1, 5)
end

return { stars = stars }
```

## Step checking for hands-on jobs

The counter and workshop versions need ordered steps. The server holds the position in the list.

```luau
type Work = { steps: { string }, at: number, mistakes: number }

local function act(work: Work, tool: string): "next" | "done" | "wrong"
	if work.steps[work.at] ~= tool then
		work.mistakes += 1
		return "wrong"
	end
	work.at += 1
	return if work.at > #work.steps then "done" else "next"
end

return { act = act }
```

Call it only after checking that the player is at the station and holds the tool according to the server. Give each step a minimum time so a macro cannot finish a job instantly.

## Making judgement matter

- Hide one detail in the line: an allergy, a second problem, a wrong address.
- Let the obvious answer be wrong sometimes, with a fair clue.
- Offer a question button that costs a few seconds and reveals another clue.
- Let customers return. A regular with a history is remembered.

## Spot and rescue

For lifeguard or ranger roles the request is something seen, not read. Choose a non-player swimmer on the server, change how it moves and give the player a window to notice and reach them. Show clear tells (waving, bobbing, drifting from the flags). Count distance and hold time on the server. Keep failure soft: a helper arrives.

## Content plan

Launch with twenty five or more request lines, five tools and three ranks. Write requests in batches around a theme such as a storm day. Each rank should add one new tool or rule, never just faster arrivals. Special visitors, seen rarely, give players a story to tell.

## Progression

| Stage | Unlock | Why it matters |
| --- | --- | --- |
| Trainee | Basics | Learn |
| Regular | Second tool, busier hours | Choices |
| Senior | Hard cases, a helper | Planning |
| Lead | Run a shift for others | Social |

Save rank, pay and owned gear. Let the workplace show history: photos, thank you notes, a cleaner sign.

## Social play and server size

Roles make friends: one takes calls, one drives. In shared shifts, give each a separate action and a shared score. Give each solo player a station; servers of 6 to 12 are enough. Avoid letting strangers grab another player's customer.

If players roleplay together, use Roblox chat and reporting, and keep uniforms from granting power over others (`roblox-town-roleplay`).

## Performance

- Reuse customer characters and change clothing and face.
- Limit active walkers and animate distant ones less.
- Keep queues as numbers on the server; characters are decoration.
- Vehicles need care with network ownership (`roblox-vehicles`).

## Controls and accessibility

- Tap the tool, then tap the target. Avoid fine dragging for required steps.
- Gamepad: cycle tools with bumpers and act with A.
- All spoken lines also appear as text.
- A relaxed shift with no patience timer.
- Urgency shown by icon and sound, not only red.

## First three updates

1. Week 1: unclear requests, pacing and pay.
2. Week 3: one new rank with a new tool and twenty lines.
3. Week 6: a co-op shift and a station decorating set.

## Checklist

- [ ] First request completed within a minute.
- [ ] Every wrong answer had a visible clue.
- [ ] Ratings say why.
- [ ] Twenty minutes pass without heavy repetition.
- [ ] Leaving stops all timers.

## Shift summaries

Show the player what happened: requests handled, the average rating, the fastest save and one mistake with its cause. Keep it to one screen with a single button to start again. A supervisor character who comments on the worst moment, kindly, gives the numbers a voice and makes a poor shift worth retelling.

## Writing checks

Read every request line aloud. Cut any that need special knowledge of one country unless the game is set there, and say so in the game if it is. Give medical, fire and rescue content a toy tone, and do not present it as real safety instruction. Ask a second person to solve each new request cold before it ships.
