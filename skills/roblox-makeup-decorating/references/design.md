# Makeup and decorating: deeper design

## Tools that feel good

| Tool | Behavior | Stored as |
| --- | --- | --- |
| Brush | Soft edge, builds up | A stroke |
| Liner | Hard thin edge, smoothed path | A stroke |
| Stamp | One shape, rotate and scale | Shape id and transform |
| Fill | Colors a named region | Region and color |
| Sticker or topping | Sits on the surface | Item id and position |

Smooth the path on the client before sending, then thin it: drop any point closer than a small distance to the last one. Add a soft sound per tool and a mirror toggle for symmetrical work.

## Placement for rooms and boxes

Room and bento modes place objects instead of paint. Use a grid with rotation, and let the server own the list.

```luau
export type Placed = { item: string, x: number, z: number, turn: number }

local GRID = 12

local function fits(list: { Placed }, piece: Placed): boolean
	if piece.x % 1 ~= 0 or piece.z % 1 ~= 0 or piece.turn % 1 ~= 0 then
		return false
	end
	if piece.x < 1 or piece.x > GRID or piece.z < 1 or piece.z > GRID then
		return false
	end
	if piece.turn < 0 or piece.turn > 3 then
		return false
	end
	for _, other in list do
		if other.x == piece.x and other.z == piece.z then
			return false
		end
	end
	return #list < 60
end

return { fits = fits }
```

This treats each piece as one cell. For larger furniture, store a width and depth and test every covered cell (`roblox-placement-system`).

## Scoring a client wish

A wish is a list of tags and a budget: "cozy, green, two plants". Score each tag present, take points for breaking the budget and show the client reacting to the matched items. That teaches the rules without a manual. For copy duels, compare cell by cell on a coarse grid and show both pictures side by side.

## Themes worth painting

Good prompts name a feeling or a scene and leave the method open: ocean at night, birthday breakfast, a room for a sleepy dragon, a face painted as autumn leaves. Offer three and let the room vote. Keep a list of at least sixty before launch so a regular player does not meet repeats in one evening, and mark which prompts suit which canvas, so a bento round never asks for eyeliner.

## Player ratings

Show each work for the same time, hide the maker until rating ends and require a minimum number of ratings before a score counts. See `roblox-dress-up` for a weighted average.

## Progression

New shades, textures and item sets are the reward. Keep a gallery of the player's best works and a room in the world where they can be shown. Daily prompts give a calm reason to return (`roblox-daily-rewards`).

## Safety

Free painting means players can draw rude things or write words. Keep canvases small, offer report and hide buttons on every reveal, remove reported work from that viewer's screen at once and keep the stroke data long enough for your moderators. Consider shape stamps in place of lettering. Do not include procedures such as injections or surgery: this is play with paint.

## Server size and performance

Eight to fourteen works keeps judging short. Rendering hundreds of UI frames per stroke is slow, so reuse one image surface or batch drawing across frames. Do not replicate work in progress to everyone.

## Devices and accessibility

Painting needs touch drag with a preview offset above the finger. Gamepad players get a cursor moved by the left stick, with triggers for size. Name colors in text and offer a high contrast tool panel.

## Undo, saving and reveals

People experiment only when mistakes are cheap, so keep undo, redo on the client and a clear button with a confirmation. When a round ends, store the finished strokes or placed items, not a picture, so the gallery can redraw them at any size. Limit saved works per player and let them choose which to replace. For the reveal, hide the tool panels, dim the room and turn the work slowly once. Show a before view of the blank canvas for half a second first, because the change is what impresses. Then let each viewer react with a preset sticker while rating, which gives the maker something kinder than a number to take away.

## First three updates

1. Better smoothing, mirror tool and twenty themes.
2. A second canvas type, such as nails or cupcakes.
3. A gallery street where players visit saved works.

## Checklist

- [ ] Painting is enjoyable with no score at all.
- [ ] The server limits strokes, points and rate.
- [ ] Every skin tone is free.
- [ ] Reveals can be hidden and reported.
