# Ability based sports: deeper design

## Styles as data

A style is a role, not a rank. Store it as a record so balance changes touch one table.

```luau
export type Style = {
	name: string,
	role: "Attacker" | "Creator" | "Defender",
	speed: number,
	power: number,
	abilities: { string },
	awakening: string,
}

local BUDGET = 20

local function fair(style: Style): boolean
	return style.speed + style.power <= BUDGET and #style.abilities <= 2
end

return { fair = fair }
```

Run `fair` over every style at server start and warn on any that breaks the budget.

## Designing a style

Start from a sentence about how it plays, such as "waits deep and turns one pass into a long strike". Then give it:

1. A passive that nudges the role.
2. A frequent small ability.
3. A rarer big one with a wind up.
4. A weakness that an opponent can name.

Draw the character from your own theme: weather, instruments, street crafts, sea creatures. An original theme also gives thumbnails a look nobody else has.

## Counters

| Attack | Counter | What the defender must do |
| --- | --- | --- |
| Curve shot | Early intercept | Read the wind up |
| Speed dribble | Planted tackle | Hold ground, do not chase |
| Power spike | Timed block | Jump on the flash |
| Fake | Patience | Wait a beat |

Every ability needs a row in this table before it ships.

## Awakening

Fill the meter from actions that help the team: passes, assists, saves, blocks and steals more than goals. When it is used, give a short transformation with one new move and a clear end. Show all players who is awakened.

## Acquiring styles

Offer a direct unlock with earned currency next to any spins. If spins exist, show odds before the purchase, store a pity counter, never expire a player's style without warning and give duplicates a use. Players care most about the look and the sound, so sell alternate versions of effects for styles they already own.

## Career layer

Between matches: short missions, a rival who improves, training drills that teach each counter and a small story told in text. It gives lone players a reason to stay while matches fill.

## Content plan

Launch with one sport, four styles, one stadium. Add one style every three to four weeks, only after checking its win rate and pick rate. A season can bring a theme, two cosmetics sets and a ranked reset.

## Social play and server size

Parties on the same side, fixed quick chat and a replay of the winning play. A lobby of 16 to 24 with small courts keeps queues short.

## Performance

Effects are the risk. Give each ability a fixed particle budget, pool parts, scale effects down with distance and offer a low effects setting. Never create the effect on the server.

## Controls

| Action | Keyboard and mouse | Gamepad | Touch |
| --- | --- | --- | --- |
| Base action | Click | X | Big button |
| Ability 1 and 2 | Q, E | LB, RB | Two buttons in an arc |
| Awakening | R | Y | Button that glows when full |
| Pass call | F | D-pad up | Small button |

## Accessibility

Low flash mode, reduced shake, sound and shape cues for wind ups and skippable cut-ins.

## Balancing with numbers

Record for every match which styles were picked, which side won and how often each ability was used and countered. Read win rate together with pick rate: a rare style with a high win rate may only be used by experts, while a common one above average usually needs a change. Adjust one value at a time, cooldown first, then range, then power. Tell players what changed in a short note, and give a grace period before a ranked season ends so a change does not decide standings overnight.

## Teaching powers

The first time a player equips a style, run a thirty second drill: use the small ability, use it on a moving ball, then stop a bot using the same move. Learning the counter alongside the power keeps matches from feeling unfair later.

## First three updates

1. Week 1: balance from win rates and hit detection fixes.
2. Week 3: one new style with its counter taught in practice.
3. Week 6: ranked season.

## Checklist

- [ ] The base sport is fun with powers off.
- [ ] Each ability has a tell and a counter.
- [ ] The free style can win.
- [ ] Odds are shown before any paid spin.
- [ ] No name, look or move comes from someone else's series.
