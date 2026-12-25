# Cleaning and satisfying games: deeper design

## Jobs as data

```luau
export type Surface = { part: string, dirt: string, passes: number }
export type Job = {
	id: string,
	name: string,
	surfaces: { Surface },
	litter: number,
	basePay: number,
	minutes: number,
}

local function pay(job: Job, share: number, finds: number): number
	local done = math.clamp(share, 0, 1)
	local bonus = if done >= 1 then job.basePay // 4 else 0
	return math.floor(job.basePay * done) + bonus + finds * 5
end

return { pay = pay }
```

Different dirt should ask for different handling: mud needs water, grease needs soap first, moss needs a brush. Two or three kinds per job keep the hand busy without a manual.

## The sorting job

The second mechanic puts items back. Each item carries a type and each slot accepts one.

```luau
type Slot = { kind: string, filled: boolean }

local function place(slots: { Slot }, index: number, holding: string?): boolean
	local slot = slots[index]
	if not holding or not slot or slot.filled or slot.kind ~= holding then
		return false
	end
	slot.filled = true
	return true
end

return { place = place }
```

The server keeps what each player is holding, set only when it approves a pickup within reach. Show a ghost outline where the held item belongs. Let a full shelf do something: lights on, a price tag, a little chime.

## Tool design

| Tool | Stroke | Upgrade that feels different |
| --- | --- | --- |
| Sponge | Small and strong | Leaves foam that softens nearby dirt |
| Jet | Long narrow line | Wider fan nozzle |
| Broom | Pushes litter into piles | Longer head |
| Vacuum | Pulls items in a cone | Stronger pull, bigger tank |

A tank or bag creates a short walk and a rest between bursts. Keep that walk under ten seconds.

## Feel

- Play a loop while the tool touches dirt and change it on clean surface.
- Vary pitch slightly with each burst.
- Spawn a few pooled droplets at the contact point only.
- Flash a soft shine when a region completes.
- On finish, move the camera over the whole area and show the earlier picture beside it.

## Content plan

Launch with six jobs that look clearly different: yard, vehicle, pool, shop, attic, something silly and huge. Reuse the grid and tools. Hidden finds under the dirt (a lost ring, a painted mural) give a reason to clear every corner and fill a collection shelf.

## Progression

- Job stars for percentage and finds.
- A van or workshop that grows and displays finds.
- Tool levels, then tool skins.
- Contracts that revisit a job with a twist, such as after a storm.

Save tools, coins and stars. A half-cleaned job can reset on leave if jobs are short, but say so.

## Social play and server size

Cleaning together is easy because nobody can spoil it. Give each player or party their own plot for long jobs, or one large shared site. Split the finish bonus by share of work, with a floor so a new player still earns. Servers of 6 to 12 suit plots. Avoid letting strangers throw back cleared items unless everyone agrees.

## Performance

- Batch changed cells into one message per stroke.
- Merge clean tiles by hiding them, not destroying them, so reset is instant.
- Cap loose items, and make far ones static.
- Turn collisions off for litter that does not need them.
- Watch memory if each player has a unique dirt image.

## Controls and accessibility

- Hold to use the tool, with the aim at the screen center or finger. Add a toggle so nobody must hold for minutes.
- Gamepad: right trigger to use, stick to aim.
- A high contrast dirt option helps low vision.
- Separate sliders for tool sounds and music.
- Keep flashes soft.

## First three updates

1. Week 1: fix unreachable spots and tune tool upgrades.
2. Week 3: two jobs and a finds shelf.
3. Week 6: co-op contract with a large shared object.

## Checklist

- [ ] The first stroke shows a clear clean line.
- [ ] 100 percent is always reachable.
- [ ] Pay comes only from real work checked by the server.
- [ ] Late joiners see the right dirt.
- [ ] Sound stays pleasant after ten minutes.
