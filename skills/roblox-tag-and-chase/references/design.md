# Tag and playground games: deeper design

## Modes as rules on one tag

```luau
export type Mode = {
	name: string,
	onTag: "pass" | "infect" | "freeze" | "eliminate",
	roundSeconds: number,
	chaserSpeed: number,
	rescueSeconds: number?,
}

local MODES: { Mode } = {
	{ name = "Bomb", onTag = "pass", roundSeconds = 90, chaserSpeed = 17 },
	{ name = "Infection", onTag = "infect", roundSeconds = 120, chaserSpeed = 17 },
	{ name = "Freeze", onTag = "freeze", roundSeconds = 120, chaserSpeed = 18, rescueSeconds = 1.5 },
}

return MODES
```

Freeze tag needs a rescue that takes a moment of standing close, and a few seconds of safety after it, or the chaser just waits beside the statue.

## Musical chairs variant

Spawn one chair fewer than the players left. The server picks when the music stops, at a random time, and awards each chair to the first character it finds close enough. Do not let clients claim seats.

```luau
local function claim(chairs: { BasePart }, players: { Player }, taken: { [BasePart]: Player }, seated: { [Player]: boolean })
	for _, player in players do
		local character = player.Character
		if seated[player] or not character then
			continue
		end
		local position = character:GetPivot().Position
		for _, chair in chairs do
			if not taken[chair] and (chair.Position - position).Magnitude < 4 then
				taken[chair], seated[player] = player, true
				break
			end
		end
	end
end

return claim
```

Run it every Heartbeat for a few seconds. Sitting before the music stops must not count, so block claims until then, and nudge anyone camping on a chair.

## Dodgeball variant

The client sends aim direction. The server checks the player holds a ball, spawns it, and moves it with short raycasts each frame. A catch is valid if the button was pressed within about a quarter second of impact while facing the ball. See `roblox-projectiles`.

## Fairness across devices

Phone players turn more slowly than mouse players. Measure how often each device group is tagged and how long they stay it. If phones lose far more often, widen the tag button's aim assist and reduce camera work, instead of giving hidden speed boosts that others cannot see.

## Infection balance

Start with one chaser for every eight players, hold them for five seconds, and give the last three runners a short sprint and a visible reward timer. Without that, the final minute is a crowd cornering one person, which feels bad for both sides. If nobody is caught in the first twenty seconds, show chasers an arrow to the nearest runner.

## Ability rules

If you add powers, give each a clear tell, a cooldown shown over the player and one counter. A dash is beaten by a turn, a jump pad by waiting below. Skip anything that stops another player from moving for more than a second. The server checks cooldowns and ownership; the client only asks.

## Map design

| Feature | Why |
| --- | --- |
| Figure eight paths | Chases keep moving |
| One high route | Skill and lookouts |
| A risky shortcut | Comebacks |
| Low walls to vault | Breaking line of sight |

Avoid single ladders where a chaser can simply wait.

## Reading a chase

Watch where tags happen. A corner that collects most of them needs a second exit. A tower nobody can reach needs a second way up for the chaser, such as a jump pad with a short cooldown. After each change, check that the longest chase can still end before the timer does.

## Progression

Count tags, survivals, rescues and wins. Unlock trails and tag effects. A ranked queue needs equal movement for all and protection against friends feeding wins.

## Server size and social play

Eight to twelve per arena. For very large lobbies, use several bombs. Turn off character collisions so bodies cannot block doors.

## Performance

- Keep the position history short, as in the sample.
- Do effects such as glow and ticking on clients.
- Send tag requests only when the local check says a target is in range, and limit the rate on the server.

## Touch, gamepad and access

One tag button, large, near jump, with auto-aim at the closest valid target in front. Mark roles with shape and icon as well as color. Make the countdown visible and audible, and offer reduced shake and flash.

## First three updates

1. Tune range and speeds from real matches.
2. Add one mode and one map.
3. Add daily goals and trail rewards.

## Checklist

- [ ] Both players agree a tag was fair at normal delay.
- [ ] No instant tag-back.
- [ ] Leaving never leaves the game without a chaser.
- [ ] Out players rejoin within a minute.
- [ ] Paid items are clearly shown and kept out of ranked.
