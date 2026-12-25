# Drawing, copying and coloring: deeper design

## Picture data

Store pictures as rows of characters. They are easy to draw by hand and to review.

```luau
export type Picture = { id: string, name: string, stars: number, palette: { Color3 }, rows: { string } }

local function decode(picture: Picture): { number }
	local cells = {}
	for _, row in picture.rows do
		for character in string.gmatch(row, ".") do
			table.insert(cells, tonumber(character) or 1)
		end
	end
	return cells
end

local Heart: Picture = {
	id = "heart",
	name = "Heart",
	stars = 1,
	palette = { Color3.new(1, 1, 1), Color3.fromRGB(230, 60, 80) },
	rows = { "12212211", "22222221", "22222221", "12222211", "11222111", "11121111" },
}

return { decode = decode, sample = Heart }
```

Pad every row to the grid width and check sizes when the server starts.

## Drawing the canvas

A grid of 256 frames works. For larger canvases use an editable image on the client, which is far lighter; check its current requirements in the documentation before relying on it (`roblox-editable-assets`). Interpolate between pointer positions so a fast finger leaves no gaps, gather changed cells and send them about ten times a second. Flush the last batch before sending Done.

## Scoring people believe

A cell-by-cell match is strict: a perfect drawing shifted one cell to the side scores badly. Two changes help. First, give half credit when the wanted color sits in a neighboring cell. Second, weigh the rare colors of a picture more, so the eyes and mouth matter more than a large flat face. After either change, test again that an empty canvas and a canvas filled with one color both score near zero.

On the reveal, flash the wrong cells on each drawing for a second. Players then understand why they lost and want the rematch.

## Color mixing variant

The player blends a few base paints and the score is the distance between colors. Compare in a way that gives heavier weight to what eyes notice.

```luau
local function match(a: Color3, b: Color3): number
	local dr, dg, db = a.R - b.R, a.G - b.G, a.B - b.B
	local distance = math.sqrt(2 * dr * dr + 4 * dg * dg + 3 * db * db)
	return math.clamp(math.floor((1 - distance / 3) * 1000) / 10, 0, 100)
end

return match
```

Show target and result as large neighboring swatches with the number. Tune the curve so a visibly wrong color does not score in the nineties.

## Color by number

Save only the set of filled cells for each picture, packed into a string. Offer zoom, a number filter and a satisfying sweep when a color is complete. This mode is relaxing, so remove the clock.

## Voting mode

Show entries without names, let each player give one vote that is not for themselves, and discard votes from people who leave. Keep art within the server, give a hide and report button on every entry (`roblox-moderation-bans`), and never save unreviewed drawings to a public gallery.

## Memory mode

Show the target for a study period, hide it, then open the canvas. Start the server paint clock only after the study time, and ignore paint sent before it. Make the study time shorter at higher levels and the pictures no more complex than a new player can hold in mind: a few large shapes with distinct colors. Offer one paid or earned peek only in solo play.

## Teaching the first round

Give a first-time player a three color picture against a gentle computer opponent, with the first color already selected and a faint outline on the canvas. Remove the outline after that match.

## Content plan

| Set | Pictures | Teaches |
| --- | --- | --- |
| Starter | 15 shapes and food | Tools |
| Animals | 15 | Outlines |
| Places | 15 | Many colors |
| Weekly | 5 | A reason to return |

Weigh original art highly. It is the thing other games cannot copy quickly.

## Progression

Stars per picture, a collection book, frames and brushes as rewards, and a studio that displays favorites. Match duel partners by average score so beginners are not crushed.

## Server size and social play

Sixteen to twenty-four players at tables. Let friends sit together and watch finished reveals from nearby.

## Performance

- Replicate canvases to spectators only at the reveal.
- Reuse UI cells between rounds.
- Keep one image per displayed frame and clear old ones.

## Touch, gamepad and access

Include a fill tool and undo for everyone, a large brush and a zoom. On gamepad move a cursor cell by cell with the stick. Number or pattern each palette color so color-blind players can play, and offer a high-contrast grid.

## First three updates

1. Fix pictures with confusing shades and tune scoring.
2. Memory mode and a gallery room.
3. Weekly picture set and team murals with a fixed target.

## Checklist

- [ ] An empty canvas scores zero.
- [ ] The server validates color and cell for every paint.
- [ ] All target art is yours.
- [ ] Shared art can be hidden and reported.
- [ ] A round ends even if someone goes idle.
