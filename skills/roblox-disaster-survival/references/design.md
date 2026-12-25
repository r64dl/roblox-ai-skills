# Disaster survival: deeper design

## Hazards ask different questions

| Hazard | Right answer | Warning | Twist for later |
| --- | --- | --- | --- |
| Flood | Climb | Bubbling drains | Water drains and returns |
| Hail | Get under a roof | White sky | Roofs crack over time |
| Strong wind | Get behind a wall | Flags snap | Direction changes |
| Quake | Leave buildings | Rumble, swinging signs | Aftershocks |
| Lightning | Stay low, away from poles | Static crackle | Marked strike circles |
| Lava | Climb and keep moving | Glowing cracks | Platforms sink |

Put at least one pair of opposites in the game early, so players must read the warning instead of running to the same roof.

## Data and map contract

```luau
export type MapInfo = {
	name: string,
	groundY: number,
	allows: { string }, -- hazard names this map was tested with
	size: "small" | "large",
}

local function choose(maps: { MapInfo }, hazard: string, players: number, rng: Random): MapInfo?
	local fitting: { MapInfo } = {}
	for _, map in maps do
		local rightSize = if players > 10 then map.size == "large" else true
		if rightSize and table.find(map.allows, hazard) then
			table.insert(fitting, map)
		end
	end
	if #fitting == 0 then
		return nil
	end
	return fitting[rng:NextInteger(1, #fitting)]
end

return { choose = choose }
```

Keep maps in `ServerStorage`, clone one into the workspace and destroy it after the round. Give each a ground height attribute and spawn points. The `allows` list stops a flood on a flat map with nowhere to go.

## Destruction that stays cheap

- Break buildings along planned joints. Unanchor a section, not every brick.
- Cap loose parts, and remove debris after a few seconds.
- Do visual shards on the client only.
- Keep the parts that form the safe answer sturdy until the hazard clearly attacks them.
- Set network ownership deliberately for moving objects that can hit players (`roblox-network-ownership`).

## Build to survive variant

Players get a plot and a block budget, build during a timer, then the wave comes. The server stores each block with a material and health and applies damage on the hazard tick to exposed outer blocks. Saved builds should be a list of grid cells and material ids, reloaded through the same placement checks (`roblox-placement-system`).

## Run from the wave variant

A long corridor with loot farther out and safe pits along the way. The wave comes on a visible cycle. Deeper zones pay more, so greed makes the drama. Validate pickups and banking on the server, and check player speed, since this version invites speed cheats.

## Progression

Survival counts, a streak, and coins even for a brave loss. Spend on gear, trails and block skins. Show the streak above heads for bragging, and never make it the only goal, or one bad round ends a session. Badges for surviving each hazard teach the full list (`roblox-badges`).

## Server size and social play

Fifteen to thirty players make a lively island. Add small helpful verbs: pull a friend up, share a balloon, hold a door. Pushing is funny for some and miserable for others, so test it and consider private server settings.

## Performance

- One large water part moved on the client beats many small ones.
- Pool rain and hail emitters around the camera only.
- Preload the next map during the intermission.
- Watch memory across twenty rounds in a row for leaks (`roblox-memory-leaks`).

## Telling the story of a round

End each round with a five second summary: the hazard, who lasted and one spot that stayed safe. Losing players learn a route for next time, and survivors get a moment to be seen. Keep a short history of recent hazards on the lobby wall, so the group can guess what has not appeared lately and argue about it.

## Touch and gamepad

The base controls are enough. Keep any gear button large and near the jump button. Climbing with ladders and wide ledges works far better on touch than tiny jumps.

## Accessibility

Captions for sirens, icons for every hazard, a shake and flash toggle, and water and lava that differ in shape and motion as well as color.

## First three updates

1. Week 1: fix unbeatable spots and the hazard that ends rounds too fast.
2. Week 3: two maps and one hazard with a new answer.
3. Week 6: hard mode with two hazards at once.

## Checklist for a designer

- [ ] Every warning can be understood with sound off.
- [ ] Every hazard is survivable on every allowed map.
- [ ] A new player knows why they lost.
- [ ] Eliminated players have something to watch.
- [ ] The server stays smooth in the worst round.
