# Tower obbies: deeper design

## Section rules

A random stack only works if every section keeps the same contract.

- Same outer footprint, and the path starts near `Bottom` and ends near `Top`.
- `Top` of one must be a safe landing for the start of any other: keep a flat pad at both ends.
- Nothing sticks out above `Top` or below `Bottom`.
- Orientation of both markers is the same, so rotation never twists the stack.
- One main idea per section, shown at its entrance.
- A `Difficulty` attribute agreed by two testers.

```luau
export type SectionMeta = {
	name: string,
	difficulty: number,
	author: string,
	retired: boolean,
}
```

Write a studio check that fails if a section lacks `Bottom` or `Top`, has unanchored parts or contains scripts.

## Behaviors by tag

Sections carry no scripts. Kill parts, spinners and fading tiles are tagged, and one controller handles each tag.

```luau
local CollectionService = game:GetService("CollectionService")

local function hurt(hit: BasePart)
	local humanoid = hit.Parent and hit.Parent:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.Health = 0
	end
end

local function register(part: Instance)
	if part:IsA("BasePart") then
		part.Touched:Connect(hurt)
	end
end

CollectionService:GetInstanceAddedSignal("Kill"):Connect(register)
for _, part in CollectionService:GetTagged("Kill") do
	register(part)
end
```

Destroying the tower disconnects these part events with it. Spinners move on the client from server time.

## Round flow

| Phase | Length | Notes |
| --- | --- | --- |
| Build | Instant to 2 s | Entrance closed |
| Climb | 6 to 8 min | Falls return to the lobby or lower section |
| Rush | 60 s after first win | Warn with sound and text |
| Results | 5 s | Winners, coins, next tower name list |

Show the names of the sections in the coming tower. Skilled players enjoy preparing, and new ones learn words to ask for help.

## Fair climbing

Turn off player collisions, or leave them on only if pushing is your stated twist. Height for the progress bar comes from the server's view of positions. For a fuller cheat check, log climbs faster than the best testers and watch for long flight without touching anything (`roblox-anti-cheat`).

## Power-ups

Coils change `WalkSpeed` or `JumpPower`, or use forces, applied by the server and cleared at round end and on respawn. Price them so a few rounds of play buy one. Sections should be tested with the strongest power-up to see what it skips.

## Building sections that read well

A climber decides in under a second where to go next. Show the route with a consistent landing color, keep moving parts slow enough to watch one full cycle from the entry pad and never hide a landing behind the camera side of a wall. Put the hardest move early or in the middle of a section, not on the last step before the pad, where failure feels cruel. Mix section types when you pick them by hand for events: a timing section after a precision one rests different skills.

## Joining mid-round

New arrivals should be able to start climbing at once, even with little time left. Show how long remains and what height they can reach. Do not make them wait in an empty lobby. If someone resets at the top after finishing, keep their win and let them watch.

## When the random pick fails

The greedy picker can return fewer sections if the kit has too few easy ones. Check the count after choosing, shuffle again a few times, and fall back to a saved hand-made list, so a round never starts with a stub.

## Retention

Win count, a level from coins earned by height reached, so non-winners progress too, section mastery badges and a weekly featured seed everyone races. A private server option to choose sections suits practice.

## Server size and performance

Clone only the chosen sections. Destroy the old tower fully and disconnect anything you connected outside it. Keep each section under a part budget that you set from phone tests. With streaming, check that a player at the top still sees the finish and that a teleport home does not stall.

## Controls and accessibility

Shift lock or a camera lock option matters on spirals. Keep mobile buttons small and low. Hazards need pattern and shape besides color, the rush warning needs text besides sound, and spinning backgrounds should be optional for those who feel motion sickness.

## First three updates

1. Remove or repair the sections that end the most climbs.
2. Five new sections and a section vote.
3. A pro tower with a separate win count.

## Checklist

- [ ] Any section can follow any other.
- [ ] Budget keeps every tower beatable.
- [ ] Finish is checked on the server.
- [ ] Old towers leave nothing behind.
- [ ] Non-winners still earn something.
