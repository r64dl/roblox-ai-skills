---
name: roblox-audio
description: Add music, sound effects, 3D audio, mixing, ducking and the modular audio objects. Use for soundtracks, footsteps, ambience, voice effects or sounds that are too loud or do not play.
license: MIT
metadata:
  category: audio-visual
---

# Audio

## Which system

- `Sound` with `SoundGroup`: simple and fine for most games.
- Modular audio (`AudioPlayer`, `AudioEmitter`, `AudioListener`, `Wire`, effects, `AudioDeviceOutput`): use for routing, live analysis, voice effects or custom mixes.

## Where it is heard

A `Sound` parented to a `BasePart` or `Attachment` is 3D. Anywhere else, such as `SoundService`, it plays at the same volume for the listener. Control distance with `RollOffMinDistance`, `RollOffMaxDistance` and `RollOffMode`.

```luau
-- Client: music crossfade plus effects that never sound identical
local SoundService = game:GetService("SoundService")
local TweenService = game:GetService("TweenService")

local function group(name: string, volume: number): SoundGroup
	local new = Instance.new("SoundGroup")
	new.Name = name
	new.Volume = volume
	new.Parent = SoundService
	return new
end

local music, effects = group("Music", 0.5), group("Effects", 1)
local current: Sound?

local function playMusic(assetId: string)
	local previous = current
	local sound = Instance.new("Sound")
	sound.SoundId, sound.Looped, sound.Volume, sound.SoundGroup = assetId, true, 0, music
	sound.Parent = SoundService
	sound:Play()
	current = sound
	TweenService:Create(sound, TweenInfo.new(1.5), { Volume = 1 }):Play()
	if previous then
		local fade = TweenService:Create(previous, TweenInfo.new(1.5), { Volume = 0 })
		fade.Completed:Once(function()
			previous:Destroy()
		end)
		fade:Play()
	end
end

local function playAt(template: Sound, parent: Instance)
	local sound = template:Clone()
	sound.PlaybackSpeed = 0.93 + math.random() * 0.14
	sound.SoundGroup = effects
	sound.PlayOnRemove = false
	sound.Parent = parent
	sound:Play()
	sound.Ended:Once(function()
		sound:Destroy()
	end)
end

print(playMusic, playAt)
```

## Mix

- Rough levels: music 0.3 to 0.5, ambience 0.2 to 0.4, effects 0.5 to 1, UI 0.3 to 0.5.
- Duck the music by about 40% during speech or a boss roar.
- Limit copies of the same sound to 3 to 5 at once.
- Players must be able to mute music separately. Many listen to their own.

## Silent?

- Permission: private audio must be owned by, or shared with, the game. This is the usual cause.
- Wrong place: a sound in `ServerStorage` or `ReplicatedStorage` cannot be heard.
- Played by the server before the client loaded it. Preload it, or play on the client.
- Copyright: use only audio you own or have rights to, such as tracks from the Creator Store.

## Related skills

`roblox-vfx`, `roblox-settings-menu`

## Official docs

- [Sound](https://create.roblox.com/docs/sound)
- [Audio](https://create.roblox.com/docs/audio)
- [Audio objects](https://create.roblox.com/docs/audio/objects)
- [Sound groups](https://create.roblox.com/docs/sound/groups)
