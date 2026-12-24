---
name: roblox-animation
description: Create, load, play and blend animations for characters, NPCs and tools, with events and priorities. Use when animations do not play, loop wrongly or need gameplay timing.
license: MIT
metadata:
  category: characters
---

# Animation

```luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local function loadTracks(character: Model, animations: { [string]: Animation }): { [string]: AnimationTrack }
	local humanoid = character:WaitForChild("Humanoid") :: Humanoid
	local animator = humanoid:WaitForChild("Animator") :: Animator
	local tracks = {}
	for name, animation in animations do
		tracks[name] = animator:LoadAnimation(animation)
	end
	return tracks
end

local function playSwing(tracks: { [string]: AnimationTrack }, onHitFrame: () -> ())
	local swing = tracks.Swing
	swing.Priority = Enum.AnimationPriority.Action
	local connection = swing:GetMarkerReachedSignal("Hit"):Connect(onHitFrame)
	swing.Ended:Once(function()
		connection:Disconnect()
	end)
	swing:Play(0.1, 1, 1.2) -- fade time, weight, speed
end

print(loadTracks, playSwing, ReplicatedStorage)
```

## Rules

- Load each animation once per character and reuse the track. Loading on every swing leaks, and there is a limit of 256 tracks per Animator.
- For player characters, play on the owning client. It replicates to everyone. For NPCs, play on the server, or on clients for large crowds.
- The `Animator` must be created by the server for replication to work.
- Priorities from low to high: `Core`, `Idle`, `Movement`, `Action`, `Action2` to `Action4`.
- Use markers for hit frames and footsteps rather than guessing with `task.wait`. Damage must still be decided by the server.
- Preload important ones with `ContentProvider:PreloadAsync`.

## It does not play

1. Is the animation owned by the game's owner (the user or the group)? This is the most common cause. Look for a permission error in Output.
2. Does the rig match? An R6 animation does not work on R15.
3. Is something with higher priority covering it?
4. For custom rigs, are the parts joined with `Motor6D` or bones, and named as in the animation?
5. Are those parts anchored? Anchored limbs do not animate.

## Change default movement

Edit the IDs inside a copy of the default `Animate` script in `StarterCharacterScripts`. For layered logic, use Animation Graphs, which blend clips from parameters instead of scripted `Play` and `Stop` calls.

## Related skills

`roblox-procedural-animation`, `roblox-melee-combat`, `roblox-debugging`

## Official docs

- [Use animations](https://create.roblox.com/docs/animation/using)
- [Animation events](https://create.roblox.com/docs/animation/events)
- [Animation Editor](https://create.roblox.com/docs/animation/editor)
- [Animation Graph Editor](https://create.roblox.com/docs/animation/graph-editor)
