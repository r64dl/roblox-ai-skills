---
name: roblox-minigame-party
description: Build a minigame party game with a plug-in minigame contract, fair picking by player count, safe cleanup, spectating and party-friendly rewards. Use for round-based party collections, duel tables and festival stalls.
license: MIT
metadata:
  category: games-party
---

# Minigame parties

A party game is a promise of variety: something new every minute, simple enough to learn while the countdown runs, and always another chance. The collection matters more than any single game in it.

Real games of this type, with links, prices and thumbnail notes, are in `references/games.md`. The minigame list, scoring and controls are in `references/design.md`.

## Core loop

1. Gather in a lobby that has something to poke.
2. Show the next minigame with a one-line rule and a picture.
3. Play for 20 to 90 seconds.
4. Celebrate winners, give everyone something.
5. Back to the lobby, or straight into the next.

## Pick a version

| Version | What the player loves | Must be excellent |
| --- | --- | --- |
| Whole-server rounds | Crowd chaos | Readability with 20 players |
| Table duels | Short matches with one person | Instant matching and bots |
| Match of several games | A winner of the night | Scoring and tiebreaks |
| Hosted modes | Choosing what friends play | Party and invite flow |
| Festival stalls | Walking around trying things | Many small stations |

## Build order

1. The minigame contract and two tiny games. Swap between them ten times in a row.
2. Lobby, countdown and winner screen (`roblox-round-system`).
3. Six games that ask for different skills.
4. Coins, wins and cosmetics (`roblox-player-data`).
5. Spectating and parties (`roblox-teleport-matchmaking`).
6. One new minigame every week or two.

## The key system

Every minigame follows the same contract: how many players it needs, how to build itself, and how to tell who is still in. The host does the rest, including cleanup, so a buggy minigame cannot break the next one.

```luau
-- ServerScriptService/Host.server.luau
local Players = game:GetService("Players")

type Context = { arena: Folder, players: { Player }, alive: { [Player]: boolean }, cleanup: { () -> () } }
type Minigame = { name: string, min: number, seconds: number, start: (Context) -> () }

local function fallingTiles(ctx: Context)
	local tiles: { BasePart } = {}
	for x = 1, 8 do
		for z = 1, 8 do
			local tile = Instance.new("Part")
			tile.Anchored = true
			tile.Size = Vector3.new(7, 1, 7)
			tile.Position = Vector3.new(x * 8, 100, z * 8)
			tile.Parent = ctx.arena
			table.insert(tiles, tile)
		end
	end
	for _, player in ctx.players do
		if player.Character then
			player.Character:PivotTo(CFrame.new(math.random(16, 56), 106, math.random(16, 56)))
		end
	end
	local thread = task.spawn(function()
		task.wait(3)
		while #tiles > 0 do
			local tile = table.remove(tiles, math.random(#tiles)) :: BasePart
			tile.Color = Color3.fromRGB(255, 80, 80)
			task.delay(1, tile.Destroy, tile)
			task.wait(0.4)
		end
	end)
	table.insert(ctx.cleanup, function()
		if coroutine.status(thread) ~= "dead" then
			task.cancel(thread)
		end
	end)
end

local GAMES: { Minigame } = {
	{ name = "Falling Tiles", min = 1, seconds = 45, start = fallingTiles },
}
local lastName = ""

local function pick(count: number): Minigame?
	local options = {}
	for _, game_ in GAMES do
		if count >= game_.min and (game_.name ~= lastName or #GAMES == 1) then
			table.insert(options, game_)
		end
	end
	return if #options > 0 then options[math.random(#options)] else nil
end

local function ready(): { Player }
	local list = {}
	for _, player in Players:GetPlayers() do
		local humanoid = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
		if humanoid and humanoid.Health > 0 and not player:GetAttribute("Afk") then
			table.insert(list, player)
		end
	end
	return list
end

local function stillIn(ctx: Context, player: Player): boolean
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	return player.Parent == Players and humanoid ~= nil and humanoid.Health > 0 and character ~= nil
		and character:GetPivot().Position.Y > 80
end

local function play(chosen: Minigame, players: { Player })
	local arena = Instance.new("Folder")
	arena.Name = "Arena"
	arena.Parent = workspace
	local ctx: Context = { arena = arena, players = players, alive = {}, cleanup = {} }
	for _, player in players do
		ctx.alive[player] = true
	end
	lastName = chosen.name
	local ok, err = pcall(chosen.start :: (Context) -> any, ctx)
	if ok then
		local ends = os.clock() + chosen.seconds
		local needed = math.min(#players - 1, 1)
		repeat
			task.wait(0.2)
			local count = 0
			for player, alive in ctx.alive do
				if alive and stillIn(ctx, player) then
					count += 1
				else
					ctx.alive[player] = false
				end
			end
		until count <= needed or os.clock() >= ends
		for player, alive in ctx.alive do
			if player.Parent == Players then
				local prize = if alive then 25 else 5
				player:SetAttribute("Coins", (tonumber(player:GetAttribute("Coins")) or 0) + prize)
			end
		end
	else
		warn(chosen.name, err)
	end
	for _, undo in ctx.cleanup do
		pcall(undo)
	end
	arena:Destroy()
	for _, player in players do
		if player.Parent == Players and player.Character then
			player.Character:PivotTo(CFrame.new(0, 10, 0))
		end
	end
end

while true do
	task.wait(8)
	local players = ready()
	local chosen = pick(#players)
	if chosen then
		play(chosen, players)
	end
end
```

The height test suits falling games. Give other minigames their own `isOut` function in the contract when you add them.

## Starting numbers

Starting points to test.

| Thing | Start with |
| --- | --- |
| Intermission | 8 to 15 s |
| Rule card | 5 words to 1 sentence, 3 s |
| Round length | 20 to 60 s |
| Games at launch | 8 to 12 |
| Winner reward to loser reward | About 5 to 1 |
| Server size | 12 to 20, or 2 to 4 per table |

## Map and interface

- Put the lobby above or beside the arena so waiting players watch.
- Same place for timer, rule and survivors in every game.
- Show controls as icons on the rule card.
- Vote between three games if players ask for choice.

## Money

Party games sell cosmetics, chairs, pets, emotes, win effects, double rewards and a choice of next game. `references/games.md` shows real listings. A paid game choice should not repeat back to back. Avoid power that decides rounds, since a party stops being fun when one guest brought a better toy.

## Common mistakes

- One broken minigame stalls the loop. Wrap, time out and clean up.
- Long rules.
- Out players with nothing to do.
- Twenty games that are all dodging falling things.
- Leftover parts, connections or changed walk speeds.

## Test before launch

- Run every game with 1, 2 and a full server.
- Leave and reset during each phase.
- Force an error inside a game. The next round must start.
- Play twenty rounds and check memory and part count.

## Related skills

`roblox-round-system`, `roblox-teleport-matchmaking`, `roblox-events-cleanup`, `roblox-player-data`, `roblox-leaderboards`

## Official docs

- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- [Teleporting](https://create.roblox.com/docs/projects/teleport)
- [Remote events](https://create.roblox.com/docs/scripting/events/remote)
