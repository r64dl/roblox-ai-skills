---
name: roblox-game-types
description: Pick the right skill for any type of Roblox game, from obbies and tycoons to shooters, RPGs, roleplay, sports and horror. Read this first when someone describes a game idea.
license: MIT
metadata:
  category: design
---

# Game types

136 types of game each have their own skill, with a core loop, build order, main server code, starting numbers, design notes and real games to study.

## How to use this

1. Turn the idea into one sentence: "You (action) to get (reward) while (threat or limit)."
2. Find the closest type below by its action, not by its theme. A pirate shop is a shop tycoon, not a pirate fighting game.
3. Read that skill, then its `references/design.md`. Open `references/games.md` for real examples and prices.
4. If two types fit, build the first one completely and borrow a single feature from the second.
5. Add the shared systems from the list at the end.

## Types

### Action and fighting

| Type | Skill |
| --- | --- |
| Battlegrounds arena fighting | `roblox-battlegrounds` |
| One against one fighting and boxing | `roblox-fighting-1v1` |
| Sword fighting arenas | `roblox-sword-fighting` |
| Bed and base defense team PvP | `roblox-bed-defense` |
| Deflect the ball arenas | `roblox-ball-deflect` |
| Open world cops, crime and street games | `roblox-open-world-crime` |
| Superhero and superpower games | `roblox-superhero` |
| Mechs, titans and giant monster battles | `roblox-mech-kaiju` |
| Combine and roll abilities | `roblox-ability-crafting` |
| Pirate and sea adventure fighting | `roblox-pirate-seas` |
| Ninja and jutsu games | `roblox-ninja` |

### Music, media and social

| Type | Skill |
| --- | --- |
| Rhythm games | `roblox-rhythm` |
| Instruments, bands and orchestras | `roblox-instruments-bands` |
| Dance and emote hangouts | `roblox-dance-emotes` |
| Idol, fame and career stories | `roblox-idol-career` |
| Concerts and brand events | `roblox-concert-event` |
| Showcases and atmosphere worlds | `roblox-showcase` |
| Movie, animation and video makers | `roblox-movie-animation-makers` |
| Hangouts and voice chat places | `roblox-roleplay-hangout` |
| Donation booths and stand games | `roblox-donation-booths` |
| Trading hubs | `roblox-trading-hub` |
| Avatar catalog and outfit makers | `roblox-avatar-catalog` |

### Obbies and movement

| Type | Skill |
| --- | --- |
| Classic and mega obbies | `roblox-classic-obby` |
| Difficulty chart obbies | `roblox-difficulty-chart-obby` |
| Randomized tower obbies | `roblox-tower-obby` |
| Troll towers and social towers | `roblox-troll-tower` |
| Teamwork and two player obbies | `roblox-teamwork-obby` |
| Escape the villain obbies | `roblox-escape-obby` |
| Auto runners and rhythm dash | `roblox-auto-runner` |
| Cart rides and downhill rides | `roblox-ride-games` |
| Parkour and movement games | `roblox-parkour` |
| Do not make a mistake horror obbies | `roblox-dont-touch-horror-obby` |
| One twist obbies, shrink, grow and speed | `roblox-scale-twist-obby` |

### Party, drawing, quiz and table games

| Type | Skill |
| --- | --- |
| Minigame parties | `roblox-minigame-party` |
| Elimination game shows | `roblox-elimination-show` |
| Hide and seek and prop hunt | `roblox-hide-and-seek` |
| Tag and playground games | `roblox-tag-and-chase` |
| Drawing, copying and coloring | `roblox-drawing-coloring` |
| Name it, category and quiz games | `roblox-category-quiz` |
| Word chains and spelling | `roblox-word-battle` |
| Maths, school lessons and education | `roblox-math-education` |
| Table duels and pressure minigames | `roblox-table-duels` |
| Chess, board and card games | `roblox-board-card-games` |
| Comedy physics co-op | `roblox-co-op-comedy` |

### Puzzles, stories and adventure

