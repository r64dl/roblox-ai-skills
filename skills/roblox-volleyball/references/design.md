# Volleyball: deeper design

## Hit quality

Grade each touch by how close the ball was to an ideal point relative to the player, then let the grade change the result.

```luau
export type Grade = "Perfect" | "Good" | "Poor"

local function gradeTouch(distance: number, falling: boolean): Grade
	if distance < 2.5 and falling then
		return "Perfect"
	elseif distance < 5 then
		return "Good"
	end
	return "Poor"
end

local function scatter(grade: Grade, rng: Random): Vector3
	local spread = if grade == "Perfect" then 0 elseif grade == "Good" then 2 else 7
	return Vector3.new(rng:NextNumber(-spread, spread), 0, rng:NextNumber(-spread, spread))
end

return { gradeTouch = gradeTouch, scatter = scatter }
```

Add the scatter to the target of a bump or set. A poor receive then forces the setter to run, which creates drama without a failure message.

## Serve

Offer three serves: a safe float, a jump serve that is fast and can miss, and a lob. Use a two press meter for power and side. Give the server 8 seconds, then serve a float automatically.

## Block

A block is a jump at the net that creates a flat catch area above it for a short time. When a spike's path crosses that area, the server launches a new path back down on the attacker's side or deflects it upward. A block does not count as one of the three touches in indoor rules. Decide this once and show it in the how to play card.

## Roles and rotation

| Role | Job | Small bonus |
| --- | --- | --- |
| Receiver | Digs serves and spikes | Longer dig reach |
| Setter | Places the second touch | Tighter scatter |
| Attacker | Spikes | Higher jump |
| Blocker | Guards the net | Wider block |

Keep bonuses small. In casual lobbies, let anyone do anything and use roles only for starting spots. Rotate server spots after winning back serve.

## Bots

A bot walks to the predicted landing point, hits after a short random delay and misses at a set rate. Predicting is easy because the path is a formula. Scale bot skill to the humans present.

## Styles and abilities

A style can change one number or add one timed move, such as a faster set, a curve spike or a long dive. Each needs a visible tell and a counter. Ranked can limit styles per team to keep variety.

## Content plan

Start with one gym and one beach, six styles earned with play, and ball skins. Add a court theme each season, a tournament weekend and a cooperative keep-it-up challenge where the server counts rally length and posts records (`roblox-leaderboards`).

## Progression and social play

Profiles with points, digs, assists and best rally. Parties should join the same side. Quick chat lines such as mine, yours and nice set beat free typing in a fast rally.

## Server size

One court with 12 players is complete. A hall with three courts and 24 players lets people switch.

## Performance

The computed ball is cheap. Spend care on animations: preload them and keep spike effects short. Spectator crowds should be static.

## Controls

| Action | Keyboard and mouse | Gamepad | Touch |
| --- | --- | --- | --- |
| Jump | Space | A | Jump button |
| Bump or spike | Left click | X | Large action button that changes label |
| Set | E | Y | Second button |
| Dive | Q | B | Swipe down |
| Aim left or right | Camera or A and D | Left stick | Move stick |

## Accessibility

A high contrast ball option, a larger landing circle, sound cues for your turn, and a setting that widens timing in casual play.

## Teaching the first match

Volleyball confuses players who have never controlled it, so teach by doing. Start newcomers against a bot that only sends easy balls to them. Show one prompt at a time: move to the circle, press to bump, then jump and spike. Skip the lesson for anyone who already lands three hits. Track where new players stop in this sequence with funnel events (`roblox-analytics`), and fix the step that loses the most.

## First three updates

1. Week 1: hit reach and camera fixes.
2. Week 3: beach 2v2 and blocking polish.
3. Week 6: ranked sets and a season of cosmetics.

## Checklist

- [ ] Two new players can rally five times in their first match.
- [ ] Out, net and four touches each give a clear message.
- [ ] A leaver is replaced by a bot.
- [ ] The path drawn on clients matches where the server scores.
- [ ] Character designs are original.
