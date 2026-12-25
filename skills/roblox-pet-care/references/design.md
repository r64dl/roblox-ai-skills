# Pet care: deeper design

## Saved shape

```luau
export type SavedPet = {
	uid: string,
	kind: string,
	nickname: string,
	growth: number,
	needs: { [string]: { value: number, at: number } },
	outfit: { string },
}

export type Save = {
	version: number,
	coins: number,
	pets: { SavedPet },
	active: string?,
	furniture: { [string]: number },
}

local STAGES = { 0, 12, 40, 100 }

local function stageFor(growth: number): number
	local stage = 1
	for index, needed in STAGES do
		if growth >= needed then
			stage = index
		end
	end
	return stage
end

return { stageFor = stageFor }
```

Give every pet a unique id from the server, so trades move one exact animal. Store the raw nickname and filter it each time you show it to others, because filter results depend on who is looking (`roblox-text-filtering`).

## Making a pet feel alive

Reactions matter more than numbers. Build a small list and play them often.

| Moment | Reaction |
| --- | --- |
| Owner returns | Runs over and hops twice |
| Fed | Chews, then a happy shake |
| Washed | Bubbles, then shakes water off |
| Left idle | Sniffs, naps or chases its tail |
| Another pet nearby | They greet |

Drive these on the client from a few server facts. A pet that looks at its owner when they stop walking costs almost nothing and is remembered.

## Care stations as places

Each station should be somewhere players like to stand together. A wash house with four tubs lets friends bathe pets side by side. A ball field turns play into a small game: throw, the pet fetches, the throw counts when the server sees the player at the field and the cooldown has passed. A nap corner with soft light gives quiet players a spot to chat. Place stations close to homes and the hub so the walk is part of the pleasure and never a tax. If the game has a clinic, make a visit cozy: a check up, a sticker and a happy tail, with no injuries to look at.

## Following

Each client moves every visible pet toward a spot behind its owner with `CFrame:Lerp` each frame and a raycast to find the floor. The server replicates only which pet is out. Skip animation for distant pets, and let players hide others' pets.

## Growth that is worth it

Each stage should change the outline, not only the size, and unlock one behavior: a trick, a ride seat, a voice. Adults stay useful by helping: fetching, greeting visitors or being a model for outfits. Let a player keep a baby form as a look if they like it.

## Trading safety

Trading is where children get hurt. Require both sides to confirm twice, lock the offer after any change for several seconds, show a full list before the swap, move everything in one server operation and keep a history. Forbid trading new accounts' starter pets. Never let chat promises count: only what is in the window moves.

## Social play

Playdates, pet shows with rotating judges and a shared garden give friends things to do. Vote by category, such as best hat, so more pets win something. A vet or groomer job lets one player care for another's pet with that player's permission.

## Server size and performance

Twenty to thirty five players with one pet out each is comfortable. Keep pet meshes light, share materials and cull name tags by distance. Homes are costly: load an interior only when someone enters.

## Devices and accessibility

One large button does the contextual care action, mapped to a face button on gamepad. Pair every need color with an icon. Give sound cues a visual echo.

## Homes and decoration

A home gives coins somewhere to go. Start every player with a small room that already holds a bed and a bowl, so care works there from the first visit. Sell furniture in themed sets and mark which pieces the pet can use: a cushion it naps on, a tunnel it runs through, a window it watches from. A usable object is worth far more than a decoration. Let visitors knock and the owner accept, and give the owner a button that sends everyone out. Save each piece as an id, a position and a turn. Cap the number of pieces so a decorated home still loads quickly on a phone, and show the count while placing.

## First three updates

1. Two new reactions, a toy and fixes to following on stairs.
2. A new habitat with its own pet family.
3. Pet show nights, then trading once saves have proven stable.

## Checklist

- [ ] A pet can never die, starve or be lost through absence.
- [ ] The first adoption costs nothing.
- [ ] All growth comes from server checked actions.
- [ ] Pets and names are original.

Invent your own animals. Do not copy creatures from another game or brand, and see the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).