| Type | Skill |
| --- | --- |
| Escape rooms | `roblox-escape-room` |
| Merge and combine puzzles | `roblox-merge-puzzle` |
| Line, block and screw puzzles | `roblox-casual-puzzle` |
| Cleaning and satisfying games | `roblox-cleaning-satisfying` |
| Find the hidden things | `roblox-scavenger-hunt` |
| Chapter story games | `roblox-story-games` |
| Job and operator simulators | `roblox-job-operator` |
| Short goal and choice games | `roblox-choice-adventure` |
| Instructor and pass the test comedy | `roblox-driving-test-comedy` |
| Exploration and expeditions | `roblox-exploration-expedition` |
| Road trips and vehicle journeys | `roblox-road-trip` |

### RPG, creatures and worlds

| Type | Skill |
| --- | --- |
| Action RPG | `roblox-action-rpg` |
| Anime style RPG | `roblox-anime-rpg` |
| Dungeon crawlers and raids | `roblox-dungeon-crawler` |
| Turn-based RPG | `roblox-turn-based-rpg` |
| Monster catching and taming | `roblox-monster-taming` |
| Tribes, villages and civilizations | `roblox-civilization-survival` |
| Forge and mining progression | `roblox-forge-crafting` |
| Medieval and fantasy roleplay | `roblox-medieval-kingdom` |
| Dragons, dinosaurs and creatures | `roblox-dragon-dinosaur` |
| Animal life simulators | `roblox-animal-life` |
| Horse games | `roblox-horse-riding` |

### Roleplay, fashion and life

| Type | Skill |
| --- | --- |
| Town and family roleplay | `roblox-town-roleplay` |
| School roleplay | `roblox-school-roleplay` |
| Police, fire and emergency roleplay | `roblox-emergency-services` |
| Facility and containment roleplay | `roblox-facility-roleplay` |
| Morph and character roleplay | `roblox-morph-roleplay` |
| Pet care and adoption | `roblox-pet-care` |
| Dress up and fashion shows | `roblox-dress-up` |
| Makeup and decorating contests | `roblox-makeup-decorating` |
| Food, eating and cooking | `roblox-food-mukbang` |
| Life and career simulators | `roblox-life-simulator` |
| Themed night roleplay | `roblox-camp-school-horror-roleplay` |

### Shooters, hunting and vehicles in combat

| Type | Skill |
| --- | --- |
| Arena and duel shooters | `roblox-arena-shooter` |
| Sniper games | `roblox-sniper` |
| Battle royale | `roblox-battle-royale` |
| Tactical and military shooters | `roblox-tactical-shooter` |
| Zombie and wave shooters | `roblox-zombie-waves` |
| Hunting games | `roblox-hunting` |
| Heists and stealth | `roblox-heist-stealth` |
| Tanks and armored battles | `roblox-tank-combat` |
| Ships, planes and combined arms | `roblox-naval-air-combat` |
| Knife, gun and showdown duels | `roblox-gun-knife-duels` |

### Simulators and collecting

| Type | Skill |
| --- | --- |
| Idle and clicker games | `roblox-idle-clicker` |
| Plus one incremental games | `roblox-speed-incremental` |
| Roll for rarity games | `roblox-rng-rolling` |
| Steal and defend collection games | `roblox-steal-collect` |
| Pet hatching simulators | `roblox-pet-collecting` |
| Garden and crop growing | `roblox-garden-growing` |
| Fishing games | `roblox-fishing` |
| Mining, digging and drilling | `roblox-mining-digging` |
| Throw, launch and distance games | `roblox-launch-throw` |
| Training and strength games | `roblox-strength-training` |
| Swarms, colonies and armies | `roblox-swarm-colony` |

### Tycoons, building, physics and vehicles

