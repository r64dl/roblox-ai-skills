# Giant battles: deeper design

## Loadout data

```luau
export type Chassis = {
	id: string,
	walkSpeed: number,
	turnRate: number,
	core: number,
	arm: number,
	legs: number,
	weightLimit: number,
}

export type Part = { id: string, weight: number, heat: number }

local function fits(chassis: Chassis, parts: { Part }): boolean
	local total = 0
	for _, part in parts do
		total += part.weight
	end
	return total <= chassis.weightLimit
end

return { fits = fits }
```

A weight limit is the simplest balance tool here. Big weapons then cost armor or speed without any hidden rule.

| Chassis | Plays like | Trades |
| --- | --- | --- |
| Scout | Flanks, breaks legs | Thin core |
| Brawler | Closes in and punches | Short range |
| Artillery | Long shots | Turns slowly, overheats |
| Support | Shields and cools allies | Low damage |

## Monster design

A boss needs clear tells because the player cannot see all of it at once. Give each attack a sound and a body motion of at least one second. Weak points glow and move: the back after a charge, the knee after a stomp. Break stages change the fight, such as a tail that falls off and a faster second phase. Start with three attacks and do them well.

Move a boss with server logic on a simple invisible body and play animations on clients (`roblox-enemy-ai`).

## Small against giant

For hunting games, movement is the game. Use a grapple that attaches to points on the creature, let players swing, and reward a clean strike at speed. The server should check the anchor distance, the strike timing and the distance to the weak point. Falling should be recoverable.

## Weight

- Start and stop slowly. Turning lags behind the camera.
- Each footstep has a low thud, dust and a slight camera dip for players nearby, scaled by distance.
- Slow animations. A punch can take a full second if the windup reads.
- Keep the field of view a little narrow and the camera low, looking up at rivals.

## Destruction

Buildings are made of a few large pieces. The server stores which are broken. Each client swaps the piece and spawns short-lived debris. Rebuild the city between rounds.

## Camera and aiming

Place the camera above and behind the shoulders, pulled back far enough to show the legs. Fade parts of your own rig that block the view. For gamepad and touch, soft lock onto the nearest part under the reticle and let players cycle parts.

## Progression

Scrap buys parts that are sidegrades, then paint, decals and victory poses. Creature growth games can move through stages, each with a new ability and a new problem, such as needing more food. Always let a new player contribute to a team fight in their first match.

## Social play

Team roles make strangers cooperate. A two seat mech with a driver and a gunner is strong for friends. Give small-scale jobs to defeated players, such as repairing an ally, until the round ends.

## Server size and round shape

Big rigs need room, so eight to sixteen players is plenty. Short rounds of three to five minutes let a destroyed pilot return soon. For a shared monster fight, scale its core health with the number of machines that joined, and lock that number when the fight starts so late arrivals cannot make it harder.

## Performance traps

- Unwelded or unanchored detail parts on every rig. Use meshes and one assembly.
- Particle smoke on every damaged part. Cap per client.
- Large maps loading at once. Use streaming and keep the arena compact.
- Animating bystander vehicles on the server.

## The first match

Give every new pilot a ready-made machine with one gun and one fist. The workshop can wait until they have broken something. Show the part diagram flashing when they are hit and name the broken part in words. Match first fights against a training machine that stands still, then one that walks. After the match, show which part they damaged most, because it teaches aiming better than a tutorial screen.

## Controls

| Action | Keyboard and mouse | Touch | Gamepad |
| --- | --- | --- | --- |
| Weapons | Left and right click | Two large buttons | Triggers |
| Ability | Q, E | Small buttons | Bumpers |
| Target part | Aim | Tap a part | Right stick flick |

## Accessibility

Show heat as a number and a shape as well as a red bar. Offer reduced shake and flashes, since giant fights are full of both.

## First three updates

1. Week 1: balance the most used weapon and fix collision snags.
2. Week 3: a new part set and a second map with a different skyline.
3. Week 6: a shared boss event.

## Checklist

- [ ] A new player feels huge within ten seconds.
- [ ] Damage to parts is visible on the model.
- [ ] Heat forces a choice.
- [ ] The frame rate holds when a building falls.
- [ ] Machines and monsters are original designs.
