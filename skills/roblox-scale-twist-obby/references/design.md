# One twist obbies: deeper design

## Choosing a twist

A twist is good when a stranger can predict how it will feel, it changes what obstacles mean, and it can keep growing. Score ideas on those three before building.

| Twist | New obstacle it allows | Where it runs out |
| --- | --- | --- |
| Shrinking | Keyholes, desk drawers, grass forests | Too small to see |
| Growing | Stepping over rooms, weak floors | Camera and ceilings |
| Speed | Long gaps, moving walls | Loss of control |
| No jump | Ramps, launchers, ice | Few tools without care |
| Heavy | Seesaws, breaking tiles | Feels slow |

## Stat table and tuning

Before building, print the body for every tenth stage and build a small test ramp for each row. With the sample formula:

| Stage | Scale | Walk speed | Jump height |
| --- | --- | --- | --- |
| 1 | 1.00 | 16 | 7.2 |
| 21 | 0.58 | 12.3 | 5.5 |
| 41 | 0.34 | 10.2 | 4.6 |
| 61 | 0.20 | 9 | 4 |

The character shrinks to a fifth, but speed and jump stay above half. A tiny body therefore feels nimble compared with its size, and gaps do not have to become microscopic. If you want the opposite feeling, tie both stats directly to scale and shorten every gap with them.

Change the formula only after checking the stages it affects. A lower jump can quietly make an old stage impossible, so keep a list of the tallest step and longest gap in each stage and test them against the new numbers.

## Camera and sense of scale

A shrunk character in an unchanged camera just looks far away. Set the camera's maximum zoom distance from the scale on each client, add dust motes and larger footstep sounds that pitch up, and place one familiar object per screen. When growing, raise ceilings early and fade walls that block the view.

## Speed gain variant

The server counts distance it can see and turns it into a speed stat with a limit. Do not let the client report steps.

```luau
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local last: { [Player]: Vector3 } = {}
local bank: { [Player]: number } = {}

RunService.Heartbeat:Connect(function(dt)
	for _, player in Players:GetPlayers() do
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if not root or not root:IsA("BasePart") or not humanoid then
			continue
		end
		local previous = last[player]
		last[player] = root.Position
		if previous and humanoid.MoveDirection.Magnitude > 0.1 then
			local moved = math.min((root.Position - previous).Magnitude, humanoid.WalkSpeed * dt * 1.2)
			bank[player] = (bank[player] or 0) + moved
			local steps = math.floor(bank[player] / 4)
			if steps > 0 then
				bank[player] -= steps * 4
				local points = (tonumber(player:GetAttribute("Speed")) or 0) + steps
				player:SetAttribute("Speed", points)
				humanoid.WalkSpeed = math.min(16 + math.sqrt(points), 90)
			end
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	last[player], bank[player] = nil, nil
end)
```

The square root keeps early steps exciting and late numbers controllable. Show the big number on screen while the real speed grows gently.

## Random effect variant

Keep a list of effects with a duration and an undo function. Never stack two on one player, never start one during a checkpoint respawn, and announce it one second early.

## Content plan

| Stages | Section | Lesson |
| --- | --- | --- |
| 1 to 10 | Bedroom floor | The twist is real |
| 11 to 25 | Desk | First tight fits |
| 26 to 40 | Kitchen | Moving hazards look huge |
| 41 to 60 | Garden | Finale at the smallest size |

Each section needs one set piece that players screenshot, such as riding a spoon.

## Progression

Stage number is the main goal. Add a second world with the twist reversed, a timed run for finishers and collectibles hidden where only a certain size fits. A stage select lets players revisit sizes they enjoyed.

## Server size and social play

Ten to twenty players. Seeing someone much smaller or faster shows what comes next. Turn off collisions between characters with `roblox-collision-groups`, or large players will block small ones.

## Performance

- Tiny stages still use normal-size physics limits, so avoid parts thinner than about 0.2 studs.
- Reuse stage models, stream the map and keep checkpoint floors loaded.
- Update speed stats on change, not every frame.

## Touch, gamepad and access

Default controls cover movement. Zoom the camera in with shrinking so touch players can see, and keep the stage skip button away from the jump button. Outline key platforms, offer a reduced motion setting for high speeds and widen the field of view only a little.

## First three updates

1. Fix stages with the most falls at the smallest sizes.
2. Twenty new stages in a new setting.
3. A second world with a related twist.

## Checklist

- [ ] The title states the twist.
- [ ] Stage 2 already feels different.
- [ ] Every gap was tested at its stage's stats.
- [ ] Rejoining restores stage and body.
- [ ] Purchases never decide whether a stage is possible.
