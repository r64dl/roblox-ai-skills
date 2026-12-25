# Choice adventures: deeper design

## Validate the graph

Broken links are the commonest bug as routes grow. Run a check in Studio or in tests.

```luau
type Node = { options: { { next: string } } }

local function problems(nodes: { [string]: Node }, start: string, endings: { [string]: boolean }): { string }
	local found: { string } = {}
	local seen: { [string]: boolean } = {}
	local function walk(id: string, path: { [string]: boolean })
		if endings[id] then
			return
		end
		local node = nodes[id]
		if not node or #node.options == 0 then
			table.insert(found, `dead end at {id}`)
			return
		end
		if path[id] then
			table.insert(found, `loop at {id}`)
			return
		end
		if seen[id] then
			return
		end
		path[id] = true
		for _, option in node.options do
			walk(option.next, path)
		end
		path[id] = nil
		seen[id] = true
	end
	walk(start, {})
	return found
end

return { problems = problems }
```

## Keep branches affordable

Use a diamond shape: two options that lead to the same next node but leave a mark (an item, a look, a time cost). The mark pays off later: the helmet saves you at the kerb, the toast attracts a goose. Only one or two choices in a run should open separate areas.

## The errand variant

Here the decisions are what to pick up and in which order.

```luau
local function missing(list: { string }, cart: { [string]: number }): { string }
	local short: { string } = {}
	local need: { [string]: number } = {}
	for _, item in list do
		need[item] = (need[item] or 0) + 1
	end
	for item, amount in need do
		if (cart[item] or 0) < amount then
			table.insert(short, item)
		end
	end
	return short
end

return { missing = missing }
```

The server fills the cart only when a player is beside the shelf, and caps its size. Deal a fresh list each run from a larger set so routes differ. Obstacles such as a slow shopper or a wet floor add choices: squeeze past or go round.

## Designing good choices

- Both options should be wanted by someone.
- Show a hint of the consequence, then add a twist to it.
- Mix taste choices (no right answer) with clever ones (a clue).
- Put the funniest choice third, when the player has settled in.
- Never make an option that mocks a body, a group or a real person.

## Content plan

One theme is 12 to 20 choices, 24 to 40 pieces of art and 3 endings. Build the frame once: door, label, item attach, results. New themes then cost mostly art. Seasonal themes work well because the frame is identical.

## Progression

- An album of endings and items seen.
- Stars for reaching each ending, a badge for all.
- A look saved from a run that can be worn in the lobby.
- Daily run with a fixed set of doors so friends can compare.

## Social play and server size

Players enjoy seeing what others chose. Servers of 20 to 40 suit towers. At the finish, a short vote for the best look or a gallery of results gives a second goal. Never allow downvotes or comments that single someone out; let people opt out of being rated. Draft games need a partner: match two seated players and show both teams.

## Performance

- Reuse one door model and change its picture.
- Keep outfits as accessories applied on the server, and limit how many can stack.
- Stream towers and keep only nearby floors detailed.
- Play reactions on clients.

## Controls and accessibility

- Walking into a door is enough on every device; add a button for players who find aiming hard.
- A confirm step on choices that cost a lot.
- Picture plus text on every option.
- Skippable obstacle sections after a few falls.
- Do not rely on blue and pink to separate options.

## First three updates

1. Week 1: replace choices that nearly everyone picks the same way.
2. Week 3: a new ending in the first theme.
3. Week 6: a second theme with a new mini challenge.

## Checklist

- [ ] The goal is understood from the first sentence.
- [ ] Every route ends.
- [ ] Every choice leaves a visible mark.
- [ ] A run fits in ten minutes.
- [ ] Endings can all be reached without paying.

## Draft and compare variant

Here two players spend the same small budget and then watch the picks face each other. Keep the options and prices on the server, subtract the price when a pick is approved and refuse anything over budget. Decide the winner from visible stats plus a small random swing, and say which pick made the difference so the next draft goes better. Offer a computer opponent when nobody is waiting. The money here is play money for one match and must never be bought with Robux.

## Reactions and results

The result of a pick is the content. Give each option a two second reaction: a sound, a pose and one visible change. At the finish, lay out the whole path as a row of picture cards so a player can point at the moment things went wrong. That card row is also what people screenshot, so keep it readable on a phone and leave the buttons out of the middle.

## Problems to watch as it grows

- Art falls behind writing. Write a new choice only when both pictures can be made.
- Players who join late follow the crowd through doors. Keep each player's run private and hide others inside the doorway if it spoils the pick.
- One option wins nearly always. Log picks per node and rework any split worse than nine to one.
- A lobby full of finished players has nothing to do. Offer rematch, gallery and a different theme from the same room.
