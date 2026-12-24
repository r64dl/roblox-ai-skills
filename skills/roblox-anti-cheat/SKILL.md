---
name: roblox-anti-cheat
description: Detect and limit speed hacks, teleporting, flying, remote spam and farming with server checks that forgive lag. Use when players cheat or before launching anything competitive.
license: MIT
metadata:
  category: security
---

# Anti cheat

## Priorities

1. **Make cheating useless.** The server decides damage, money and progress. Fixes most of it.
2. **Check movement** within wide limits.
3. **Watch statistics** for impossible results.
4. Client-side detection last. It can always be removed by the exploiter.

## Movement check

```luau
local Players = game:GetService("Players")
local INTERVAL, TOLERANCE, LIMIT = 0.5, 1.5, 6
type Track = { position: Vector3, strikes: number, graceUntil: number }
local tracks: { [Player]: Track } = {}

-- call this before any legitimate teleport, dash or launch
local function allowMove(player: Player, seconds: number)
	local track = tracks[player]
	if track then
		track.graceUntil = os.clock() + seconds
	end
end

task.spawn(function()
	while true do
		local dt = task.wait(INTERVAL)
		for _, player in Players:GetPlayers() do
			local character = player.Character
			local humanoid = character and character:FindFirstChildOfClass("Humanoid")
			local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
			if not humanoid or not root or humanoid.Health <= 0 or humanoid.SeatPart then
				tracks[player] = nil
				continue
			end
			local track = tracks[player]
			if not track then
				tracks[player] = { position = root.Position, strikes = 0, graceUntil = os.clock() + 2 }
				continue
			end
			local moved = (root.Position - track.position) * Vector3.new(1, 0, 1)
			local allowed = humanoid.WalkSpeed * dt * TOLERANCE + 4
			if moved.Magnitude > allowed and os.clock() > track.graceUntil then
				track.strikes += 1
				if track.strikes >= 3 then
					root.CFrame = CFrame.new(track.position) * root.CFrame.Rotation -- put them back
				end
				if track.strikes >= LIMIT then
					warn(`[anticheat] {player.UserId} moved {moved.Magnitude // 1} studs in {dt} s`)
				end
			else
				track.strikes = math.max(0, track.strikes - 0.2)
			end
			if track.strikes < 3 then
				track.position = root.Position
			end
		end
	end
end)

Players.PlayerRemoving:Connect(function(player)
	tracks[player] = nil
end)
print(allowMove)
```

Use the speed the **server** set. The client's changes to its own `WalkSpeed` do not replicate, so the server's value stays honest.

## Responses, gentlest first

Ignore the request, put the player back, remove the reward, flag for review, kick, ban. Never ban automatically on one signal. Lag, elevators, vehicles, knockback and bugs all look like cheating.

## More

- **Farming bots**: lower rewards for repeated identical actions, and give nothing for killing new spawns.
- **Statistics**: log earnings per minute. Look at the top 0.1%.
- **Device trust**: `IntegrityService` reports how trustworthy a device is on supported platforms. Use it to route ranked players, not as proof. `Unknown` does not mean bad.
- **Honeypots**: a remote no real client uses. Any call to it is a strong signal.
- Do not publish thresholds, and do not tell a cheater which check caught them.
- For fair movement in shooters or racing, use the server authority model.

## Related skills

`roblox-secure-remotes`, `roblox-server-authority`, `roblox-moderation-bans`

## Official docs

- [Server-side detection and consequencing](https://create.roblox.com/docs/scripting/security/server-side-detection)
- [Defensive design tactics](https://create.roblox.com/docs/scripting/security/defensive-design)
- [Network ownership, movement validation, and physics](https://create.roblox.com/docs/scripting/security/network-ownership)
- [Device trust](https://create.roblox.com/docs/scripting/security/device-trust)
