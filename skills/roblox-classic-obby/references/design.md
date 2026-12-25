# Mega obbies: deeper design

## World plan as data

```luau
export type World = {
	name: string,
	firstStage: number,
	lastStage: number,
	newIdea: string,
}

local WORLDS: { World } = {
	{ name = "Meadow", firstStage = 1, lastStage = 20, newIdea = "gaps and steps" },
	{ name = "Candy", firstStage = 21, lastStage = 40, newIdea = "bounce pads" },
	{ name = "Ice", firstStage = 41, lastStage = 60, newIdea = "slippery floors" },
	{ name = "Factory", firstStage = 61, lastStage = 80, newIdea = "conveyors" },
	{ name = "Sky", firstStage = 81, lastStage = 100, newIdea = "moving clouds" },
}

local function worldOf(stage: number): World?
	for _, world in WORLDS do
		if stage >= world.firstStage and stage <= world.lastStage then
			return world
		end
	end
	return nil
end

return worldOf
```

Never renumber published stages, because saved progress points at numbers. Add new worlds at the end. If you must remove a stage, leave a flat walkway.

## Making many stages without making them dull

Build a kit of about fifteen pieces: platform, beam, ladder, kill strip, spinner, conveyor, bouncer, fading tile and so on. A stage is one or two pieces in a new arrangement. Within a world, use four beats: show the new idea safely, repeat it, twist it, then mix it with an old one. Give each stage a number sign and test it in isolation.

Moving hazards should be driven on the client from the shared server clock, so they move smoothly and all players see the same position:

```luau
local RunService = game:GetService("RunService")
local CollectionService = game:GetService("CollectionService")

local bases: { [BasePart]: CFrame } = {}

RunService.PreSimulation:Connect(function()
	local t = workspace:GetServerTimeNow()
	for _, part in CollectionService:GetTagged("Slider") do
		if part:IsA("BasePart") then
			local base = bases[part]
			if not base then
				base = part.CFrame
				bases[part] = base
			end
			part.CFrame = base * CFrame.new(math.sin(t * 1.5) * 8, 0, 0)
		end
	end
end)
```

A player standing on a part moved by CFrame does not ride along by default. Test it, and for platforms you stand on, use constraints or carry the character by the part's frame-to-frame change.

## Skips

A skip advances `Stage` by one through the same server code, after the receipt is processed. Grant it once per receipt, and if the player left, keep it for later. Do not let skips pass world bosses if those give exclusive badges, or say clearly that they do.

## Streaming

Turn on instance streaming. Make the checkpoint folder persistent, or check that the server logic does not depend on the client having them. Before teleporting a player far with stage select, request that the area streams in, and hold them anchored for a short moment if the floor is not there yet.

## Teaching each new idea

The first stage with a new mechanic should be impossible to fail badly: a bouncer over solid ground, a slippery floor with walls, a fading tile one step high. Put the hazard version two stages later. A small sign with a picture is enough, and most players will not read a sentence. When testers die on a teaching stage, the lesson is unclear, not too easy.

## Stage test list

| Check | Question |
| --- | --- |
| View | Can the player see the whole route from the checkpoint? |
| Camera | Does anything block the camera on a phone? |
| Skip | Can the stage be bypassed by jumping around it? |
| Respawn | Does the player face the right way? |
| Gear | Does a coil or double jump break the next few stages? |

Run the list for every stage before adding its number. Facing matters more than it seems: rotate each checkpoint so its front points along the course, since the teleport uses its CFrame.

## Retention and progression

A badge per world, a trail unlocked at milestones, a daily bonus for clearing a few new stages, and a finish room with a board. Offer rebirth that replays with a cosmetic crown, keeping the best stage recorded separately.

## Server and social play

Turn player collisions off so crowds do not block jumps (`roblox-collision-groups`). Seeing others ahead motivates, so keep them visible. Let friends teleport to a friend's stage only up to their own best.

## Performance

Anchor everything that does not move. Disable touch and query on decoration. Use few unique meshes, and no per-stage scripts: one tagged controller per behavior.

## Controls and accessibility

Test with the default thumbstick and jump button, and keep your interface away from both. On gamepad, bind stage select to one button and make the list navigable. Mark hazards with pattern and shape as well as color, offer a camera shake toggle and avoid strobing themes.

## First three updates

1. Fix the three stages with the highest quit rate.
2. One new world of 20 stages with a new idea.
3. Time trials on finished worlds without gear.

## Checklist

- [ ] Stage saves and reloads.
- [ ] Respawn takes under two seconds.
- [ ] Every stage was cleared on a phone.
- [ ] Skips are granted once.
- [ ] New worlds append without renumbering.
