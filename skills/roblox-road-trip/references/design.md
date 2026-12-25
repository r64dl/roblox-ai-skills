# Road trips: deeper design

## Data model

Separate the run, which dies when the server closes, from the profile, which is saved.

```luau
export type PartSlot = "Engine" | "FrontLeft" | "FrontRight" | "RearLeft" | "RearRight" | "Battery"

export type CarRun = {
	fuel: number,
	oil: number,
	heat: number,
	odometer: number,
	parts: { [PartSlot]: number }, -- condition 0 to 100, nil when missing
	cargo: { string },
}

export type RoadProfile = {
	version: number,
	tickets: number,
	bestDistance: number,
	unlockedKits: { [string]: boolean },
	paint: string,
	landmarks: { [string]: boolean },
}

return {}
```

Pay the permanent currency by landmark reached, not by minutes online, so idling in a parked van earns nothing.

## Building the road

Make the road from prefab segments, each with a `Start` and `Finish` attachment. Keep three segments ahead of the car and two behind. Pick from a deck without repeats, and place a stop every third to fifth segment.

```luau
local ServerStorage = game:GetService("ServerStorage")
local folder = ServerStorage:WaitForChild("RoadSegments")

local function placeAfter(previous: Model, rng: Random): Model?
	local choices = folder:GetChildren()
	if #choices == 0 then
		return nil
	end
	local template = choices[rng:NextInteger(1, #choices)]
	local finish = previous:FindFirstChild("Finish", true)
	local nextSegment = template:Clone() :: Model
	local start = nextSegment:FindFirstChild("Start", true)
	if not finish or not finish:IsA("Attachment") or not start or not start:IsA("Attachment") then
		nextSegment:Destroy()
		return nil
	end
	local offset = nextSegment:GetPivot():ToObjectSpace(start.WorldCFrame)
	nextSegment:PivotTo(finish.WorldCFrame * offset:Inverse())
	nextSegment.Parent = workspace
	return nextSegment
end

return placeAfter
```

Before removing an old segment, check that no player or cargo is inside its bounds. Very long straight runs carry players far from the world origin, where physics and rendering lose precision. Either end the journey before that matters, curve the road back over unloaded ground, or move to a new place for each chapter (`roblox-teleport-matchmaking`). Test the farthest point you allow.

## A second system: heat and needs

Heat gives a reason to slow down that fuel does not. Raise it with speed and weight, lower it when parked, and let water from a stop cool it. Show steam before it fails. Hunger works the same way for people: it should ask for a short shared break, not punish anyone who forgot.

## Choosing threats

| Threat | Pressure it creates |
| --- | --- |
| Night | Hurry to a safe stop or keep driving blind |
| Slow creatures at stops | Search fast, post a lookout |
| Storm | Reduced view, slippery road |
| Something following | Every stop costs time |

Use one main threat. For a horror version, set content maturity answers honestly and read `roblox-content-policy`. A cozy version can have no danger at all, with postcards, photos and decorating as goals.

## Content plan

Launch with 10 road segments, 6 stop buildings, 3 weathers, 3 landmarks and 1 ending. Each landscape needs a new ground color, one new hazard (mud, ice, a rope bridge) and one item found nowhere else. Secrets are cheap and strongly shared: a locked shed, a radio station that reads coordinates, a rare car shell.

## Progression

Keep runs fair and let profile unlocks add choices: a mechanic kit that repairs faster, a cook kit that stretches food, a driver kit with a map. Avoid unlocks that add so much damage or fuel that the first hour of road no longer matters.

## Server size and social play

Four to eight players to one vehicle feels best. Larger places need several vehicles or a bus. Start runs from a lobby where friends gather, and let a latecomer appear inside the car. Add vote-to-kick from a seat only with care, and never let one player destroy the car alone.

## Performance

- Unanchored cargo is the main cost. Weld stowed items to the car and set them massless.
- Destroy segments instead of hiding them, and disconnect their scripts (`roblox-events-cleanup`).
- Turn on instance streaming, and keep the whole car as one model that arrives together.
- Animate distant scenery and creatures on the client.

## Touch and gamepad

On touch, give large left and right buttons plus gas and brake, and one context button for enter, pick up and repair. On gamepad use triggers for speed and one face button for context. Carried items should not block the view.

## Accessibility

Offer a steady camera option inside the moving car to reduce motion sickness. Pair warning lights with sounds and short words. Subtitle radio messages.

## First three updates

1. Handling fixes, two new stops, and a way to recover a flipped car.
2. A second landscape with its own hazard and landmark.
3. A new vehicle type that changes roles, such as a truck with a trailer.

## Checklist

- [ ] Four new players leave the garage within three minutes.
- [ ] Running out of fuel has at least one way back.
- [ ] Every passenger has something to do while moving.
- [ ] Nothing important unloads while someone is using it.
- [ ] A run that ends shows distance, landmarks and the next unlock.
