# Physics playgrounds: deeper design

## Data model

```luau
export type ToyDef = { name: string, model: string, cost: number, limit: number, lifetime: number }

export type SandboxProfile = {
	version: number,
	coins: number,
	unlocked: { [string]: boolean },
	protected: boolean,
}

local TOYS: { ToyDef } = {
	{ name = "Crate", model = "Crate", cost = 0, limit = 15, lifetime = 300 },
	{ name = "Spring Pad", model = "SpringPad", cost = 500, limit = 3, lifetime = 600 },
}

return TOYS
```

Saved creations are lists of toy names and offsets, rebuilt by the server.

## The holding side

```luau
local RunService = game:GetService("RunService")

local function hold(part: BasePart, camera: Camera): () -> ()
	local attachment = Instance.new("Attachment")
	attachment.Parent = part
	local align = Instance.new("AlignPosition")
	align.Mode = Enum.PositionAlignmentMode.OneAttachment
	align.Attachment0 = attachment
	align.MaxForce = 40000
	align.Responsiveness = 25
	align.Parent = part

	local connection = RunService.RenderStepped:Connect(function()
		align.Position = camera.CFrame.Position + camera.CFrame.LookVector * 14
	end)

	return function()
		connection:Disconnect()
		align:Destroy()
		attachment:Destroy()
	end
end

return hold
```

Call the returned function on release, death and tool switch.

## Toys that talk to each other

A sandbox lives on interactions. Give toys tags and write rules between tags.

| Tag | Rule |
| --- | --- |
| Burnable | Changes color and crumbles near fire |
| Bouncy | Returns most of the speed |
| Magnetic | Pulled by magnets |
| Floating | Rises when a balloon is tied |
| Fragile | Breaks into three pieces above an impact speed |

Ten toys with these rules feel larger than fifty that only look different. Use `roblox-attributes-tags`.

## Flinging players safely

- Players start protected. A marked arena or a toggle opts in.
- While protected they cannot be grabbed, pushed by toys or ragdolled by others.
- Always give an escape: a button that frees you and a short immunity after.
- Never allow dragging others into closed private places or off the map for long.
- Room owners on private servers may turn rules on or off for their guests, who must still be able to leave.

## Content plan and progression

Open a new area and three toys at a time. Coins can come from play time, challenges such as "ring the bell with a thrown ball" checked by a server touch zone, and discovery badges for combinations. Do not reward harming another player.

## Server size and social play

Eight to sixteen players. Shared goals help: a domino run, a catapult contest, a tower that everyone keeps standing. Photo spots and a slow motion replay make moments worth sharing.

## Performance

- Cap assemblies, not only parts. Sleeping assemblies are cheap, so avoid things that never rest.
- Use collision groups so ragdoll limbs and debris do not collide with each other.
- Keep ragdolls of dummies on a limit and recycle the oldest.
- Destroy anything below the map.
- Watch the physics step time in the microprofiler.

## Controls and accessibility

- Touch: tap to grab, a throw button with charge, a drop button.
- Gamepad: right trigger grabs and throws, left trigger drops.
- Camera shake and flashes can be turned off.
- Outlines and sounds, not color alone, show what is grabbed.

## First three updates

1. Week 1: stability and cleanup, five toys.
2. Week 3: an arena with a simple contest.
3. Week 6: saved creations and a new interaction tag.

## Checklist

- [ ] Grabbing feels instant.
- [ ] Protected players cannot be moved.
- [ ] The server survives a full hour of spawning.
- [ ] Every player can clear their own toys.
- [ ] Nothing looks like real injury.

## Tuning the feel

Most of the fun sits in a few numbers: how stiff the drag is, how much a thrown toy spins, how bouncy floors are and how long a dummy stays limp. Put them in one module and change them while a friend plays. A heavy object should lag behind the hand a little, and a light one should snap to it. Watch for the moment people laugh and make that setting easy to reach again. If a toy only gets a reaction once, give it a second rule before adding a new toy.
