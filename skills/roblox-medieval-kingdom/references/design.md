# Medieval kingdoms: deeper design

## Data model

```luau
export type Role = {
	id: string,
	costume: string,
	tool: string?,
	wage: number,
	standingNeeded: number,
	maxPerServer: number?,
}

export type Profile = {
	version: number,
	coins: number,
	standing: { [string]: number },
	title: string?,
	home: { furniture: { { id: string, x: number, y: number, z: number, turn: number } } },
	outfits: { string },
}

local Baker: Role = {
	id = "Baker",
	costume = "Apron",
	tool = "Peel",
	wage = 12,
	standingNeeded = 0,
}

return Baker
```

Standing grows by doing a job and helping others. It unlocks titles and clothes, and is never spent.

## Jobs that need each other

| Job | Makes | Needs |
| --- | --- | --- |
| Farmer | Wheat | A mill |
| Miller and baker | Bread | Wheat |
| Smith | Tools and horseshoes | Ore from miners |
| Herald | Calls events | A crowd |
| Healer | Remedies | Herbs |

Let a single player still earn alone with a computer buyer at a lower price, so a quiet server works. Make each job a short, physical action: carry the sack, pull the bread out, strike the anvil.

## Succession and politics

Rotate power so more players taste it. Options: first to the empty throne (simple), a vote from a fixed candidate list, or a tournament winner. After a reign, block the same player from claiming again for one turn. A monarch's tools should create events, such as opening the gates for a feast, sponsoring a joust or naming a royal baker, rather than punishments.

## Moderation for roleplay

Roleplay draws open-ended behavior, so plan for it before launch.

- Use Roblox's text chat so filtering applies, and filter any sign, title or name a player types.
- Give everyone block, mute and report within two taps.
- Never add marriage, dating or romance systems.
- Let players refuse being carried, seated, arrested for long or followed home.
- Keep private rooms visible to moderators and free of lockable traps.
- Read `roblox-content-policy` and `roblox-moderation-bans`, and answer the content maturity questions honestly.

## Siege and army variant

The crown becomes a commander. The server moves squads as one unit with a shared target, clients animate the soldiers, and a wall has health segments. Cap soldiers per player and test with a full server. Raid only players who opted in.

## Content plan

Launch with a village square, castle hall, market, farm, smithy, forest edge, six jobs, twenty outfits, a dozen props and three events. Invent your own kingdom, banner and legends rather than borrowing from a film or storybook brand.

## Progression

Homes, outfits, mounts and titles carry the long term. Release a small themed set each month and keep older sets available.

## Server size and social play

20 to 50 players. Below about 8, fill gaps with computer villagers. Private servers suit groups who run their own stories, so give the owner simple realm settings.

## Performance

Castles are part heavy. Reuse wall and window kits, load interiors with streaming, limit light sources and weld furniture.

## Controls and accessibility

Use proximity prompts for job and door actions so touch, mouse and gamepad work alike. Offer large name text, icons for roles and captions for announcements.

## First three updates

1. Fix role abuse found in reports.
2. A tournament ground with jousting or archery.
3. A new district with two linked jobs.

## Checklist

- [ ] A newcomer finds a job in under a minute.
- [ ] No role can trap another player for long.
- [ ] Every typed word is filtered.
- [ ] The realm still works with four players.
- [ ] Sold roles do not decide who rules.

## Homes and households

Give each player a cottage they can furnish from the first session, placed on a grid with rotate and undo (`roblox-placement-system`). Visitors may look around but not move or take anything unless the owner allows it, and the owner can ask anyone to leave. Larger houses, a shop front downstairs and a garden plot make good long-term goals. Load a home only when its owner is present, and clear it when they go, so plots never fill with absent players.

## Keeping the day moving

A slow cycle of morning, market, feast and night gives everyone a shared rhythm without scripting their stories. Change light and music, open different stalls and let one job matter more at each hour. Keep a full cycle near 15 minutes so a short visit sees most of it, and never make night so dark that a phone player cannot see.

Add one town noticeboard that lists open jobs, the next event and who holds each role. It answers the newcomer question of what to do without any tutorial.
