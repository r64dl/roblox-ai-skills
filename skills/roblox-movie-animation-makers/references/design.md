# Movie makers: deeper design

## Playback

Interpolate between the keys around the current time. Run it on each viewer's client with a shared start time.

```luau
export type Key = { time: number, cframe: CFrame }

local function sample(keys: { Key }, t: number): CFrame?
	if #keys == 0 then
		return nil
	end
	if t <= keys[1].time then
		return keys[1].cframe
	end
	for i = 2, #keys do
		local b = keys[i]
		if t <= b.time then
			local a = keys[i - 1]
			local alpha = (t - a.time) / math.max(b.time - a.time, 0.001)
			return a.cframe:Lerp(b.cframe, alpha)
		end
	end
	return keys[#keys].cframe
end

return sample
```

Actors are anchored rigs moved with `PivotTo`. For walking or dancing, store action keys, such as `{ time = 2, action = "Wave" }`, and play your own animation tracks at those moments. Full joint posing is a later feature, not a launch one.

## Saving

A data store cannot hold a CFrame directly. Convert each key to numbers, round them and cap the total size before writing.

```luau
local function pack(time: number, cframe: CFrame): { number }
	local x, y, z = cframe:ToOrientation()
	local p = cframe.Position
	local function r(n: number): number
		return math.round(n * 100) / 100
	end
	return { r(time), r(p.X), r(p.Y), r(p.Z), r(x), r(y), r(z) }
end

local function unpackKey(data: { number }): (number, CFrame)
	local position = Vector3.new(data[2], data[3], data[4])
	return data[1], CFrame.new(position) * CFrame.fromOrientation(data[5], data[6], data[7])
end

return { pack = pack, unpackKey = unpackKey }
```

Give every file a `version` number so old films still load after you add features.

## Editing comfort

Undo and redo as a list of small changes, capped at about 50. Copy a keyframe, nudge it, and preview the pose ghost before and after. Autosave every minute and when the editor closes. Templates are saved projects with empty casting slots that players fill with their avatar.

## Captions and sharing

Filter text on the server with TextService for the viewers who will read it, and keep the original only for the author to edit. Filter titles too. If filtering fails, show nothing.

A public gallery needs more care than the editor: report on every film, a hide-creator button, a review queue for reported items and removal tools for your moderators. Combinations of poses and props can be inappropriate even when every part is fine, so limit prop choices and keep body poses within sensible ranges. Start with server-only showings and add global sharing after you can moderate it.

## Theater

A queue of at most a few films per player, a skip vote, and seats that face the screen or stage. The server announces which film and when it started. Viewers may leave at any time and keep control of their camera if they choose.

## Progression

Unlock sets and props by finishing clips and by trying features, such as using a camera move. Weekly themes give blank-page players a prompt. Feature films by a simple vote with one choice per account, and rotate so newcomers get seen.

## Server size and performance

Eight to twenty players. Only render actors for the stage you are on. Clamp particle effects per scene. Send project data once when playback starts, not every frame.

## Templates and onboarding

The template list is where most players will live, so treat it as the main content. Each template has a cast size, a length, a camera already placed and one or two blank captions. Good starters are a surprise entrance, a chase, a slow reaction and a group pose. Write them yourself and keep them kind: the joke should not depend on humiliating a player who is cast without being asked. When a template casts another player in the server, ask them first and let them decline.

The first session should go: pick a template, choose yourself, press play, change one caption, press play again. Show the timeline only after that.

## The studio variant

A studio tycoon skips manual keyframes. The player picks genre, script, cast and effects budget, waits a short production time and reads reviews. Make results explainable, with each review naming one choice that helped or hurt, and let a flop still pay enough to try again.

## Controls and accessibility

- Touch: tap an actor, drag on the floor to move, two buttons to rotate.
- Gamepad: bumpers step through keys, stick moves the actor, triggers change time.
- Keyboard: space to play, arrows to step.
- Offer large timeline handles, captions on by default and reduced camera shake.

## First three updates

1. Undo fixes, more templates and clearer onboarding.
2. A new set and action pack.
3. Weekly theme and a server film festival.

## Checklist

- [ ] First clip in two minutes without reading.
- [ ] All text filtered for viewers.
- [ ] Limits enforced on the server.
- [ ] Saved files stay small and versioned.
- [ ] Report and hide exist before public sharing.
