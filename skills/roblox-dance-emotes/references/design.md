# Dance hangouts: deeper design

## Dance config

Keep one shared list so the menu, the server and the client agree. Store the loop length, because the client needs it to seek.

```luau
export type Dance = {
	key: string,
	name: string,
	group: string,
	animationId: string,
	loopSeconds: number,
	unlock: "free" | "earned" | "pass",
}
```

## The client half of syncing

Put this in a LocalScript in StarterCharacterScripts. It plays only on your own character, and Roblox replicates your animations to others.

```luau
local Players = game:GetService("Players")

local player = Players.LocalPlayer
local character = player.Character or player.CharacterAdded:Wait()
local humanoid = character:WaitForChild("Humanoid") :: Humanoid
local animator = humanoid:WaitForChild("Animator") :: Animator

local tracks: { [string]: AnimationTrack } = {}
local current: AnimationTrack? = nil

local function refresh()
	if current then
		current:Stop(0.2)
		current = nil
	end
	local id = player:GetAttribute("DanceId")
	local startedAt = player:GetAttribute("DanceStart")
	if typeof(id) ~= "string" or typeof(startedAt) ~= "number" then
		return
	end
	local cached: AnimationTrack? = tracks[id]
	if not cached then
		local animation = Instance.new("Animation")
		animation.AnimationId = id
		local loaded = animator:LoadAnimation(animation)
		loaded.Looped = true
		tracks[id] = loaded
		cached = loaded
	end
	local track = cached :: AnimationTrack
	current = track
	track:Play(0.2)
	if track.Length > 0 then
		track.TimePosition = (workspace:GetServerTimeNow() - startedAt) % track.Length
	end
end

player:GetAttributeChangedSignal("DanceStart"):Connect(refresh)
player:GetAttributeChangedSignal("DanceId"):Connect(refresh)
refresh()
```

A track that has not finished loading reports a length of zero. Preload the favorites when the menu opens, and seek again once the length is known. Stop the dance when the player walks, or blend it under walking if your animations allow it.

## Formations

A studio version lets a host place a group in shapes. Treat a formation as offsets from the host, never as teleports of other players without consent.

```luau
local function formationSpots(kind: string, count: number, spacing: number): { Vector3 }
	local spots: { Vector3 } = {}
	for i = 1, math.clamp(count, 0, 30) do
		if kind == "line" then
			table.insert(spots, Vector3.new((i - (count + 1) / 2) * spacing, 0, 4))
		elseif kind == "vee" then
			local side = if i % 2 == 0 then 1 else -1
			local rank = math.ceil(i / 2)
			table.insert(spots, Vector3.new(side * rank * spacing, 0, rank * spacing))
		else
			local angle = (i - 1) / count * math.pi * 2
			table.insert(spots, Vector3.new(math.cos(angle), 0, math.sin(angle)) * spacing * 2)
		end
	end
	return spots
end

return formationSpots
```

Show each spot as a glowing footprint and let players walk onto it. They choose to join, and nobody is yanked around.

## Random play and battles

For random play, the server picks a clip and a server time. Every client starts the sound from that time. Keep answers on the server until the round closes, and reveal them with the song name. For battles, give each side 15 to 20 seconds, then a short vote. Count one vote per viewer, do not let duelists vote, and show the result without mocking the loser.

## Content plan

| Group | Examples of feeling | Launch count |
| --- | --- | --- |
| Chill | Sways and nods for talking | 8 |
| Party | Big arm moves | 10 |
| Partner | Two-person routines, both must accept | 6 |
| Group | Moves that look best in a line | 8 |
| Poses | Held frames for screenshots | 10 |

Add a few each week. A small steady drop gives people a reason to open the list again.

## Progression

Keep it light. Earn coins for time danced with at least one other player, and spend them on trails, floor effects and titles. Daily goals such as syncing with three different people push players to meet. Never make idle time the best income.

## Server size and social play

Twenty to forty players suits a club. Above that, voices of animation and chat blur together. Offer private servers for dance groups that rehearse. Respect blocks: a blocked player should not be able to follow. Add a NoFollow toggle and remember it.

## Performance

- Cap visible particle effects per floor and let players hide others' effects.
- Animate floor lights on the client from the same server clock as the music.
- Load animations on demand and keep a small cache.
- Above about 30 dancers, check the frame rate on the oldest phone you support.

## Controls

- Touch: a single emote button, a wheel with six favorites, the full list behind it.
- Gamepad: one bumper opens the wheel, the stick picks, the same button stops.
- Keyboard: number keys for the first favorites and a key for the menu.

## Accessibility

Offer a reduced flashing mode, separate music and effect sliders, large text in the list and a visual beat pulse for players without sound.

## First three updates

1. Week 1: search fixes, a new dance group and better sync on slow phones.
2. Week 3: partner dances with accept and decline.
3. Week 6: a hosted stage with formations and a weekly showcase slot.

## Checklist

- [ ] Every animation and song is yours or licensed for this use.
- [ ] Late joiners are in step.
- [ ] Players can refuse followers and stop at any time.
- [ ] No paid wall between a new player and dancing with others.
