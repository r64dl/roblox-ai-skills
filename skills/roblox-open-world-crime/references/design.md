# Cops and robbers: deeper design

## Job data

Each job should ask for a different skill, not only a longer wait.

```luau
export type Job = {
	id: string,
	crewSize: number,
	seconds: number,
	loot: number,
	cooldown: number,
	stars: number,
	step: "Hold" | "Code" | "Lasers" | "Carry",
}

local function payPerMinute(job: Job, travelSeconds: number): number
	return job.loot / math.max(job.seconds + travelSeconds, job.cooldown) * 60
end

return { payPerMinute = payPerMinute }
```

Aim for harder jobs paying two to four times more per minute than easy ones, and count travel time.

| Job | What makes it different |
| --- | --- |
| Corner shop | A short hold, teaches the loop |
| Jewelry case | Break, then carry under a speed penalty |
| Bank vault | A code from a second room, better with two |
| Moving truck | Happens on the road, needs a car |
| Cargo plane | A timed server event everyone can see |

## The police side

Police are often the neglected half. Give them a reason to patrol.

- Rewards for arrests, for defending a site until the alarm ends and for recovering loot.
- Tools that stop without harming: a tag that slows, road spikes, a roadblock, handcuffs.
- A dispatch list with distance and heat.
- A cooldown on arresting the same player again.
- A limit on the team, so the city is not all officers.

Heat should fall over time out of sight. One star fades in a minute. Three stars need a long hide or a paint shop.

## Jail and escape

Jail is a penalty that should still be play. Offer a mop job that shortens time, a loose vent, a guard routine to learn and a friend who can break you out. Never trap anyone for more than about a minute.

## Vehicles

The getaway is where the genre shines. Ship three: fast and weak, sturdy and slow, and one that goes somewhere cars cannot. Give the driver's device network ownership and check speed on the server. Cars should recover with one button when flipped. See `roblox-vehicles` and `roblox-network-ownership`.

## Map plan

Build one dense district before a second. Landmarks visible from anywhere help players navigate: a tower, a bridge, a mountain. Place a gas station, a garage and a safe zone near spawn. Turn on instance streaming, and keep job sites and the hideout loaded or handle them being missing on the client.

## Social play and moderation

Crews of up to four split loot evenly. Roleplay in this genre needs care.

- Filter all typed text, including names of crews and shops (`roblox-text-filtering`).
- Add report and block buttons, and safe zones where no one can be harmed.
- Do not allow one player to hold another indefinitely.
- Private servers can have their own moderation settings (`roblox-moderation-bans`).

## Progression

Rank in each side rises separately. Unlock tools, cars and apartment decor. Weekly bounty boards give veterans goals. Keep a free route to every vehicle class.

## Server health

Run job timers and police checks in one loop, as the sample does, and keep one record per player. Reset every job site fully before it opens again, including doors, glass and alarms, so a half-finished robbery never leaves a site broken for the rest of the server's life.

## Performance traps

- Thousands of unanchored props in the city.
- Traffic and pedestrians simulated on the server for places nobody is near.
- One `Touched` connection per coin or door.
- Looping over all players every frame for police radar. Four times a second is enough.

## The first ten minutes

A newcomer should finish one small job, lose nothing important and see what the big jobs look like. Spawn them near a corner shop and a safe hideout. Show a short arrow path for the first run only. Protect them from arrest rewards farming by not letting officers gain heat points from a player during their first job. Then show one car they can almost afford, which gives the next hour a purpose. Daily contracts for both sides give returning players a reason to try a job they usually skip.

## Controls

On foot, one context button does rob, open, enter and arrest. In cars, give phone players a throttle and brake pair and tilt free steering arrows. Gamepad uses triggers for throttle and a face button for interact. `ProximityPrompt` covers all three with little work.

## Accessibility

Police and criminal markers differ by icon as well as color. Sirens have a screen indicator. Offer camera shake off and a simpler lock picking option.

## First three updates

1. Week 1: balance job pay from logs and fix escape spots that police cannot reach.
2. Week 3: one new job with a new step and a car.
3. Week 6: crew features or a housing space.

## Checklist

- [ ] Banked money is never lost.
- [ ] Both sides have something to do at all times.
- [ ] No player can be locked up or followed endlessly.
- [ ] Every job can be failed and retried.
- [ ] Violence level matches your content answers.