| Type | Skill |
| --- | --- |
| Shop, restaurant and store tycoons | `roblox-shop-tycoon` |
| Theme parks, hotels, zoos and airports | `roblox-theme-park-tycoon` |
| Factories and automation | `roblox-factory-automation` |
| Car dealership and garage games | `roblox-vehicle-collection-tycoon` |
| Block building sandboxes | `roblox-voxel-sandbox` |
| Build a vehicle and survive the trip | `roblox-build-and-ride` |
| Creative building and homes | `roblox-creative-building` |
| Ragdoll and physics playgrounds | `roblox-physics-playground` |
| Crash and destruction games | `roblox-destruction-crash` |
| Open world driving | `roblox-driving-world` |
| Flight games | `roblox-flight-simulator` |
| Trains, buses and trucks | `roblox-train-bus-truck` |
| Motorcycles and off-road | `roblox-motorcycle-offroad` |

### Racing and sports

| Type | Skill |
| --- | --- |
| Circuit and formula racing | `roblox-circuit-racing` |
| Drift and touge | `roblox-drift` |
| Soccer | `roblox-soccer` |
| Basketball | `roblox-basketball` |
| Volleyball | `roblox-volleyball` |
| American football, baseball and hockey | `roblox-american-football-baseball` |
| Skate, snow and surf | `roblox-board-sports` |
| Golf, bowling, pool and target sports | `roblox-golf-bowling-pool` |
| Tennis, wrestling and other sports | `roblox-tennis-combat-sports` |
| Ability based sports | `roblox-anime-sports` |

### Strategy and defense

| Type | Skill |
| --- | --- |
| Map conquest and nation games | `roblox-country-conquest` |
| Strategy bases and armies | `roblox-rts-base-building` |
| Unit collecting tower defense | `roblox-unit-tower-defense` |
| Be the attacker, siege and lane battles | `roblox-reverse-attack-defense` |

### Survival and horror

| Type | Skill |
| --- | --- |
| Spot the anomaly | `roblox-anomaly` |
| One killer against survivors | `roblox-killer-vs-survivors` |
| Murder mystery and social deduction | `roblox-social-deduction` |
| Disaster survival | `roblox-disaster-survival` |
| Survive the nights | `roblox-night-survival` |
| Backrooms and liminal horror | `roblox-liminal-backrooms` |
| Room by room monster horror | `roblox-monster-chase-horror` |
| Survival on a moving base | `roblox-train-frontier-survival` |
| Island, raft and one block survival | `roblox-sea-island-survival` |
| VR hand movement and ape games | `roblox-ape-vr` |
| Knock at the door and bunker horror | `roblox-bunker-paranoia` |

General guides: `roblox-tycoon`, `roblox-simulator`, `roblox-tower-defense`, `roblox-racing`, `roblox-obby`, `roblox-horror`.

## Choosing between ideas

| Your situation | Good first types | Harder first types |
| --- | --- | --- |
| First game, alone | Classic obby, clicker, scavenger hunt, quiz | RPG, battle royale, open world crime |
| Likes building maps | Showcase, obby, escape room, roleplay town | Rhythm, table games |
| Likes scripting | Table duels, tower defense, incremental, puzzles | Large roleplay worlds |
| Has two or three friends to test | Co-op comedy, duels, teamwork obby | Social deduction, which needs more players |
| Wants short sessions | Minigames, tag, duels, word games | Civilization, trading |

Player counts and prices by genre are in `roblox-genre-benchmarks`. To look up a similar game, use `roblox-game-finder`.

## Shared systems

| Need | Skill |
| --- | --- |
| Save progress | `roblox-player-data` |
| Safe client requests | `roblox-secure-remotes` |
| Rounds | `roblox-round-system` |
| Teach new players | `roblox-onboarding` |
| Sell passes and products | `roblox-game-passes`, `roblox-developer-products` |
| Store page and thumbnail | `roblox-store-page`, `roblox-icons-thumbnails` |
| Launch | `roblox-launch-campaign` |

## Related skills

`roblox-start-here`, `roblox-game-design`, `roblox-genre-benchmarks`, `roblox-game-finder`

## Official docs

- [Genres](https://create.roblox.com/docs/production/publishing/experience-genres)
- [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
