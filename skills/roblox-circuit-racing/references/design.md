# Circuit and formula racing: deeper design

## Track and event data

```luau
export type TrackDef = {
	id: string,
	laps: number,
	minimumLap: number,
	pitFrom: number,
	pitTo: number,
}

export type Compound = { name: string, grip: number, wearPerLap: number }

export type Result = { userId: number, laps: number, time: number, penalty: number }

local COMPOUNDS: { Compound } = {
	{ name = "Soft", grip = 1.05, wearPerLap = 0.16 },
	{ name = "Medium", grip = 1.0, wearPerLap = 0.10 },
	{ name = "Hard", grip = 0.96, wearPerLap = 0.06 },
}

local function gripNow(compound: Compound, lapsUsed: number): number
	local wear = math.clamp(lapsUsed * compound.wearPerLap, 0, 1)
	local cliff = math.max(wear - 0.7, 0) * 0.5
	return compound.grip * (1 - wear * 0.08 - cliff)
end

local function classify(results: { Result }): { Result }
	table.sort(results, function(a, b)
		if a.laps ~= b.laps then
			return a.laps > b.laps
		end
		return a.time + a.penalty < b.time + b.penalty
	end)
	return results
end

return { COMPOUNDS = COMPOUNDS, gripNow = gripNow, classify = classify }
```

Classify by laps first, then time plus penalty. A lapped car must never beat the leader because its clock is shorter.

## Pit stops

A stop is a short game inside the race. The driver chooses a compound before entering, follows the limited lane, stops on a box and presses as each of four prompts appears. A clean stop takes about 3 seconds, a missed prompt adds one. The server starts the clock when the car is still inside the box and refuses the choice after service begins.

Offer strategy only if it changes something. With two compounds, a soft should win short runs and lose over long ones. Test by simulating whole races with the wear numbers before drivers ever see them.

## Slipstream and passing tools

A following car within a few lengths gets less drag. An optional overtake boost with limited charge, usable when close behind, creates passes without ramming. Show the charge near the speedometer.

## Fair contact

- Ghost cars that are far apart in speed, such as a lapped car or one that just respawned, for two seconds.
- Count heavy rear impacts in ranked races and add a time penalty to the car behind, but only when the gap closed fast. Start with warnings.
- Never let a reset place a car on the racing line in front of traffic.

## Qualifying and the start

Qualifying can run with everyone on track and collisions off. The grid order follows the best valid lap. For the start, the server sets lights on a shared clock and releases cars at a random moment. A car that moves before release is read from the server's position samples and given a time penalty, not a restart.

## Championships and progression

| Stage | Cars | Unlocks |
| --- | --- | --- |
| Karts | Equal, slow | Lines and braking |
| Junior single seaters or small touring cars | Equal | Slipstream |
| Top class | Setup choices | Tires and pit stops |
| Endurance event | Shared car | Driver swaps |

Weekly time trials with a fixed car give lone players something to chase. Points over several races make a championship worth returning for.

## Track content

Give each circuit a character: a fast flowing one, a tight street one, a hilly one, and one with rain. Name and draw your own, and do not trace famous real layouts if your game presents them under their names or branding. Signature corners should be easy to name in chat.

## Server size

Lobbies of 12 to 20 give a full grid plus spectators. Use reserved servers for ranked grids (`roblox-teleport-matchmaking`).

## Performance

- Far cars need no wheel rotation, sparks or engine detail.
- Grandstand crowds should be flat images or very few repeated meshes.
- Keep barriers as simple collision boxes under detailed visuals.
- Turn on streaming with enough radius to cover a straight at top speed, and test pop-in from the cockpit.

## Controls

| Action | Keyboard | Gamepad | Touch |
| --- | --- | --- | --- |
| Throttle, brake | W, S | Right and left triggers | Pedals on the right |
| Steer | A, D | Left stick | Arrows, or optional tilt |
| Boost | Shift | X | One button above the throttle |
| Camera | V | Y | Small button at top |
| Reset to track | R | D-pad down, held | Button shown when stopped |

Keyboard steering needs smoothing, and reduces with speed. Triggers should be analog.

## Accessibility

Offer brake assist, steering assist, automatic gears and larger timing text. Flags need names and shapes, not colors alone. Allow camera shake and speed blur to be turned off.

## First three updates

1. Week 1: handling feedback, penalty messages and a second track.
2. Week 3: weekly time trial with a board and ghost.
3. Week 6: championship points and private lobby race control.

## Checklist

- [ ] A new player can finish a lap without leaving the track more than once.
- [ ] Sector delta appears within a second of crossing.
- [ ] Every penalty names its reason.
- [ ] Results order matches laps, time and penalties.
- [ ] Ranked cars are equal in speed.
