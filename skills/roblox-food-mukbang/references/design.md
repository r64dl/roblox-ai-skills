# Food games: deeper design

## Recipes as chains

Describe a dish as a list of station steps, and let one server function advance an item only when the station matches the next step.

```luau
export type Step = { station: string, seconds: number }
export type Dish = { id: string, ingredients: { string }, steps: { Step } }
export type Item = { dish: string, done: number }

local DISHES: { [string]: Dish } = {
	Pizza = {
		id = "Pizza",
		ingredients = { "Dough", "Tomato", "Cheese" },
		steps = {
			{ station = "Board", seconds = 3 },
			{ station = "Sauce", seconds = 2 },
			{ station = "Oven", seconds = 10 },
		},
	},
}

local function advance(item: Item, station: string): boolean
	local dish = DISHES[item.dish]
	local step = dish and dish.steps[item.done + 1]
	if not step or step.station ~= station then
		return false
	end
	item.done += 1
	return true
end

return { advance = advance }
```

New dishes are then data. Vary the shape of the work: one needs a chop minigame, one needs two players at once, one needs a long simmer that leaves hands free.

## Orders

A customer arrives, shows a picture, waits and reacts. Draw orders only from dishes the server has unlocked, and match the count of open orders to the number of cooks. Tips for speed and quality reward skill, while a missed order should cost little. Give regular customers names and favorites, so repeat visits mean something.

## Making food look good

Appearance is the reward in this genre, so budget time for it. Give each dish three or four visible states: raw, mixed, baked and decorated. Change color and shape between them, add a puff of steam when something is ready and use a warm light over the counter. Toppings should land where the player puts them, snapped to a ring of spots so every result looks tidy. A display shelf that keeps the last few creations lets others admire them, and a photo corner with a plain backdrop makes sharing easy. Invent food names with personality, such as a cloud bun or a comet taco, and draw your own packaging.

## Eating shows

Here the meal is a performance. Players fill a table from a menu, pick a seat, choose a camera angle and eat with bites, crunches and happy faces. Important parts:

- Food shrinks in visible stages with each bite.
- Sounds are short, varied and adjustable.
- A shared long table lets friends eat together.
- A hide interface button makes clean screenshots.

Do not allow feeding another player without their yes, and keep content comfortable: no overeating to sickness, no body mocking, no choking jokes. Follow the platform rules for any audio you upload.

## Restaurant roleplay

Add host, server, chef and guest roles with seats and menus. Staff roles should never control guests. Preset order phrases work for all ages and languages.

## Progression

Recipe book pages, kitchen skins, plates, garden ingredients and a trophy shelf for perfect dishes. Mastery stars per recipe, earned by perfect pulls, give old dishes a reason to stay.

## Server size and performance

Kitchens work best at 4 to 8 per restaurant. A town of restaurants can hold 20 or more. Loose ingredients with physics will scatter and lag, so weld items to hands and snap them to stations. Pool steam and crumb particles.

## Devices and accessibility

Proximity prompts give one input for every station. Chop and stir minigames need a hold option. Never signal doneness by color alone. Keep chewing sounds on their own volume slider, since some players dislike them.

## Watching a kitchen

The best tuning tool is watching four strangers cook. Note where they collide, which station has a queue and which nobody visits. Widen the busiest path, add a second copy of the busiest station and give idle players a useful side job, such as washing plates or fetching from the pantry. If one player can finish every order alone, orders need more stations in different places. If nothing is ever burnt, the window is too generous for the skilled group, though new players should stay safe for their first few dishes. Count dishes per minute before and after each change. A kitchen that sometimes falls into friendly chaos and recovers is at the right difficulty.

## First three updates

1. Station flow fixes from watching players, plus three dishes.
2. A delivery or garden side activity.
3. A weekend food festival with a shared giant dish.

## Checklist

- [ ] The first dish is done in under 90 seconds.
- [ ] Items cannot be duplicated between stations.
- [ ] Solo players can finish every recipe.
- [ ] Burnt food is funny, not punishing.
- [ ] Every brand and mascot is your own.

See the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines) before naming foods or restaurants.
