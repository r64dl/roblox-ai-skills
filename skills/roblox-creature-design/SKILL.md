---
name: roblox-creature-design
description: Design monsters and creatures with strong silhouettes, unsettling proportions, readable materials and rig-ready anatomy. Use for horror enemies, bosses, pets or any non-human character.
license: MIT
metadata:
  category: art
---

# Creature design

## Start from behavior

Decide how it hunts, then let the body show it. A listener has a huge head and no eyes. A grabber has long arms. A sprinter has long shins and leans forward. Players should guess the danger from the shape.

## Proportions

Always model beside a gray block avatar, 5.5 studs tall. Measure in avatar heights:

| Feeling | Height | Change |
| --- | --- | --- |
| Uncanny | 1.1 to 1.4 | Almost human, one thing wrong |
| Stalker | 1.8 to 2.5 | Thin, stooped, long limbs |
| Brute | 2 to 3 | Heavy shoulders, small head |
| Boss | 4 and up | Simple shapes, a clear weak point |

**Break one or two human rules, not all of them.** Tricks that work:

- Arms that reach the knees or lower, with large hands.
- Neck carried forward, so that the head arrives first.
- A narrow waist under a wide rib cage.
- Long shins, and a heel lifted off the ground.
- Fewer fingers than expected. Three read better than five at a distance.
- One feature missing, or in the wrong place.

Stoop the back even in the neutral pose. A tall thing that must bend to look at you is worse than one standing straight. Check it fits: doors are 8 studs, so a 12-stud stalker needs a crouch or a route of its own.

## Silhouette and contrast

- One calm mass and one sharp detail. A plain, quiet surface makes the one dangerous feature look sharper.
- Gaps between the arms and the body, so that limbs read against a dark corridor.
- Asymmetry in one place: a lower shoulder, one longer arm, a broken horn.
- One object that does not belong, such as a bell, a key or a bandage, asks a question that players will try to answer.

## Surface

Two materials that differ in **roughness** as well as color:

| Area | Color | Roughness |
| --- | --- | --- |
| Dry area, such as skin, bark or cloth | Dull, low saturation | 0.7 to 0.9 |
| Wet, waxy or shell-like area | Darker and more saturated | 0.15 to 0.35 |
| Claws, teeth | Dark root, pale tip, or the reverse | 0.3 to 0.5 |

Wrinkles run **around** joints and **along** long bones. Put the strongest contrast at the head and hands, and let the legs fade. Keep patterns large, because fine noise turns to flicker at a distance.

## Keep it allowed

Roblox limits realistic gore, and blood affects who may play. Suggest horror through shape, sound and light: bark-like skin, wax, shell, ink, porcelain or shadow in place of open wounds. If there is blood, keep it unrealistic, small and declared in the content questionnaire. Check the current rules first.

## Ready to animate

- Budget: 5,000 to 10,000 triangles for a main monster, 1,500 to 3,000 for crowds. Spend them on the silhouette, hands and mouth.
- Extra edge loops at the shoulders, elbows, knees and jaw.
- Bones: root, hips, 2 or 3 spine, neck, head, **jaw**, full arms, two per finger, legs, foot. Add a bone to any loose part.
- Model in a relaxed A-pose. Bend elbows and knees slightly, so the rig knows which way they fold.
- Simple collision: one capsule-like box. Never collide with every finger.

## Movement sells it

- Idle: slow breathing, then one sudden small twitch every 4 to 7 seconds.
- Walk: head level and steady while the limbs do too much, or the reverse.
- Move at 12 to 15 frames per second on purpose, for an unnatural jerk. Keep the root smooth.
- Turn the head first, wait 0.2 seconds, then the body.
- Before an attack, freeze for 0.3 to 0.5 seconds. It is scarier, and fair.

Head tracking for a skinned or `Motor6D` rig, run on each client after the animation:

```luau
--!strict
local RunService = game:GetService("RunService")

local MAX_YAW, MAX_PITCH = math.rad(70), math.rad(35)

-- Turns the neck joint towards a target. Put it on the client, because it is only looks.
local function trackHead(neck: Motor6D, getTarget: () -> Vector3?): () -> ()
	local yaw, pitch = 0, 0
	local connection = RunService.PreSimulation:Connect(function(dt)
		local base = neck.Part0
		if not base then
			return
		end
		local goalYaw, goalPitch = 0, 0
		local target = getTarget()
		if target then
			local look = (base.CFrame * neck.C0.Rotation):PointToObjectSpace(target) - neck.C0.Position
			goalYaw = math.clamp(math.atan2(-look.X, -look.Z), -MAX_YAW, MAX_YAW)
			goalPitch = math.clamp(math.atan2(look.Y, math.sqrt(look.X ^ 2 + look.Z ^ 2)), -MAX_PITCH, MAX_PITCH)
		end
		local ease = 1 - math.exp(-6 * dt)
		yaw += (goalYaw - yaw) * ease
		pitch += (goalPitch - pitch) * ease
		neck.Transform *= CFrame.Angles(0, yaw, 0) * CFrame.Angles(pitch, 0, 0)
	end)
	return function()
		connection:Disconnect()
	end
end

return trackHead
```

This assumes the joint's axes follow the body: -Z forward, Y up. Many imported rigs differ, so swap the axes if the head tilts instead of turning.

## Check

- Show only its shadow. Is it frightening, and is it clear which way it faces?
- Look at it from 60 studs in the game's real lighting. What survives?
- Is there one feature people will draw or describe? If not, add contrast there and remove detail elsewhere.

## Related skills

`roblox-art-direction`, `roblox-enemy-ai`, `roblox-horror`, `roblox-animation`, `roblox-blender-pipeline`

## Official docs

- [Rigging and skinning](https://create.roblox.com/docs/art/modeling/rigging)
- [General specifications](https://create.roblox.com/docs/art/modeling/specifications)
- [Animation in Roblox](https://create.roblox.com/docs/animation)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
