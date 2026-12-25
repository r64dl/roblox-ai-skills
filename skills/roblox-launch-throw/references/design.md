# Throw and launch games: deeper design

## Data model

Keep zones, projectiles and prizes in one shared module so the server rolls from the same table the odds screen shows.

```luau
export type Zone = { name: string, start: number, prizes: { [string]: number } }
export type Projectile = { name: string, price: number, range: number, luck: number }

export type Profile = {
	version: number,
	cash: number,
	strength: number,
	best: number,
	owned: { [string]: boolean },
	equipped: string,
	pen: { string },
}

local ZONES: { Zone } = {
	{ name = "Meadow", start = 0, prizes = { Pebble = 80, Acorn = 20 } },
	{ name = "Dunes", start = 80, prizes = { Acorn = 70, Shell = 25, Relic = 5 } },
}

-- odds shown to players come from the same table
local function percentages(zone: Zone): { [string]: number }
	local total = 0
	for _, weight in zone.prizes do
		total += weight
	end
	local out: { [string]: number } = {}
	for name, weight in zone.prizes do
		out[name] = weight / total * 100
	end
	return out
end

return { zones = ZONES, percentages = percentages }
```

Save the best distance and owned items, never anything about a throw in progress.

## Drawing the arc

The client has the distance, the flight time and the server start time, so it can place the object on any frame. A late joiner or a lagging phone jumps to the right point instead of starting over.

```luau
local RunService = game:GetService("RunService")

local function playArc(ball: BasePart, origin: CFrame, distance: number, flight: number, startedAt: number)
	local height = math.min(distance * 0.35, 120)
	local connection: RBXScriptConnection
	connection = RunService.RenderStepped:Connect(function()
		local t = math.clamp((workspace:GetServerTimeNow() - startedAt) / flight, 0, 1)
		local offset = Vector3.new(0, 4 * height * t * (1 - t), -distance * t)
		ball.CFrame = origin * CFrame.new(offset)
		if t >= 1 or not ball.Parent then
			connection:Disconnect()
		end
	end)
end

return playArc
```

Make the ball anchored, without collision, and local to each client. Add a `Trail` for speed and a small squash when it lands. Ease the camera back so the whole arc stays in frame for long throws.

## Second mechanic: obstacles in the lane

Walls that the object smashes through turn distance into a health bar. Give each wall a toughness. The server subtracts toughness from the throw's energy in order, and stops the object at the first wall it cannot pay for. Send the list of broken walls with the flight, and let each client break its own copies. Each player needs a private set of walls, or one strong thrower clears the lane for everyone.

Another variant is one tap in mid-air for a second boost. The server should accept it only once, only during the flight, and then extend the distance and the flight time together.

## Training

Training is where most of the minutes go, so give it more than a counter.

| Training toy | Input | Choice it adds |
| --- | --- | --- |
| Rep station | Tap in rhythm | Good rhythm builds a streak bonus |
| Heavy station | Hold and release | Slower, bigger gains, needs earlier strength |
| Target practice | Aim and tap | Trains the perfect window |
| Auto station | Stand in place | Weak but restful |

The server counts reps with a minimum interval between them. See `roblox-strength-training` for the full loop.

## Content plan

| Zone | Ground and landmark | New thing |
| --- | --- | --- |
| Meadow | Grass, windmill | Learn the meter |
| Dunes | Sand, broken arch | Wind gusts shown by flags |
| Lagoon | Water, lighthouse | Skipping bounces |
| Glacier | Ice, frozen ship | Slides after landing |
| Sky islands | Clouds, rings | Fly through rings for bonus range |

Invent your own prizes and creatures. Many games in this genre borrow characters from films, memes or other games, which you should not do. Follow the [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines).

## Progression

- Projectiles raise range or luck, not both by the same amount, so buying is a choice.
- Rebirth resets strength and cash, keeps the collection, and adds a fixed multiplier. Show the number before the player confirms (`roblox-simulator`).
- A collection book with one page per zone gives a reason to return to short zones.
- If prizes earn money while the player is away, cap offline time at 8 to 12 hours (`roblox-economy-balance`).

## Server size and social play

Six to ten lanes is comfortable. Announce only server records and the rarest finds. A weekly distance board helps, but separate it from paid multipliers or players will ignore it. A group event where everyone throws at one giant target within 30 seconds gets strangers cooperating.

In sandbox variants where players can fling each other, make it opt-in: a marked arena, a toggle that protects anyone who is not playing, and no flinging inside spawn or shops.

## Performance

- One server timer per throw is enough. Do not step the flight on the server.
- Render only nearby players' arcs in full. Far ones can be a trail.
- Reuse projectile models from a pool.
- Long lanes need streaming; keep distance signs light and load prize models only at landing (`roblox-streaming`).

## Controls and accessibility

- Touch: one large throw button in the lower right. Tap to charge, tap to release.
- Gamepad: a face button or right trigger for both, shoulder button to swap projectile.
- Mouse and keyboard: click or space.
- Offer a setting that slows the meter. It should not reduce rewards.
- Do not force camera shake, and let players turn off the flight camera.

## First three updates

1. Week 1: tune zone distances from real throw data, add five prizes, fix whatever breaks on small screens.
2. Week 3: one zone with a new flight rule, such as bouncing, plus a server target event.
3. Week 6: a second throwing style with its own lane and board.

## Checklist

- [ ] The first throw happens within 20 seconds of joining.
- [ ] A bad release still moves the player forward.
- [ ] The next zone is visible from the lane.
- [ ] Odds on screen match the server table.
- [ ] Automatic throwing obeys the same server timing as manual throwing.
