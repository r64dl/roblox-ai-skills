# Minigame parties: deeper design

## Growing the contract

As games differ, add optional fields and give every one a default in the host.

```luau
export type Player_ = Player
export type Context = { arena: Folder, players: { Player }, scores: { [Player]: number } }

export type Minigame = {
	name: string,
	rule: string,
	min: number,
	max: number,
	seconds: number,
	teams: number,
	start: (Context) -> (),
	isOut: ((Context, Player) -> boolean)?,
	ranking: ((Context) -> { Player })?,
}

local function byScore(ctx: Context): { Player }
	local order = table.clone(ctx.players)
	table.sort(order, function(a, b)
		return (ctx.scores[a] or 0) > (ctx.scores[b] or 0)
	end)
	return order
end

return byScore
```

Keep each minigame in its own ModuleScript with its arena model. A new game then adds one file and nothing else.

## The first twelve

Vary the skill so different players shine.

| Skill | Game idea | Round |
| --- | --- | --- |
| Jumping | Sweeping beam | 40 s |
| Memory | Show a floor pattern, then hide it | 30 s |
| Reaction | Grab the flag on a signal | 20 s |
| Aim | Throw at moving targets | 45 s |
| Driving | Bumper karts on ice | 60 s |
| Teamwork | Carry blocks to build a tower | 90 s |
| Guessing | Which cup hides the ball | 20 s |
| Balance | A tilting plate | 45 s |
| Collecting | Catch falling stars | 30 s |
| Timing | Stop a moving bar | 20 s |
| Hiding | Blend with statues | 60 s |
| Luck and nerve | Choose doors, no spending | 25 s |

## Writing a new minigame

Write the rule sentence first. If it needs the word except, simplify the game. Then answer five questions before building: how does a player win, how are they removed, what happens if nobody is removed, what happens if everyone is removed at once, and what must be undone afterwards. A tie on the last step is common in falling games, so compare the time each player went out and reward the latest.

Test a new game with gray parts and two people. Keep it only if both want to play it again. Then add one visual theme, one sound for the start and one for being out. Give the arena a clear edge, a spawn spread that does not favor anyone and a ceiling or barrier that stops players from waiting out the game somewhere unintended.

When the player count is odd in a team game, give the smaller side a small edge such as an extra life instead of leaving someone out.

## Match scoring

For a match of five games, give points by placing: 5, 3, 2, then 1 for taking part. Break ties with one short sudden-death game. Show the standings after each game so trailing players have a target.

## Picking fairly

Draw from a shuffled bag instead of pure chance, so every game appears once before any repeats. Weight new games higher for their first week, and skip games whose limits do not fit the current crowd. If you add voting, offer three cards, count only living connected players and break ties at random.

## Table duels

A variant with tables of two to four avoids waiting for a whole server. Sitting down queues you, a second player or a computer opponent starts it, and leaving the seat forfeits. Run each table with its own context and its own cleanup list, so dozens of small matches live side by side. Only the seated players may send that table's inputs.

## Out players

Let them float as ghosts, place a harmless vote, cheer with effects or jump back into the lobby. Never make a player wait longer than one round.

## Progression

Wins unlock lobby toys and titles. A collection book of minigames with a star for winning each one gives completionists a path. Daily goals such as play three memory games spread attention across the list (`roblox-quests`).

## Server size and social play

Keep parties together on teleport, let friends choose the same team, and add a private server option where the host picks games.

## Performance

- Parent arenas after building them, not part by part into the workspace.
- Destroy the arena folder and disconnect every connection through the cleanup list.
- Move hazards on the client from a shared start time and check hits on the server with simple math.
- Store arenas in ServerStorage and clone them.

## Touch, gamepad and access

Each game should need at most movement, jump and one action button. Use the same button in the same place. Do not build games that rely only on color or sound; add patterns, shapes and text. Offer reduced flashing.

## First three updates

1. Cut or fix the two games where players leave most.
2. Three new games and a vote screen.
3. Match mode with standings and a private host panel.

## Checklist

- [ ] A stranger understands each rule before the countdown ends.
- [ ] Every game has a time limit and a winner rule.
- [ ] Cleanup restores speed, tools, camera and lighting.
- [ ] Games are filtered by player count.
- [ ] No round result depends on a client report.
