# Escape the villain obbies: deeper design

## Story in one page

Write the escape before building it. You need a villain with one weakness, a place with a reason to be locked, and five rooms that could only exist there. A bakery villain sleeps after eating, so one room is about reaching the oven timer. A lighthouse keeper fears the dark, so the finale is switching off the lamp.

Keep spoken lines under eight words. Many players are young or do not share your language, so let actions carry the plot.

## Stage data

```luau
export type Stage = {
	id: number,
	section: string,
	idea: "jump" | "timing" | "hide" | "team" | "collect" | "showdown",
	chase: boolean,
	chaserSpeed: number,
	coins: number,
}

local STAGES: { Stage } = {
	{ id = 1, section = "Cellar", idea = "jump", chase = false, chaserSpeed = 0, coins = 5 },
	{ id = 2, section = "Cellar", idea = "timing", chase = true, chaserSpeed = 11, coins = 8 },
	{ id = 3, section = "Kitchen", idea = "hide", chase = false, chaserSpeed = 0, coins = 10 },
}

return STAGES
```

Alternate chase and calm stages. Three chases in a row stop feeling special.

## Patrol and hide rooms

For a sneaking room, the villain walks between points and looks forward. Check sight on the server with distance, angle and one ray, so a wall really does hide the player.

```luau
local function canSee(eye: CFrame, target: Model, range: number): boolean
	local root = target:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return false
	end
	local offset = root.Position - eye.Position
	if offset.Magnitude > range or eye.LookVector:Dot(offset.Unit) < 0.6 then
		return false
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Include
	params.FilterDescendantsInstances = { workspace:WaitForChild("SightBlockers"), target }
	local hit = workspace:Raycast(eye.Position, offset, params)
	return hit ~= nil and hit.Instance:IsDescendantOf(target)
end

return canSee
```

Give half a second of warning, such as a question mark and a rising tone, before the catch. Draw the sight cone on the floor in early rooms. A closet or table that is safe should look the same everywhere.

## Drawing the villain

Each client owns one villain model, anchored. Every frame, read the `ChaserAlong` attribute, find the two path nodes around that distance and move the model toward that point with a short smoothing blend. Play a run animation and footsteps from the model. Hide it while the value is behind the start.

Because the model is local, two friends may see slightly different villains. If co-op matters, let a party share one chaser: use the rearmost member's progress and replicate the same number to everyone in the group.

## Catches that feel fair

- Show the villain on screen for half a second before respawning.
- Respawn facing forward, with the next obstacle visible.
- After three catches in the same room, quietly offer a slower chase for that room.
- Do not take coins or items away on a catch.

## Two-player rooms

Pair buttons with doors, seesaws and a boost jump. Always allow a solo route: after 30 seconds with nobody else, a crate drops onto the second button. A game that stalls without a partner loses every player who joins a quiet server.

## Content plan

| Release | Rooms | Adds |
| --- | --- | --- |
| Launch | 25 | One villain, one ending, saved stage |
| Week 2 | 5 | A secret room and a badge (`roblox-badges`) |
| Week 4 | 12 | A new wing with a new obstacle family |
| Season | Reskin 8 | Lights, music and a costume for the villain |

A second chapter with a new villain usually keeps the story better than making one chapter endless.

## Progression and replay

After the first escape, offer a best time, a harder mode with fewer checkpoints, hidden collectibles and a way to play as the villain in private servers. Role reversal is popular, but the villain player needs limits: a slower walk, a cooldown and no power to block a doorway.

## Server size and social play

Six to sixteen players suits a narrow course. Turn off collisions between characters with collision groups (`roblox-collision-groups`) so nobody is wedged in a vent. Show friends' positions on a small progress bar.

## Performance

- One Heartbeat loop over players is enough. Do not give every chaser its own loop.
- Keep path nodes invisible, anchored and without collision.
- Use instance streaming for long courses, and keep checkpoint floors in persistent models so a respawn never drops through (`roblox-streaming`).
- Change attributes less often, around ten times a second, if network use shows up in the profiler.

## Touch, gamepad and access

Default movement already works on all devices. Keep every extra action on one large button, and use proximity prompts for levers and doors. Offer a setting that removes screen shake and sudden flashes. Pair the villain's closing sound with an on-screen arrow and meter so deaf players get the same warning. Declare frightening content honestly in the maturity questionnaire (`roblox-content-policy`).

## First three updates

1. Fix the two rooms with the most catches and the longest quit times.
2. Add a new ending that needs a hidden item.
3. Add a new chapter with its own villain and obstacle.

## Checklist

- [ ] The villain is original and can be described in one sentence.
- [ ] A new player reaches checkpoint two within a minute.
- [ ] No catch happens through a wall or during a cutscene.
- [ ] Every room can be passed alone and without purchases.
- [ ] The finale is shown, not only written.
