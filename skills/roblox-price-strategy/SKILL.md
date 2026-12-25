---
name: roblox-price-strategy
description: Set Robux prices, bundles, starter packs, regional and optimized pricing without hurting trust. Use when deciding what to sell and for how much.
license: MIT
metadata:
  category: monetization
---

# Price strategy

## Ladder

| Step | Robux | Job |
| --- | --- | --- |
| Entry | 15 to 49 | The first purchase. Obvious value |
| Core | 99 to 399 | What most buyers choose |
| High | 799 to 1,999 | For dedicated fans |

These are starting guesses, not Roblox rules. Your own data replaces them. In a currency pack ladder, each step gives a better rate, with one marked "most popular".

## What to sell first

1. **Convenience**: storage, auto features, faster travel.
2. **Expression**: skins, trails, emotes. Never upsets balance.
3. **Boosts**: double coins, luck, with a time limit.
4. **Power**: be careful. In player-versus-player games it drives away everyone who does not pay.

## Timing

Do not show an offer in the first minutes. Good moments: right after a win, at a wall the player understands, or when they look at a locked thing. Limit pop-ups to one per session, and remember a "no".

## Regional and optimized pricing

Managed Pricing adjusts prices to the player's region, down to 30% of the base price, never above it, and can test price points. So:

- Read live prices from `MarketplaceService` on the client. Never write a number in text or images.
- If players can gift or trade paid items, look at `GetUsersPriceLevelsAsync`, to stop people buying in cheap regions and selling in expensive ones.

## Measure

- Conversion: share of players who buy. Average revenue per paying user. Revenue per daily user. First purchase time.
- After a price change, watch retention for two weeks, not only revenue.

## Do not

Fake discounts, fake timers, prices hidden behind several currencies, pressuring children, or making the free game miserable on purpose. Refunds and bad ratings cost more than they earn.

## Real prices

`roblox-genre-benchmarks` has the lower, middle and upper prices of thousands of game passes, by genre and by kind of pass.

## Related skills

`roblox-shop`, `roblox-economy-balance`, `roblox-configs-experiments`, `roblox-game-passes`

## Official docs

- [Managed pricing](https://create.roblox.com/docs/production/monetization/managed-pricing)
- [Regional pricing](https://create.roblox.com/docs/production/monetization/regional-pricing)
- [Price optimization](https://create.roblox.com/docs/production/monetization/price-optimization)
- [Monetization foundations](https://create.roblox.com/docs/production/game-design/monetization-foundations)
