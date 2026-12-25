# Dress up: deeper design

## Wardrobe data

```luau
export type Item = {
	id: string,
	slot: string,
	tags: { string },
	price: number,
	colors: number,
}

export type Outfit = { [string]: { id: string, color: number } }

local ITEMS: { [string]: Item } = {
	RainBoots = { id = "RainBoots", slot = "Feet", tags = { "rain", "casual" }, price = 0, colors = 6 },
	StarCape = { id = "StarCape", slot = "Back", tags = { "space", "fancy" }, price = 200, colors = 4 },
}

local function canWear(owned: { [string]: boolean }, slot: string, id: string, color: number): boolean
	local item = ITEMS[id]
	if not item or item.slot ~= slot then
		return false
	end
	if color % 1 ~= 0 or color < 1 or color > item.colors then
		return false
	end
	return item.price == 0 or owned[id] == true
end

return { canWear = canWear }
```

Apply accepted outfits on the server so everyone sees the same look. Save outfits as item ids and color numbers, never as copied instances. Tags let search find "rain" without players knowing item names.

## Themes

Good themes have many right answers.

| Kind | Example | Why it works |
| --- | --- | --- |
| Place | Night market | Color and mood |
| Weather | Surprise snow | Practical choices |
| Contrast | Fancy but sporty | Forces invention |
| Story | First day as a star gardener | Invites posing |
| Color | Only greens | Easy for new players |

Avoid themes about body shape, wealth, ethnicity, religion or romance. Offer three options and let the server vote, never repeating the last five.

## Fairer scoring

The prior in the sample pulls thinly rated looks toward the middle. Two more guards help: give a small coin reward for voting on every look, and compare each voter's rating with their own average, so a person who gives everyone one star does not sink anyone alone. Judge ranks over many shows, never one.

## Pair and matching variants

In pair styling, two players share one theme and one timer, and each dresses their own avatar while seeing a small live view of the partner. Score the pair as one entry and block both members from rating it. Offer a random partner and a friend invite, and if one leaves, let the other finish alone with no penalty. In copy challenges, show the target beside the mirror and score one point per matching slot and one per matching color, computed on the server from item ids.

## Posing and camera

Offer six free poses and let players switch during the walk. The camera should start full length, move to the upper body and end on a turn. Use client tweens (`roblox-camera`). Players screenshot the finale, so line them up with soft light.

## Progression

Coins buy pieces, ranks unlock runway effects and titles. Rotate a shop weekly and let old items return. A personal lookbook of saved outfits is a quiet long-term goal.

## Kindness and safety

Rating games can hurt. Show a player only their place and average, never who voted what. Offer no typed comments, or preset compliments only. Let players report an outfit, and restrict item combinations that look inappropriate. Do not build changing animations or undressing: swap items instantly with a base outfit always on.

## Server size and performance

Six to sixteen players suits one stage. Layered clothing on many avatars is expensive, so keep the accessory count limited and preview items on your own character locally before the server applies them. Load item thumbnails as the list scrolls.

## Devices and accessibility

Grid selection must work with a gamepad, with bumpers changing category. Name each color in text beside its swatch. Let players mute the runway music.

## Testing the round

Run a show with real testers and time each part. If people finish dressing early, shorten the timer or add a second detail to choose, such as a pose or a backdrop. If they are still searching when it ends, improve search before adding time. Watch the runway: when players stop looking up, the walk is too long or the group too big, and two stages may work better than one. Count how many looks receive a rating from most voters, since low numbers mean the stars are too small or appear too late. Ask a new player to win with only free items on a theme of your choosing. When they cannot make anything that fits, the free set has a gap.

## First three updates

1. Faster wardrobe search, favorites and ten themes.
2. Pair mode and a second stage.
3. A designer week where players vote new color sets into the shop.

## Checklist

- [ ] A free wardrobe can answer every theme.
- [ ] Nobody can vote for themselves.
- [ ] Totals are hidden until the end.
- [ ] Leaving never stalls the show.
- [ ] All clothing designs are original or licensed.
