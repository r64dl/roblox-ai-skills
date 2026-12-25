# Social deduction: deeper design

## Roles as data

Start with two roles, then add one at a time. Every extra role must change what others have to consider.

```luau
export type Side = "guests" | "traitors" | "neutral"

export type RoleDef = {
	id: string,
	side: Side,
	card: string, -- one sentence shown to the player
	nightAction: ("check" | "protect" | "strike")?,
	minPlayers: number,
}

local function deck(roles: { RoleDef }, players: number): { RoleDef }
	local result: { RoleDef } = {}
	for _, role in roles do
		if players >= role.minPlayers and #result < players then
			table.insert(result, role)
		end
	end
	return result
end

return { deck = deck }
```

Good early additions: a checker who learns one player's side, a protector who blocks one strike, and a neutral who wins by being voted out. Keep checker results private and allow mistakes to be possible, or the game is solved on night one.

## Evidence is the content

| Source | What it tells | Cost to the liar |
| --- | --- | --- |
| Visible task with a progress effect | This player really worked | Must stand near and fake it |
| Footprints or wet marks that fade | Someone passed here | Must take another route |
| A camera room | Partial views | Must disable it, which is loud |
| Door log with a time | Which door, not who | Forces a timeline |
| Body or scene left behind | Where and roughly when | Needs an alibi |

Give innocents reasons to move in pairs and reasons to split. If everyone travels together, add tasks in opposite corners.

## Night phase for table mafia

Run it as a list of prompts with one shared timer. Send a prompt to every player, including a meaningless one to civilians, so nobody is identified by being busy. Resolve all actions together after the timer: protections first, then strikes, then checks. Players who leave have their action dropped.

## Mimic variant

The copy uses a friend's appearance, so the team needs checks: a shared password shown only at the start, a gesture only real players can do, or an item the copy cannot hold. Copying appearance is possible with character descriptions. Do not record or replay players' voices or typed messages to build the mimic. Use your own recorded lines.

## Action variant

One hidden attacker, one defender with a ranged tool, the rest unarmed. If the defender falls, the tool can be picked up. A wrong shot costs the shooter. Validate hits on the server (`roblox-raycasting`), and give the attacker and defender the same input quality on touch with mild aim help for thrown or fired items.

## Talk, safety and moderation

- Use the built-in text chat so messages are filtered. Filter any custom text such as notes or lobby names.
- Offer quick phrases: "I saw you", "I was in the library", "Follow me". Young players and phone players need them.
- Add report and block buttons on the vote screen.
- Separate ghost chat from living chat.
- Accusation games can turn into bullying. Give vote counts without piling insults, and let private servers change rules.

## Progression

Reward playing a role well: correct votes, tasks done, surviving, fooling others. Titles and skins work better than power. Show a round summary that replays who did what, which teaches new players how liars work.

## Server size and social play

Six to twelve is the sweet spot for talk. Larger lobbies should split into tables or match servers. Late joiners watch as ghosts until the next round. Keep friends together when teleporting, and do not hide that they are friends.

## Performance

Simple. Watch lighting and vision effects on phones, and clean up all round objects and connections (`roblox-events-cleanup`). With instance streaming, make sure meeting spots are loaded before moving players there.

## Touch and gamepad

One contextual action button for use, report and strike. The vote screen should be a grid with large cells, navigable with gamepad selection, and confirm before locking the vote.

## Accessibility

Identify players by number and symbol as well as color. Give captions for alarms, generous reading time on role cards, and a way to reread the rules during play.

## First three updates

1. Week 1: balance from win rates by player count, fix hiding spots and clipping.
2. Week 3: one role and one evidence tool.
3. Week 6: a new map and private lobby settings.

## Checklist for a designer

- [ ] A new player knows how to win within ten seconds of the role card.
- [ ] Every round leaves at least one clue.
- [ ] Out players stay for the reveal.
- [ ] No purchase gives information or votes.
- [ ] The game works for players who never type.
