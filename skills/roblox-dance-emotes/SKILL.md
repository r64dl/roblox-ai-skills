---
name: roblox-dance-emotes
description: Build a dance and emote hangout with synced group dancing, an emote menu, song-timed routines and formations. Use for emote testers, dance floors, random play dance or dance battles.
license: MIT
metadata:
  category: games-media-social
---

# Dance and emote hangouts

People come to look good together. The whole game rests on one moment: you tap a stranger and both avatars move on the same beat. If that moment drifts by half a second, the magic is gone.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. Data, formations and controls are in `references/design.md`.

## Core loop

1. Arrive on a lit floor where someone is already dancing.
2. Open the emote list and try moves until one feels like you.
3. Tap a dancer to sync, or gather followers of your own.
4. Show off: change outfit, pose for a screenshot, join a timed routine or battle.
5. Save favorites, earn a few new moves, and come back for the next set.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Emote sandbox | Trying hundreds of moves | Search, favorites, instant playback |
| Dance studio | Running a group routine | Host panel, formations, private servers |
| Random play | Knowing the song first | Audio timing and fair turns |
| Note-hitting dance | Performing well | Input timing on touch |
| Dance battle | Winning a crowd | Short turns, voting that resists friends |

## Build order

1. One floor, four animations you own, a menu and a stop button.
2. Follow a dancer with shared timing. Test with two devices side by side.
3. Favorites and speed control, saved (`roblox-player-data`).
4. Outfit changing (`roblox-avatar-appearance`).
5. A music schedule, lights on the beat (`roblox-audio`) and one group event.

Only play animations your game is allowed to use. Upload your own or check the permissions of each asset, and use licensed or owned music.

## The key system

The server does not animate anyone. It records who leads, which dance they chose and the server time it began. Each client plays the track on its own character and jumps to the right point, so a follower who joins late is still on beat.

```luau
-- ServerScriptService/DanceSync.server.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local DANCES: { [string]: string } = {
	Sway = "rbxassetid://0", -- replace with animations you own
	Spin = "rbxassetid://0",
	Wave = "rbxassetid://0",
}
local MAX_FOLLOW_DISTANCE, COOLDOWN = 30, 0.5

local remote = Instance.new("RemoteEvent")
remote.Name = "Dance"
remote.Parent = ReplicatedStorage

local lastAction: { [Player]: number } = {}
local following: { [Player]: Player } = {}

local function publish(player: Player, id: string?, startedAt: number?)
	player:SetAttribute("DanceId", id)
	player:SetAttribute("DanceStart", startedAt)
end

local function rootOf(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

local function copyToFollowers(leader: Player)
	local id = leader:GetAttribute("DanceId")
	local startedAt = leader:GetAttribute("DanceStart")
	for follower, target in following do
		if target == leader then
			publish(follower, id :: string?, startedAt :: number?)
		end
	end
end

local function stop(player: Player)
	following[player] = nil
	publish(player, nil, nil)
	copyToFollowers(player)
end

remote.OnServerEvent:Connect(function(player: Player, action: unknown, value: unknown)
	local now = os.clock()
	local tooSoon = now - (lastAction[player] or 0) < COOLDOWN
	if action == "Stop" then
		stop(player) -- stopping is never rate limited
		return
	elseif tooSoon then
		return
	end
	lastAction[player] = now

	if action == "Play" and typeof(value) == "string" and DANCES[value] then
		following[player] = nil
		publish(player, DANCES[value], workspace:GetServerTimeNow())
		copyToFollowers(player)
	elseif action == "Follow" and typeof(value) == "Instance" and value:IsA("Player") then
		local leader: Player = following[value] or value -- follow the head of the line, never a chain
		local mine, theirs = rootOf(player), rootOf(leader)
		if leader == player or not mine or not theirs then
			return
		end
		if (mine.Position - theirs.Position).Magnitude > MAX_FOLLOW_DISTANCE then
			return
		end
		if leader:GetAttribute("NoFollow") == true then
			return
		end
		for follower, target in following do
			if target == player then
				following[follower] = leader
			end
		end
		following[player] = leader
		copyToFollowers(leader)
	end
end)

Players.PlayerRemoving:Connect(function(player)
	following[player] = nil
	for follower, target in following do
		if target == player then
			stop(follower)
		end
	end
	lastAction[player] = nil
end)
```

The client watches `DanceId` and `DanceStart` on players and seeks its own track. That half is in `references/design.md`.

## Starting numbers

These are starting points to test, not measured results.

| Thing | Start with |
| --- | --- |
| Free dances at launch | 30 to 60, sorted into 5 or 6 groups |
| Time from join to first dance | Under 15 seconds |
| Follow range | 30 studs |
| Action cooldown | 0.5 s |
| Playback speed slider | 0.5 to 2 times |
| Floor size | Room for 20 avatars 5 studs apart |
| Song set | 3 to 4 songs, then a short break |

## Map and interface

- One main floor in view from spawn, plus two quieter corners for small groups.
- A mirror wall or a preview window lets players see their own move.
- The emote list needs search, favorites and recent. It should cover less than half of a phone screen.
- Put Sync above any tapped dancer, and a large Stop button always in reach.
- Add a free camera or a zoom for screenshots, and a hide-interface button.

## Money

The passes seen in this type sell longer or wider control: extra time, any avatar size, free camera, custom titles, stage hosting and cosmetic props such as glow sticks. `references/games.md` lists real prices. Syncing and a healthy set of dances stay free, because the crowd is the product. Catalog emotes that players buy should go through the official purchase prompt, with the real price shown.

## Common mistakes

- Every client starting the animation at its own moment, so lines look ragged.
- Followers of followers, which leaves loops and broken chains.
- No way to refuse followers. Some players do not want to be copied.
- A menu with 500 entries and no search.
- Forced music with no volume slider.
- Flashing lights with no option to turn them down.

## Test before launch

- Two phones side by side on the same dance. Join late on one and compare.
- The leader resets, leaves and teleports while being followed.
- Spam Play and Follow from a test script and watch the server.
- Twenty dancers on a low-end phone.
- A new player finds Stop without help.

## Related skills

`roblox-animation`, `roblox-audio`, `roblox-avatar-appearance`, `roblox-social-features`, `roblox-secure-remotes`, `roblox-ui-design`

## Official docs

- [Emotes](https://create.roblox.com/docs/characters/emotes)
- [Using animations](https://create.roblox.com/docs/animation/using)
- [Audio assets](https://create.roblox.com/docs/audio/assets)
