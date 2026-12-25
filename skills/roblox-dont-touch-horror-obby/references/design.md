# Do not make a mistake horror obbies: deeper design

## Temptations are the content

Each room should push the player toward breaking the rule while leaving an honest way through.

```luau
export type Temptation = "timer" | "narrow" | "surprise" | "partner" | "loot" | "maze"
export type Room = { id: number, temptation: Temptation, noiseScale: number, seconds: number?, item: string? }

local ROOMS: { Room } = {
	{ id = 1, temptation = "narrow", noiseScale = 0.5 },
	{ id = 2, temptation = "loot", noiseScale = 1, item = "Pebble" },
	{ id = 3, temptation = "timer", noiseScale = 1, seconds = 40 },
}

return ROOMS
```

| Temptation | Example in a stay-quiet game |
| --- | --- |
| Timer | A closing door makes you want to run |
| Narrow path | Small ledges ask for jumps, and landings are loud |
| Surprise | A toy starts playing when you pass |
| Partner | A friend is stuck and calling for help |
| Loot | A shiny item sits on a creaky floor |
| Maze | Hurrying saves time but wakes things |

## Distraction items

A thrown object is the best tool in this genre. The client sends only a target point; the server checks ownership, range and cooldown, then makes the noise there.

```luau
local lastThrow: { [Player]: number } = {}

local function validThrow(player: Player, from: Vector3, target: unknown): Vector3?
	if typeof(target) ~= "Vector3" or target ~= target then
		return nil
	end
	local count = tonumber(player:GetAttribute("Pebbles")) or 0
	if count < 1 or (target - from).Magnitude > 60 or os.clock() - (lastThrow[player] or 0) < 4 then
		return nil
	end
	lastThrow[player] = os.clock()
	player:SetAttribute("Pebbles", count - 1)
	return target
end

game:GetService("Players").PlayerRemoving:Connect(function(player)
	lastThrow[player] = nil
end)

return validThrow
```

## Co-op rescue

A caught player hangs or floats at a marked spot for 20 seconds. A teammate holds a proximity prompt to pull them out, which makes a small noise. If nobody comes, they return to the checkpoint. This keeps friends together without trapping anyone.

## Shared or private meters

Private meters are kind to strangers. A shared party meter creates shouting and laughter among friends. Offer shared only when the group chose to start together.

## About voice

Some games react to speaking. Voice is not available to every player and rules for it can change, so check the current [voice chat documentation](https://create.roblox.com/docs/chat/voice-chat) before designing around it, never require it to play, and do not record or store what anyone says.

## Monster states

Idle, listen, approach, strike, leave. Show each with a distinct sound. One large creature that visibly travels toward the loudest source is more frightening than many that appear from nowhere. Animate it on clients from a server position and state.

## Teaching the rule

The first room should let the player break the rule on purpose with nothing at stake. Put the meter on screen, a loose floorboard or shallow puddle in the doorway, and have the creature only look up. The second room adds the catch, close to a checkpoint. By the third, players know the sound, the color and the two-second warning, and every later room can lean on that knowledge.

## Content plan

| Release | Adds |
| --- | --- |
| Launch | 25 rooms, one creature, one ending |
| Week 2 | A secret route and badge |
| Month 1 | A new area where the rule bends, such as echoing halls |
| Season | Holiday dressing for the same rooms |

## Server size and social play

One to six per group, with parties entering together. Larger public servers work if each group has its own meter and creature. Turn off character collisions on narrow ledges.

## Performance

- The server only needs one overlap and one ray per player per check. Ten checks a second is plenty.
- Use flat water effects rather than terrain water if you only need the look.
- Limit dynamic lights and fog layers on phones.
- Reuse room modules and stream long maps.

## Touch, gamepad and access

Give a sneak button that caps speed, so touch players do not have to hold the stick half way. On gamepad, slight stick tilt and the sneak button should both work. Show every sound cue as an icon with a direction. Add settings for reduced flashing and screen shake. Fill in the maturity questionnaire honestly and say on the page if there are jump scares.

## First three updates

1. Retune the rooms where most catches happen.
2. A second item and one secret.
3. A new area with its own creature behavior.

## Checklist

- [ ] The rule fits in the title and the first room.
- [ ] Every catch has a warning and a visible cause.
- [ ] Each room can be crossed without breaking the rule.
- [ ] Voice is never required.
- [ ] Scares stay mild enough for your declared rating.
