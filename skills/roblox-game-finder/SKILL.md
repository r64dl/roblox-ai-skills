---
name: roblox-game-finder
description: Search a dated list of thousands of real Roblox games by name, subgenre, players, likes, server size and pass prices. Use to find competitors, similar games or examples to study.
license: MIT
metadata:
  category: design
---

# Game finder

8,442 public games in one CSV file per genre, checked on 25 December 2026. Use it to find games to study, then open the live page for current facts.

## Files

| Genre | File | Games |
| --- | --- | --- |
| Action | `references/action.csv` | 639 |
| Adventure | `references/adventure.csv` | 335 |
| Education | `references/education.csv` | 20 |
| Entertainment | `references/entertainment.csv` | 128 |
| Obby & Platformer | `references/obby-platformer.csv` | 653 |
| Party & Casual | `references/party-casual.csv` | 582 |
| Puzzle | `references/puzzle.csv` | 171 |
| RPG | `references/rpg.csv` | 209 |
| Roleplay & Avatar Sim | `references/roleplay-avatar-sim.csv` | 572 |
| Shooter | `references/shooter.csv` | 285 |
| Shopping | `references/shopping.csv` | 105 |
| Simulation | `references/simulation.csv` | 3,298 |
| Social | `references/social.csv` | 58 |
| Sports & Racing | `references/sports-racing.csv` | 342 |
| Strategy | `references/strategy.csv` | 262 |
| Survival | `references/survival.csv` | 779 |
| Utility & Other | `references/utility-other.csv` | 4 |

Columns: name, subgenre, playing, visits, likes_percent, server_size, created, updated, passes, middle_pass_price, place_id. An empty passes cell means that the store was not checked. Rows are sorted by players. A game link is `https://www.roblox.com/games/<place_id>`.

## Search

Do not read a whole file into context. Search it, from this skill's folder.

```bash
grep -i "fishing" references/*.csv | head -20      # by word in the name
head -15 references/strategy.csv                   # busiest in one genre
grep ",Tower Obby," references/obby-platformer.csv | head  # by subgenre
```

To filter by numbers, use Python, because names can contain commas:

```bash
python3 - <<'EOF'
import csv, glob
for path in glob.glob("references/*.csv"):
    for row in csv.DictReader(open(path, encoding="utf-8")):
        small = int(row["server_size"]) <= 6
        fresh = row["created"] >= "2026-09"
        if small and fresh and int(row["playing"]) >= 5000:
            print(row["playing"], row["name"], "https://www.roblox.com/games/" + row["place_id"])
EOF
```

## Study a competitor in ten minutes

1. Search for your idea and list five games: one large, three middle, one new and rising.
2. Read each public description and look at the first three thumbnails.
3. Play each for five minutes. Write down the first goal, the first reward and the first moment you were bored.
4. Note what passes they sell and at what price.
5. Decide on one thing you will do better and one thing you will leave out.

## Limits

- The list came from the charts of 26 countries and about 170 searches. A game that is missing may still exist.
- Numbers changed the same day. Names carry event tags that change weekly.
- Subgenres are set by creators or Roblox and are sometimes wrong. Games with offensive names were removed by a word filter, which is not perfect.
- Being listed is not a recommendation. Some games use brands or characters without clear permission. Never copy names, maps or art.

## Related skills

`roblox-genre-benchmarks`, `roblox-game-types`, `roblox-discovery`, `roblox-marketing-plan`

## Official docs

- [Genres](https://create.roblox.com/docs/production/publishing/experience-genres)
- [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines)
