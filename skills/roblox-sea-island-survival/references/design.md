# Island, raft and one block: deeper design

## Data model

```luau
export type Cell = { kind: string, x: number, z: number, level: number, hp: number }

export type Phase = {
	name: string,
	harvestsNeeded: number,
	drops: { [string]: number },
	visitor: string?,
}

export type Saved = {
	version: number,
	cells: { Cell },
	stored: { [string]: number },
	harvests: number,
}

local function phaseFor(phases: { Phase }, harvests: number): Phase
	local current = phases[1]
	for _, phase in phases do
		if harvests >= phase.harvestsNeeded then
			current = phase
		end
	end
	return current
end

return { phaseFor = phaseFor }
```

Save grid cells and counts. A saved base of a few hundred cells is small; a saved list of part CFrames is not. Cap levels and cells so saves stay well within data limits (`roblox-datastores`).

## One block variant

The block is a timeline. Each phase changes its drops and may send a visitor, such as an animal or a monster. Guarantee the materials needed for the next step by placing them at fixed harvest counts, and use chance only for extras. Show progress to the next phase. Guard the edge: give a small starting platform so a new player does not fall on the first hit.

## Raft variant

Debris moves past the raft. The simplest version spawns items on the server upstream, gives each a start time and velocity, and lets clients animate them. When a player uses a hook, the server computes where the item should be now and accepts the catch if it is close enough. Keep the raft itself anchored and move the sea.

## Island variant

Hand build the island with regions: beach, jungle, cave, peak. Lock later regions behind a crafted tool. The escape needs several parts found in different places, then a last stand while it is prepared. Randomize loot, not geography.

## Needs

Pick one main need. Water on a salt sea is a natural first puzzle: cup, purifier, then rain collector. Each upgrade should remove a chore, so veterans spend time on new problems. A need at zero should slow the player or drain health gently, never kill instantly.

## Threats and events

| Event | Effect | Answer |
| --- | --- | --- |
| Shark or sea beast | Bites an edge tile | Poke it, reinforce edges |
| Storm | Loose items wash away | Storage, walls |
| Night visitors | Climb aboard | Light and weapons |
| Trader boat | Swaps goods | Save a surplus |
| Wreck or island | Loot with risk | Anchor and explore |

Announce every event early. Alternate danger and gifts.

## Content plan

Launch with 8 materials, 20 recipes, 5 building pieces per tier, two threats and one ending. A recipe book that shows unknown items as silhouettes pulls players forward.

## Server size and social play

One to eight on a shared base, or private bases in a larger server. Let the owner set who may build, break and take. Visiting is a good reward for builders. If rafts can raid each other, make it a chosen mode with a shield for newcomers.

## Saving and ownership

For building versions, the base is the thing players care about most. Save it after meaningful changes and when the owner leaves, with retries, and never overwrite a full base with an empty one after a failed load. Keep one backup copy. Show visitors whose base they are on. When a friend adds materials or builds, decide clearly that the result belongs to the owner and say so on the permission screen (`roblox-player-data`).

## Performance

- Merge floor tiles visually where possible and keep parts anchored.
- Stack dropped items and remove old ones.
- Animate waves and debris on the client.
- Use simple collision on decorations.
- Turn on streaming for wide seas (`roblox-streaming`).

## Touch and gamepad

One harvest button that repeats on hold. A build mode with a cell cursor, rotate and confirm buttons. On gamepad, move the cursor with the D-pad and confirm with A.

## Accessibility

Placement validity by icon and outline as well as color, meters with numbers, captions for creature sounds and reduced camera sway on water.

## First three updates

1. Week 1: smooth the first ten minutes and fix lost saves before anything else.
2. Week 3: one new region or phase with two recipes.
3. Week 6: decorations and visiting friends.

## Checklist for a designer

- [ ] A new player places a tile in the first minute.
- [ ] Falling in is a setback, not the end.
- [ ] Key materials do not depend on luck alone.
- [ ] Permissions stop griefing.
- [ ] A long session stays smooth.
