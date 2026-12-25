# Showcases: deeper design

## Plan areas as data

Write each area down before building. The same table drives sound, lighting and the journal.

```luau
export type Area = {
	name: string,
	ambientSound: string,
	clockTime: number,
	fogDistance: number,
	viewpoints: { string },
}

export type Secret = { id: string, area: string, hint: string }
```

## Changing mood by place

Lighting is shared in the data model, but a LocalScript can change it for one viewer. Tween toward the area's values when the visitor crosses its boundary.

```luau
local Players = game:GetService("Players")
local Lighting = game:GetService("Lighting")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local zones = workspace:WaitForChild("MoodZones")
local currentZone: BasePart? = nil

local function contains(part: BasePart, position: Vector3): boolean
	local offset = part.CFrame:PointToObjectSpace(position)
	return math.abs(offset.X) <= part.Size.X / 2
		and math.abs(offset.Y) <= part.Size.Y / 2
		and math.abs(offset.Z) <= part.Size.Z / 2
end

while true do
	task.wait(0.25)
	local character = player.Character
	if not character then
		continue
	end
	local position = character:GetPivot().Position
	for _, zone in zones:GetChildren() do
		if zone:IsA("BasePart") and zone ~= currentZone and contains(zone, position) then
			currentZone = zone
			local clock = zone:GetAttribute("ClockTime")
			if typeof(clock) == "number" then
				TweenService:Create(Lighting, TweenInfo.new(4), { ClockTime = clock }):Play()
			end
			break
		end
	end
end
```

Crossfade two sounds the same way. Put zone borders inside doorways or around corners, where a change feels natural.

## Composition

- Give each view a foreground, a middle and a far shape.
- Pick three or four main colors per area, and one accent for things to approach.
- Repeat a modular kit, then break the repetition in a few chosen places.
- Put your finest detail at eye height near paths and seats.

## Photo mode

Hide the interface, offer a free camera with a distance limit from the character, a field of view slider and two or three filters made with post effects. Restore everything when it closes, including after death. Keep the camera from passing into unbuilt space.

## Performance budget

Set limits before you fill the world, then measure with the developer console and MicroProfiler.

| Item | Habit |
| --- | --- |
| Meshes | Reuse the same mesh and texture ids |
| Textures | Small maps for small objects |
| Lights | Shadows only on the few lights that matter |
| Transparency | Avoid stacked glass and foliage cards |
| Parts | Anchor everything, turn off collision and touch on decoration |
| Distance | Turn on streaming, keep far skyline models persistent and simple |

## Sound

Use a quiet bed for each area, spot sounds on objects and rare one-off events such as a distant bell. Silence is a tool. Offer separate music and ambience sliders.

## Reasons to return

A journal, seasonal dressing, a new wing every month or two and secrets that depend on time of day. Let players sit together. A visitor who brings a friend to a favorite bench is the best advertisement a showcase has.

## Small interactions

Visitors like to touch things that answer: a lamp that switches on, a bell that rings, a door that opens onto a tiny room, paper boats that can be set on water. Keep them harmless and local. Where everyone should see the change, the server owns the state, checks distance with the prompt and resets it after a while. Where it is only atmosphere, run it on the client and save the network traffic.

## Guiding without arrows

| Tool | How it leads |
| --- | --- |
| Brightest point | Eyes go to light first |
| Path material | A change in ground shows the way |
| Framed opening | An arch or gap makes a target |
| Moving thing | A bird or lantern pulls attention |
| Sound | Water or music heard before it is seen |

Watch a newcomer without speaking. Note where they stop, where they turn back and what they never find, then adjust light before adding signs.

## Museum and study variants

Give each exhibit one short label with a title and one fact you have checked, readable on a phone from two steps away. A guided path with an optional free wander suits most visitors. Credit collaborators and sources in a visible place.

## Controls and accessibility

Walking is enough on every device. Offer a walk and stroll toggle, adjustable camera motion, a brightness boost for dark areas, captions for important sounds and a warning for flashing or motion-heavy rooms. Keep interaction prompts large and reachable.

## First three updates

1. Performance and lighting fixes from real devices.
2. One new area with its own sound and three viewpoints.
3. Photo mode filters and a seasonal variant.

## Checklist

- [ ] The first view would make a good thumbnail.
- [ ] A phone holds a steady frame rate everywhere.
- [ ] Every viewpoint is reachable without tools.
- [ ] Nothing important depends on color or sound alone.
- [ ] All models, images and audio are yours or licensed.
