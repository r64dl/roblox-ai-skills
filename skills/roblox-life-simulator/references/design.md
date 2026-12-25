# Life simulators: deeper design

## Careers with character

| Career | Task that is unique | Rank three unlocks |
| --- | --- | --- |
| Florist | Arrange colors to a request | Design window displays |
| Courier | Plan the order of drops | A cargo bike |
| Gardener | Water by plant type | Landscape a park |
| Mechanic | Match parts to faults | Custom paint jobs |
| Teacher | Run a short quiz | Plan a field trip |

Give each a place, a uniform and a sound. Let players switch freely and keep experience per job.

## Money in and out

```luau
export type Goods = { id: string, price: number, upkeep: number }

local GOODS: { Goods } = {
	{ id = "Scooter", price = 300, upkeep = 0 },
	{ id = "Studio", price = 1500, upkeep = 20 },
	{ id = "Cottage", price = 8000, upkeep = 60 },
}

local function nextGoal(money: number, owned: { [string]: boolean }): (Goods?, number)
	for _, item in GOODS do
		if not owned[item.id] then
			return item, math.clamp(money / item.price, 0, 1)
		end
	end
	return nil, 1
end

return { nextGoal = nextGoal }
```

Show this next goal with a progress bar. If you add upkeep, charge it only during play, never below zero, and never take a home away.

## The first hour

Plan it minute by minute. In the first three minutes the player takes a job and is paid. By minute eight they buy something visible, such as a bicycle or a new jacket. Around minute fifteen they earn the first promotion and see a task they could not do before. By half an hour they unlock a small room they can arrange. After that, offer a choice between saving for a bigger home and training for a second career, so two players who started together begin to look different. Watch where testers stop and shorten that gap first. A returning player should find a fresh goal waiting, such as a delivery that arrives at the home or a coworker who asks for help.

## Needs, lightly

Energy and hunger can give reasons to visit the cafe and go home. Make them bonuses: a rested worker earns 20 percent more. Penalties for ignoring them feel like a second job.

## Life choices

Year by year games run on cards: a short situation and two or three answers, each changing traits. Write them as data with conditions on age and traits, pick on the server and never repeat a card in one life.

| Stage | Example card | Trait it moves |
| --- | --- | --- |
| Child | A seed you found has sprouted | Care |
| Student | The science fair is tomorrow | Smarts |
| Adult | A neighbor needs help moving | Kindness |
| Elder | Teach a craft to the town | Legacy |

Keep hard topics gentle and leave out romance, gambling, drugs and real tragedies. A finished life should leave a keepsake, such as a portrait on a wall, that starts the next one.

## Social play

Jobs that serve other players beat jobs that serve dummies. A courier delivers to a player who ordered, a florist sells to one. Always keep a computer customer so solo play works. House visits need the owner's permission.

## Server size and performance

Twenty to thirty players in a town with plots. Homes multiply parts, so cap items per plot, stream the map and unload interiors nobody is in. Save compactly: item id, position and turn.

## Devices and accessibility

One contextual action button per station, large shop grids that a gamepad can move through, readable prices and no timed reading. Offer text for every spoken cue.

## Balancing careers

Measure money per minute for each job with a practiced player and with a new one. Keep the practiced numbers within about a fifth of each other, or everyone will pick one job and the rest of the town will stand empty. Jobs with more walking or harder tasks can pay a little more. When one falls behind, shorten its route before raising pay, because a better job beats a richer dull one. Log which job players start, which they quit mid shift and at what step, and look at the quit step first. Prices should then follow income: the next goal should always be two to five shifts away early on, and longer only for homes.

## First three updates

1. A third job and better directions.
2. Homes can be visited, with a guest permission list.
3. A town project that all jobs contribute to.

## Checklist

- [ ] First paycheck within 3 minutes.
- [ ] Each job has at least one task no other has.
- [ ] A next goal is always visible.
- [ ] Money cannot be gained without the server checking place and time.
- [ ] No pay path through chance bought with Robux.

Use your own town, company and product names.
