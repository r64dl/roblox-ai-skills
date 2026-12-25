# Teamwork obbies: deeper design

## Room patterns

| Pattern | Player A | Player B | Teaches |
| --- | --- | --- | --- |
| Hold and cross | Stands on plate | Crosses, holds the far plate | Trust |
| Color bridges | Sees red platforms solid | Sees blue solid | Calling out |
| Lever timing | Stops the spinner | Jumps through | Timing talk |
| Toss up | Lifts partner | Drops a ladder | Setup |
| Map and walker | Reads the safe path | Walks it | Clear words |

Each room shows its trick in a safe form first. Then swap the roles in the next one.

```luau
export type Room = {
	id: string,
	players: number,
	idea: string,
	swapsRoles: boolean,
	soloFallback: "helper" | "latch" | "none",
}
```

## Tethers

A `RopeConstraint` between the two root parts gives the shared-fall feeling with little code. The server creates it when both are ready and destroys it on death, leaving or unpairing.

```luau
local function tether(a: BasePart, b: BasePart, length: number): RopeConstraint
	local first = Instance.new("Attachment")
	first.Parent = a
	local second = Instance.new("Attachment")
	second.Parent = b
	local rope = Instance.new("RopeConstraint")
	rope.Attachment0 = first
	rope.Attachment1 = second
	rope.Length = math.clamp(length, 6, 30)
	rope.Visible = true
	rope.Parent = a
	return rope
end

return tether
```

Each character is simulated by its own player, so a rope between them can feel springy or one-sided under delay. Test with real latency. A scripted pull that moves each client's own character toward the partner when they are too far apart is often steadier. Keep the server's checks on height and checkpoints either way.

## Partner finding and leavers

Pairs can form on pads, by invite or by a quick-match queue that teleports two players to a reserved server. When a partner leaves, keep the other's progress, show a clear message and offer a new partner or a helper. A helper is a simple character that stands on whichever plate you point at. It is slower than a friend, which keeps friends better.

## Communication without words

A ping that marks a spot, and quick emotes for wait, go and sorry, make strangers workable. Preset messages need no filtering and cross languages. Typed chat stays the standard Roblox chat.

## Progression

Room stars for finishing without falls, duo badges, matching cosmetics that appear only when both wear them, and a partner memory that shows rooms cleared with a friend. Save progress per player, not per pair, so everyone can continue with someone new, and let a veteran replay rooms without losing anything.

## Designing for unequal partners

Strangers differ in skill. Give the harder role to whoever chooses it, with a sign at the room entrance that shows which side asks for precise jumps. Where one player keeps failing, let the successful partner help: a ladder that drops after three tries, a wider platform that the leader can trigger or a swap button. Avoid rooms where one slip by either player resets both to a far checkpoint.

## Matching strangers well

In a quick-match queue, pair by the room each player is on, then by wait time. Tell both what they are waiting for and allow cancel at any moment. If nobody arrives within about half a minute, offer the helper instead of leaving them watching a timer. After the run, ask whether they want to continue together, and require a yes from both before keeping the pair.

## Server and performance

Twelve to twenty players makes finding partners easy. Each pair needs its own space or gates that reopen quickly, or one team's plates will solve another team's puzzle. Copies of rooms per team are cleanest for timed puzzles. Poll only gates with someone near them once you have many.

## What to measure

Record where pairs split, how long one partner stands still and which rooms end a session. A long still time marks a role with nothing to do: give that side a lever, a timer to call out or a second path. Compare friends with strangers, since a room that only friends finish depends on talk that strangers cannot manage yet.

## Controls and accessibility

Plates trigger by standing, so no extra button is needed. Make ping and grab large on touch and give them gamepad buttons. Color puzzles also need symbols. Offer longer door timers in an assist option and never require microphone use.

## First three updates

1. Fix the rooms where pairs split up and quit.
2. Five new rooms built on a new pattern.
3. A four player wing or a timed replay mode.

## Checklist

- [ ] Both roles have something to do.
- [ ] A lone player is never stuck forever.
- [ ] Checkpoints need both partners.
- [ ] One team cannot grief another.
- [ ] Every clue works without sound or color.
