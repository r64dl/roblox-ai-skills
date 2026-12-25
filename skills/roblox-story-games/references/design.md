# Story games: deeper design

## Scene data

Keep words and staging out of the director. A scene is a list of lines that clients play while the server waits a fixed time.

```luau
export type Line = { who: string, text: string, seconds: number, camera: string? }
export type Scene = { id: string, lines: { Line }, skippable: boolean }

local function length(scene: Scene): number
	local total = 0
	for _, line in scene.lines do
		total += line.seconds
	end
	return total
end

local function readingTime(text: string): number
	local _, spaces = string.gsub(text, " ", " ")
	return math.clamp(1 + (spaces + 1) * 0.35, 1.5, 6)
end

return { length = length, readingTime = readingTime }
```

Skip a scene when most of the party presses skip. The server decides, so everyone stays in step.

## Flags and endings

Choices set flags. The finale reads them. This gives several endings without branching the whole story.

```luau
type Flags = { [string]: boolean }

local function ending(flags: Flags, survivors: number): string
	if flags.foundDiary and not flags.openedDoor then
		return "Secret"
	elseif survivors == 0 then
		return "Lost"
	elseif flags.fedGuest then
		return "Friend"
	end
	return "Dawn"
end

return { ending = ending }
```

Branch for one or two beats and then rejoin. Every branch you keep separate doubles the work after it. Award a badge per ending so replaying has a record.

## Beat types

| Beat | Player verb | Use it for |
| --- | --- | --- |
| Gather | Carry | Teaching the map |
| Hide | Stay still and quiet | Tension |
| Chase | Run a marked route | A peak |
| Hold | Defend doors or lights | Teamwork |
| Search | Read and combine | Mystery |
| Choose | Vote | Ownership |
| Breathe | Eat, sit, explore | Before a turn |

Alternate loud and quiet. Two chases in a row tire people.

## Characters

Give each character one want, one habit and one voice on the page. A nervous neighbor who keeps offering soup is remembered. Let characters move while talking. A villain should be seen early, briefly, then held back.

## When someone falls

Offer a rescue by a teammate within a short window, then a return at the next checkpoint. Spectators can have a small job, such as turning on a light or leaving a mark, so they stay involved.

## Content plan

Finish chapter one to a high standard before starting two. A chapter of ten beats is a few maps' worth of work: models, animation, dialogue, testing. Set a release rhythm you can keep, such as a chapter each two or three months, and fill the gap with secrets and a harder mode. State clearly whether a chapter is a test version.

## Progression

- Badges for endings and hidden items.
- A lobby that changes as chapters release, with a journal of clues.
- Unlockable outfits from finishing, not only buying.
- Save which chapters are complete and which endings were seen.

## Social play and server size

Run the lobby as one place with party pads, and each story in a reserved server with the party list. Lobby servers of 20 to 50 keep pads moving. Handle a teleport that fails and a member who never arrives. Matchmade strangers need a ping and clear markers so they can help without talking.

Scares, violence and serious themes affect your content maturity answers. Check `roblox-content-policy` and write villains that fit your stated audience. Keep real tragedies out.

## Performance

- Stream the map and preload only the next beat's sounds and animations.
- Animate crowds and set dressing on clients.
- Remove finished areas or move them away to free memory.
- Keep one path-finding hunter rather than many.

## Controls and accessibility

- One interact button, plus run and hide.
- Skip and replay of the last line.
- Text size setting and speaker names on subtitles.
- A warning and a toggle for flashes, shake and sudden loud sounds.
- Gamepad selection on vote buttons.

## First three updates

1. Week 1: the beat where parties leave, bugs that block progress, clearer markers.
2. Week 3: a secret ending and a harder mode.
3. Week 6: a side story or the next chapter teaser with a playable scene.

## Checklist

- [ ] Every beat can finish with one player left.
- [ ] No beat depends on a part that can be lost.
- [ ] Late joiners see the current job.
- [ ] Subtitles cover all voiced lines.
- [ ] The ending shown matches the flags.
