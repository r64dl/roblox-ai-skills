# Bed defense: deeper design

## Match data

Everything bought inside a match is forgotten when it ends. Only cosmetics, statistics and unlocks are saved.

```luau
export type Currency = "Iron" | "Gold" | "Gem"

export type ShopItem = { id: string, currency: Currency, price: number, amount: number, teamWide: boolean }

export type TeamState = {
	bedAlive: boolean,
	generatorLevel: number,
	upgrades: { [string]: number },
	members: { [number]: boolean },
}

local function eliminated(team: TeamState, aliveCount: number): boolean
	return not team.bedAlive and aliveCount == 0
end

return { eliminated = eliminated }
```

`members` is keyed by user id so that a player who reconnects returns to the same team.

## Block ladder

| Block | Hits | Cost idea | Weak to |
| --- | --- | --- | --- |
| Wool | 2 | Cheap | Shears |
| Wood | 5 | Medium | Axe |
| Stone | 10 | Gold | Pickaxe |
| Clear hard block | 14 | Gems | Pickaxe, resists blasts |

The matching tool should cut hits sharply. Layered defenses then reward attackers who bring more than one tool.

## Economy pacing

- Minute 0 to 2: wool and a basic sword. First bridges.
- Minute 3 to 7: team generator upgrades and armor.
- Minute 8 to 12: gems from the middle buy the dangerous things.
- After minute 12: force an ending with faster generators, then no beds.

Items that drop on defeat give attacking a reward. Give a share of a defeated enemy's iron and gold to the player who caused the fall, including falls into the void within a few seconds of a hit.

## Gadgets, added one at a time

A thrown blast charge, a slow fireball, an instant bridge and a climbing tool are enough for a first season. Each needs a counter: blasts are stopped by the hard block, a fireball can be hit back, a bridge can be cut. Use `roblox-projectiles` for flight, with the server owning damage.

## Knockback and the void

Falling is the main danger, so knockback is the real weapon. The victim's device simulates their character: send the impulse to that client and verify movement. Credit the last attacker for eight seconds.

## Team balance

Fill teams by party first, then by rating, then by count. When a player leaves, do not move others. Offer rejoin for two minutes. A team down to one player can get a slightly faster generator.

## Content plan

Ship one excellent four-team map before a second. Then add a two-team map, then a middle island with a different shape. Rotate maps each match. Weekly updates matter in this genre, so prefer small changes you can sustain, such as one item or a limited mode.

## Server size

Match size decides server size: 8 to 16 players for team modes. Use a lobby place with queue pads and reserved match servers. Empty teams should close before the match starts.

## Performance traps

- Thousands of separate blocks. Turn off `CastShadow` and `CanTouch` on placed blocks and clear the folder between matches, or use a fresh server per match.
- Generator drops piling up. Merge drops into one part with a count.
- Updating every block's look on each hit for all players. One property change is enough.

## Onboarding a first match

A new player meets four ideas at once: currency, blocks, the base and the void. Teach them in the first thirty seconds on the island itself. Point an arrow at the generator, then the shop, then the base. Give every player a few free wool blocks so their first act is building. A practice mode with one bot and endless blocks lets people learn bridging without losing a match for their team.

## Controls

| Action | Keyboard and mouse | Touch | Gamepad |
| --- | --- | --- | --- |
| Place | Left click with block | Tap a face | Right trigger |
| Break | Hold on block | Hold button | Right trigger with tool |
| Bridge helper | Automatic while walking back | Bridge button | Bumper |
| Shop | E at keeper | Tap keeper | Face button |

Phone bridging is the hardest thing to get right. A bridge button that places under your feet as you walk makes the game playable for them.

## Accessibility

Name teams with a symbol and a word, since red and green wool can look alike. Put the symbol on blocks as a decal only if part counts allow, and on name tags always.

## First three updates

1. Week 1: balance generator pace from match lengths.
2. Week 3: one gadget with a clear counter and a second map.
3. Week 6: ranked queue and cosmetic season track.

## Checklist

- [ ] A new player places a block in their first ten seconds.
- [ ] Every defense can be broken with the right tool.
- [ ] Matches always end.
- [ ] Eliminated players can requeue at once.
- [ ] No purchase adds match power that free players cannot earn.
