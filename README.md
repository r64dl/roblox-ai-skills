# Roblox AI Skills

A free vault of skills that teach AI assistants how to make Roblox games: scripting, building, UI, combat, saving data, monetization, marketing and everything between. It also has a skill for each of 136 types of game, from obbies to orchestras, with links to real games to study.

A skill is a folder with a `SKILL.md` file. Your assistant reads the short description of each one, and opens the full instructions only when your task needs them. They work with Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and other tools that support [Agent Skills](https://agentskills.io).

## Install

### Any assistant (needs [Node.js](https://nodejs.org))

```bash
npx skills add r64dl/roblox-ai-skills
```

It asks which skills you want and which assistant to install them for. To see the list first, add `--list`. To take one skill:

```bash
npx skills add r64dl/roblox-ai-skills --skill roblox-datastores
```

### Claude Code plugins

```
/plugin marketplace add r64dl/roblox-ai-skills
/plugin install roblox-everything@roblox-ai-skills
```

Or install single categories, such as `roblox-systems`, `roblox-ui` or `roblox-monetization`, in place of `roblox-everything`. Do not install both, or each skill is loaded twice.

### Mac or Linux, without Node.js

```bash
git clone https://github.com/r64dl/roblox-ai-skills
cd roblox-ai-skills
./install.sh claude            # or: codex, cursor, gemini, copilot
./install.sh claude foundations systems ui games-survival # only these categories
```

### By hand, on any computer

1. Press **Code > Download ZIP** at the top of this page, and unzip it.
2. Copy the folders you want from `skills/` into your assistant's skills folder:

| Assistant | For all your projects | For one project |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.codex/skills/` | `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.agents/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.agents/skills/` |
| GitHub Copilot | `~/.copilot/skills/` | `.agents/skills/` |

### Roblox Studio Assistant

In Studio, open **Assistant > ... > Assistant Settings > Skills > Add**, then paste in the name, description and text of any `SKILL.md`. Studio skills are a single file, so skills that need their reference files, such as `roblox-engine-api`, `roblox-open-cloud-api` and `roblox-game-finder`, do not fit there.

## Use

Ask for what you want in plain words. The right skills load on their own.

- "Make a round system with a lobby, map voting and a winner screen."
- "My players lose their data when they leave. Find out why."
- "Check my remotes for exploits."
- "Add a daily reward with a seven-day streak."
- "I want to make a fishing game. What do I build first?"
- "Find five Roblox games like my idea, and tell me what they charge for passes."
- "Build a low-poly floating island that looks professional."
- "Make a portal effect that looks epic and still runs on phones."
- "Plan my launch and write ten short video ideas for my game."

New to Roblox? Ask your assistant to start with `roblox-start-here`.

**Tip:** every installed description takes a little of your assistant's attention, and there are many now. The best setup for most people is the shared categories (`foundations`, `data`, `security`, `systems`, `ui`, `world`, `design`) plus the `games-` category for the game you are making.

## Skills

<!-- catalogue:start -->
**286 skills** in 31 categories.

<details>
<summary><b>Foundations</b> (12): Luau, project structure, events, client and server basics, engine API lookup</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-attributes-tags`](skills/roblox-attributes-tags/SKILL.md) | Drive behavior from tags and attributes using CollectionService so one script controls many objects. Use when scripts are duplicated inside models, or for configurable and designer-friendly objects. |
| [`roblox-client-server`](skills/roblox-client-server/SKILL.md) | Explain and implement Roblox client-server communication with RemoteEvents, UnreliableRemoteEvents, RemoteFunctions and replication. Use when a change shows for one player only, or when client and server need to talk. |
| [`roblox-engine-api`](skills/roblox-engine-api/SKILL.md) | Look up any Roblox engine class, property, method, event, datatype, enum, library or global with its exact name and signature. Use before writing code against an API you are not certain about. |
| [`roblox-events-cleanup`](skills/roblox-events-cleanup/SKILL.md) | Connect to events safely and clean up connections, instances and threads when their owner goes away. Use when wiring events, writing a custom signal, or fixing handlers that fire twice. |
| [`roblox-luau-essentials`](skills/roblox-luau-essentials/SKILL.md) | Write correct, modern Luau and avoid habits from standard Lua, Python or JavaScript. Use when writing, fixing or explaining any Luau script. |
| [`roblox-luau-performance`](skills/roblox-luau-performance/SKILL.md) | Make hot Luau code faster with better algorithms, native code generation, buffers and parallel Luau. Use when a script is slow, runs every frame, or processes large amounts of data. |
| [`roblox-luau-types`](skills/roblox-luau-types/SKILL.md) | Add Luau type annotations, generics and strict mode so mistakes surface before playtesting. Use when typing modules, fixing type errors, or setting up --!strict. |
| [`roblox-module-architecture`](skills/roblox-module-architecture/SKILL.md) | Structure a Roblox codebase as services and controllers with an explicit startup order. Use when a project outgrows loose scripts, has circular requires, or needs a lightweight framework. |
| [`roblox-oop-patterns`](skills/roblox-oop-patterns/SKILL.md) | Build classes, state machines, custom signals and component patterns in Luau. Use when modelling enemies, weapons, vehicles or any object with its own state and lifetime. |
| [`roblox-project-structure`](skills/roblox-project-structure/SKILL.md) | Decide where scripts, modules, remotes and assets go in a Roblox place, and which script type to use. Use when starting a project, organizing the Explorer, or debugging code that never runs. |
| [`roblox-start-here`](skills/roblox-start-here/SKILL.md) | Route a Roblox game request to the right skills and set the default engineering rules. Use at the start of any Roblox or Luau task, or when it is unclear which Roblox skill applies. |
| [`roblox-task-scheduling`](skills/roblox-task-scheduling/SKILL.md) | Use the task library, RunService frame events, debounces and cooldowns correctly. Use when writing loops, timers, delays or per-frame updates, or when code freezes or runs at the wrong time. |

</details>

<details>
<summary><b>Security and safety</b> (5): Secure remotes, anti-cheat, bans, text filtering and privacy</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-anti-cheat`](skills/roblox-anti-cheat/SKILL.md) | Detect and limit speed hacks, teleporting, flying, remote spam and farming with server checks that forgive lag. Use when players cheat or before launching anything competitive. |
| [`roblox-chat`](skills/roblox-chat/SKILL.md) | Customize in-game chat with TextChatService, including tags, channels, commands, bubbles and team or proximity chat. Use when changing chat or migrating from the legacy system. |
| [`roblox-moderation-bans`](skills/roblox-moderation-bans/SKILL.md) | Ban, unban and manage rule breakers with the Ban API, mute, reports and appeals. Use for ban systems, alt account handling or moderation tooling. |
| [`roblox-secure-remotes`](skills/roblox-secure-remotes/SKILL.md) | Validate and rate-limit everything clients send so exploiters cannot give themselves items, money or damage. Use when writing any OnServerEvent or OnServerInvoke handler, or auditing remotes. |
| [`roblox-text-filtering`](skills/roblox-text-filtering/SKILL.md) | Filter player-written text for names, signs, messages and stored content, and meet the editable text rules. Use whenever text from one player can be seen by another. |

</details>

<details>
<summary><b>Data</b> (8): Saving, leaderboards, memory stores and cross-server messages</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-configs-experiments`](skills/roblox-configs-experiments/SKILL.md) | Change live values without publishing, target player segments and run A/B tests with ConfigService. Use for feature flags, balancing, price tests, timed events or measuring whether a change helped. |
| [`roblox-cross-server-messaging`](skills/roblox-cross-server-messaging/SKILL.md) | Send live messages between servers with MessagingService. Use for global announcements, cross-server chat relays, remote shutdowns or instant config refreshes. |
| [`roblox-datastores`](skills/roblox-datastores/SKILL.md) | Read and write Roblox data stores safely, with limits, retries, versioning and ordered stores. Use for low-level persistence work, throttling errors, or restoring old data. |
| [`roblox-http-secrets`](skills/roblox-http-secrets/SKILL.md) | Call outside web APIs from Roblox servers with HttpService, and keep keys in the secrets store. Use when connecting a game to a backend, webhook or Open Cloud, or when an API key is about to be pasted in a script. |
| [`roblox-leaderboards`](skills/roblox-leaderboards/SKILL.md) | Create in-server leaderstats and global all-time, weekly or friends leaderboards. Use when showing player stats in the player list or ranking players across all servers. |
| [`roblox-memory-stores`](skills/roblox-memory-stores/SKILL.md) | Share fast temporary data between servers with MemoryStoreService queues, sorted maps and hash maps. Use for matchmaking queues, live auctions, global events, server lists or cross-server locks. |
| [`roblox-player-data`](skills/roblox-player-data/SKILL.md) | Build player saving that does not lose or duplicate data, with session locks, templates, migrations, autosave and shutdown saves. Use for any saved coins, levels, inventories or settings. |
| [`roblox-privacy-rtbf`](skills/roblox-privacy-rtbf/SKILL.md) | Handle deletion requests, minimize personal data and keep player data practices compliant on Roblox. Use when storing user data, adding third-party services, or after receiving a right-to-erasure message. |

</details>

<details>
<summary><b>World</b> (10): Building, terrain, lighting, materials, levels and streaming</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-building`](skills/roblox-building/SKILL.md) | Build maps from parts, unions, meshes and packages with clean scale, pivots and structure. Use when generating or scripting builds, houses, props or maps, or when a build looks off. |
| [`roblox-cframe-math`](skills/roblox-cframe-math/SKILL.md) | Position, rotate and aim things with CFrame, Vector3 and basic trigonometry. Use for offsets, facing a target, orbits, grids, arcs, smooth motion or fixing objects that rotate wrongly. |
| [`roblox-level-design`](skills/roblox-level-design/SKILL.md) | Lay out Roblox maps that guide players, suit the camera and work for the genre. Use when planning a map, or when players get lost, bored or camp one spot. |
| [`roblox-lighting`](skills/roblox-lighting/SKILL.md) | Set mood with Lighting, Atmosphere, Sky, fog, post-processing and local lights. Use when a game looks flat or default, or for day-night cycles, horror, sunset or stylized looks. |
| [`roblox-materials-textures`](skills/roblox-materials-textures/SKILL.md) | Use materials, MaterialVariants, SurfaceAppearance PBR maps, decals and texture budgets. Use when styling surfaces, importing textures, or when textures look blurry or use too much memory. |
| [`roblox-procedural-generation`](skills/roblox-procedural-generation/SKILL.md) | Generate dungeons, mazes, worlds and random layouts from a seed on the server. Use for roguelikes, infinite maps, random rooms or daily-seed challenges. |
| [`roblox-raycasting`](skills/roblox-raycasting/SKILL.md) | Detect what is in front, under or around something using raycasts, shapecasts and overlap queries. Use for hit detection, ground checks, line of sight, placement, interaction or hitboxes. |
| [`roblox-streaming`](skills/roblox-streaming/SKILL.md) | Make scripts and maps work with instance streaming, and tune it for big worlds. Use when parts are missing on the client, WaitForChild hangs, or a large map uses too much memory. |
| [`roblox-terrain`](skills/roblox-terrain/SKILL.md) | Generate and edit Roblox terrain from scripts or the editor, including islands, caves, water and materials. Use for landscapes, heightmaps, noise worlds or destructible ground. |
| [`roblox-weather-daynight`](skills/roblox-weather-daynight/SKILL.md) | Add a synced day-night cycle, rain, storms and weather events. Use when the sky should change over time or weather should affect gameplay. |

</details>

<details>
<summary><b>Physics</b> (5): Constraints, raycasts, projectiles, collisions, vehicles and ragdolls</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-collision-groups`](skills/roblox-collision-groups/SKILL.md) | Decide what collides with what using collision groups, CanCollide, CanTouch and CanQuery. Use for player pass-through, team doors, one-way barriers, or touch events that misfire. |
| [`roblox-network-ownership`](skills/roblox-network-ownership/SKILL.md) | Control which machine simulates physics to stop jitter, rubber-banding and physics exploits. Use for vehicles, thrown objects, balls, NPC movement or parts that stutter near players. |
| [`roblox-physics-constraints`](skills/roblox-physics-constraints/SKILL.md) | Build moving things with constraints, forces and assemblies, including doors, elevators, ropes, springs and moving platforms. Use for physical mechanisms or to replace deprecated BodyMovers. |
| [`roblox-server-authority`](skills/roblox-server-authority/SKILL.md) | Set up and write code for Roblox's server authority model with prediction, rollback and BindToSimulation. Use for competitive shooters, racing, sports or fighting games that need cheat-resistant movement. |
| [`roblox-vehicles`](skills/roblox-vehicles/SKILL.md) | Build cars, boats, planes and other rideable vehicles with seats, springs and good handling. Use when adding or fixing vehicles that flip, slide, lag or feel heavy. |

</details>

<details>
<summary><b>Characters</b> (8): Movement, animation, avatars, enemies and pathfinding</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-animation`](skills/roblox-animation/SKILL.md) | Create, load, play and blend animations for characters, NPCs and tools, with events and priorities. Use when animations do not play, loop wrongly or need gameplay timing. |
| [`roblox-avatar-appearance`](skills/roblox-avatar-appearance/SKILL.md) | Change outfits, accessories, scales and body colors with HumanoidDescription, and build avatar shops or NPC looks. Use for morphs, uniforms, outfit previews or loading a user's avatar. |
| [`roblox-characters`](skills/roblox-characters/SKILL.md) | Work with player characters, Humanoids, respawning, death, health and spawn logic. Use when changing speed or health, custom spawning, reacting to death, or when character scripts break after respawn. |
| [`roblox-enemy-ai`](skills/roblox-enemy-ai/SKILL.md) | Build enemies and NPC behavior with states, target selection, telegraphed attacks and support for large crowds. Use for zombies, guards, bosses, pets that fight, or waves. |
| [`roblox-movement-abilities`](skills/roblox-movement-abilities/SKILL.md) | Add sprint, double jump, dash, wall climb, slide or glide with stamina and cooldowns. Use for custom movement or parkour mechanics. |
| [`roblox-npc-pathfinding`](skills/roblox-npc-pathfinding/SKILL.md) | Move NPCs around obstacles with PathfindingService, waypoints, jumps, costs and re-pathing. Use when an NPC should walk to a point, follow a player, or gets stuck. |
| [`roblox-procedural-animation`](skills/roblox-procedural-animation/SKILL.md) | Animate with code using IKControl, Motor6D transforms, springs, tilting, head look and foot placement. Use for aiming, looking at targets, weapon sway, recoil or reactive motion. |
| [`roblox-ragdoll`](skills/roblox-ragdoll/SKILL.md) | Make characters go limp on death, knockback or stun, and stand up again. Use for ragdoll deaths, tripping, or physical knockback. |

</details>

<details>
<summary><b>Interface</b> (8): Menus, layout, styling, motion and in-world UI</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-accessibility`](skills/roblox-accessibility/SKILL.md) | Make games usable for more players, covering contrast, color blindness, text size, motion, captions and controls. Use when designing UI, effects, audio cues or a settings menu. |
| [`roblox-cross-platform`](skills/roblox-cross-platform/SKILL.md) | Make games work well on phone, tablet, PC, console and VR, covering controls, safe areas and performance targets. Use when adapting a PC-first game or before release. |
| [`roblox-in-world-ui`](skills/roblox-in-world-ui/SKILL.md) | Create proximity prompts, billboard and surface GUIs, name tags, health bars, damage numbers and 3D item previews. Use when UI should live in the game world. |
| [`roblox-ui-animation`](skills/roblox-ui-animation/SKILL.md) | Add tweens, springs, transitions, hover and press feedback, counters and reward pop-ups to UI and parts. Use when an interface feels stiff or a tween misbehaves. |
| [`roblox-ui-design`](skills/roblox-ui-design/SKILL.md) | Make Roblox UI look professional with hierarchy, color, type, spacing, icons and game feel. Use when UI looks amateur, cluttered or default, or when choosing a visual style. |
| [`roblox-ui-layout`](skills/roblox-ui-layout/SKILL.md) | Build Roblox menus, HUDs and screens that fit every device, with scale sizing, layouts and constraints. Use when creating any ScreenGui or when UI looks wrong on phones or TVs. |
| [`roblox-ui-react`](skills/roblox-ui-react/SKILL.md) | Build UI declaratively with React for Luau, covering components, state, effects and structure. Use when a project uses React or Roact, or when UI state is getting hard to manage by hand. |
| [`roblox-ui-styling`](skills/roblox-ui-styling/SKILL.md) | Style UI with StyleSheets, tokens, themes and selectors instead of setting properties one by one. Use for design systems, light and dark themes, or restyling many screens at once. |

</details>

<details>
<summary><b>Input and camera</b> (3): Keyboard, touch, gamepad, camera and VR</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-camera`](skills/roblox-camera/SKILL.md) | Script custom cameras, including over-the-shoulder, top-down, side-scroller, cutscenes, shake and FOV effects. Use when replacing or adjusting the default camera. |
| [`roblox-cutscenes`](skills/roblox-cutscenes/SKILL.md) | Create cutscenes, intros and cinematic camera moves with skip support and safe cleanup. Use for story scenes, boss entrances, trailers or map flyovers. |
| [`roblox-input`](skills/roblox-input/SKILL.md) | Handle keyboard, mouse, touch and gamepad with the Input Action System, UserInputService or ContextActionService. Use when binding controls, adding mobile buttons, or fixing input that fires while typing. |

</details>

<details>
<summary><b>Audio and visuals</b> (2): Sound, effects and cutscenes</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-audio`](skills/roblox-audio/SKILL.md) | Add music, sound effects, 3D audio, mixing, ducking and the modular audio objects. Use for soundtracks, footsteps, ambience, voice effects or sounds that are too loud or do not play. |
| [`roblox-vfx`](skills/roblox-vfx/SKILL.md) | Create particle effects, beams, trails, explosions, impacts and magic with good timing and performance. Use for ability effects, hit feedback, auras or environmental effects. |

</details>

<details>
<summary><b>Art and style</b> (10): Art direction, dioramas, landmarks, props, creatures, weapons, showcase UI and cinematic effects</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-art-direction`](skills/roblox-art-direction/SKILL.md) | Turn reference images or a vague idea into a clear style brief, then judge the result against it. Use when someone shares a picture and says make it like this, or when a build looks generic. |
| [`roblox-cinematic-vfx`](skills/roblox-cinematic-vfx/SKILL.md) | Build large set-piece effects such as portals, rifts, black holes and boss summons with layered beams, particles, debris, light and grading. Use when effects should look epic or cinematic. |
| [`roblox-creature-design`](skills/roblox-creature-design/SKILL.md) | Design monsters and creatures with strong silhouettes, unsettling proportions, readable materials and rig-ready anatomy. Use for horror enemies, bosses, pets or any non-human character. |
| [`roblox-energy-weapons`](skills/roblox-energy-weapons/SKILL.md) | Build laser cannons, charge beams and evolving energy weapons with charge-up, firing, impact and cooldown effects. Use for ray guns, boss beams, ultimates and weapons that upgrade through stages. |
| [`roblox-hero-landmarks`](skills/roblox-hero-landmarks/SKILL.md) | Design one memorable centerpiece, such as a giant themed tree, statue, gate or spawn monument, that players recognize at once. Use for lobbies, boss arenas, hubs and thumbnails. |
| [`roblox-hero-weapons`](skills/roblox-hero-weapons/SKILL.md) | Design fantasy and sci-fi weapons with a themed silhouette, clean trims, glowing focal points and matching materials. Use for guns, swords, staffs, legendary skins and shop or crate items. |
| [`roblox-low-poly-dioramas`](skills/roblox-low-poly-dioramas/SKILL.md) | Build faceted low-poly islands, villages and dioramas with clean color, story props and believable structure. Use for floating islands, lobbies, simulator maps and cozy or fantasy scenes. |
| [`roblox-prop-kits`](skills/roblox-prop-kits/SKILL.md) | Plan and build a consistent set of props with variants, wear, decals and lighting, for places such as a hospital, lab, office or bunker. Use for horror maps, set dressing, asset packs and modular kits. |
| [`roblox-showcase-ui`](skills/roblox-showcase-ui/SKILL.md) | Build premium character, unit or skin selection screens with a 3D stage, a card grid, rarity, upgrade tiers and one clear buy button. Use for shops, rosters, lockers and gacha collections. |
| [`roblox-stylized-landscapes`](skills/roblox-stylized-landscapes/SKILL.md) | Create vivid dreamlike outdoor scenes with bold skies, colored grass fields, giant trees and glowing accents. Use for fantasy worlds, hangouts, showcase maps and thumbnails. |

</details>

<details>
<summary><b>Game systems</b> (22): Combat, inventory, quests, pets, trading, shops and more</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-abilities`](skills/roblox-abilities/SKILL.md) | Build a data-driven ability and status effect system with cooldowns, mana, buffs, stacking and combos. Use for magic, powers, classes, devil fruits or hero games. |
| [`roblox-admin-commands`](skills/roblox-admin-commands/SKILL.md) | Build moderator commands and panels with server permission checks and audit logs. Use for kick, ban, give, teleport or announce tools for trusted staff. |
| [`roblox-ai-npcs`](skills/roblox-ai-npcs/SKILL.md) | Add AI-driven talking NPCs, speech and generated 3D content with Roblox's built-in generation services. Use for chatting NPCs, text-to-speech, or in-game object generation. |
| [`roblox-battle-pass`](skills/roblox-battle-pass/SKILL.md) | Build a season pass with free and premium tracks, XP, missions, resets and fair claiming. Use when adding a battle pass or seasonal progression. |
| [`roblox-crafting`](skills/roblox-crafting/SKILL.md) | Build crafting, smelting, upgrades and recipes with server checks and timers that continue offline. Use for survival, RPG or factory games. |
| [`roblox-daily-rewards`](skills/roblox-daily-rewards/SKILL.md) | Add daily login rewards, streaks, playtime rewards and promo codes that cannot be claimed twice. Use to bring players back or to run social media codes. |
| [`roblox-dialogue`](skills/roblox-dialogue/SKILL.md) | Build NPC conversations with branching choices, conditions, typewriter text and quest hooks. Use for story games, shopkeepers or tutorials. |
| [`roblox-fps-viewmodel`](skills/roblox-fps-viewmodel/SKILL.md) | Create first-person arms and weapon viewmodels with sway, bobbing, aiming and recoil. Use for first-person shooters or tools seen up close. |
| [`roblox-guns-hitscan`](skills/roblox-guns-hitscan/SKILL.md) | Build guns with server-checked hits, ammo, reloading, spread, recoil and fair lag handling. Use for FPS or TPS weapons that hit instantly. |
| [`roblox-inventory`](skills/roblox-inventory/SKILL.md) | Build inventories, hotbars, equipment, stacking and item definitions stored safely in player data. Use for backpacks, loot, equipment slots or items with unique stats. |
| [`roblox-loot-tables`](skills/roblox-loot-tables/SKILL.md) | Create weighted random drops, rarity tiers, luck and pity systems with testable odds. Use for chests, enemy drops, fishing, eggs or random rewards. |
| [`roblox-melee-combat`](skills/roblox-melee-combat/SKILL.md) | Build sword and fist combat with combos, hitboxes, blocking, parry, stun and knockback, judged by the server. Use for battlegrounds, RPG melee or anime fighting games. |
| [`roblox-pets`](skills/roblox-pets/SKILL.md) | Build pets that follow, hatch from eggs, level up and give bonuses, without lagging the server. Use for pet simulators, companions or mounts. |
| [`roblox-placement-system`](skills/roblox-placement-system/SKILL.md) | Let players place, rotate, move and save furniture or buildings on a grid with server checks. Use for housing, tycoons, tower defense or sandbox building. |
| [`roblox-projectiles`](skills/roblox-projectiles/SKILL.md) | Simulate arrows, rockets, grenades and spells with travel time, gravity and accurate hits. Use when physics bullets lag, pass through walls, or look choppy. |
| [`roblox-quests`](skills/roblox-quests/SKILL.md) | Build quests, missions, daily tasks and achievements driven by game events and data. Use for story quests, daily objectives, battle pass tasks or progress tracking. |
| [`roblox-round-system`](skills/roblox-round-system/SKILL.md) | Run lobby, intermission, voting, round and results loops for minigames and arena games. Use for round-based games, murder mystery, battle royale or minigame collections. |
| [`roblox-settings-menu`](skills/roblox-settings-menu/SKILL.md) | Build a settings menu for music, effects, graphics, controls and privacy that saves and applies instantly. Use when adding player options. |
| [`roblox-shop`](skills/roblox-shop/SKILL.md) | Build an in-game shop for coins and Robux items, with server purchases, categories, sales and good presentation. Use for item stores, upgrade menus or NPC vendors. |
| [`roblox-social-features`](skills/roblox-social-features/SKILL.md) | Add friend bonuses, invites, parties, group perks, gifting and emotes. Use when players should bring friends or play together. |
| [`roblox-teleport-matchmaking`](skills/roblox-teleport-matchmaking/SKILL.md) | Move players between places, reserve servers, pass data safely and build queues or lobbies. Use for multi-place games, dungeons, ranked queues or party teleports. |
| [`roblox-trading`](skills/roblox-trading/SKILL.md) | Build safe player-to-player trading with confirmation, anti-scam and anti-duplication protection. Use when players should exchange items or pets. |

</details>

<details>
<summary><b>Genre guides</b> (6): General guides to obbies, tycoons, simulators, tower defense, racing and horror</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-horror`](skills/roblox-horror/SKILL.md) | Build horror with atmosphere, stalking monsters, chases, hiding, puzzles and well-paced scares. Use for scary or suspense games. |
| [`roblox-obby`](skills/roblox-obby/SKILL.md) | Build obstacle courses with checkpoints, saved stages, kill bricks, skips and a good difficulty curve. Use for obbies, towers or parkour maps. |
| [`roblox-racing`](skills/roblox-racing/SKILL.md) | Build races with checkpoints, laps, positions, timers, drafting, catch-up and ghosts. Use for car, kart, boat or running races. |
| [`roblox-simulator`](skills/roblox-simulator/SKILL.md) | Build clicker, pet and incremental simulators with exponential growth, zones, rebirths and big-number formatting. Use for simulators, incremental or idle games. |
| [`roblox-tower-defense`](skills/roblox-tower-defense/SKILL.md) | Build tower defense with paths, waves, targeting, upgrades and hundreds of enemies without lag. Use for tower defense or lane defense games. |
| [`roblox-tycoon`](skills/roblox-tycoon/SKILL.md) | Build tycoons with plots, buy buttons, droppers, income, rebirths and saved progress. Use for factory, base-building or business games. |

</details>

<details>
<summary><b>Action games</b> (11): Battlegrounds, duels, swords, crime, superheroes, mechs, pirates and ninjas</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-ability-crafting`](skills/roblox-ability-crafting/SKILL.md) | Build a game where players combine elements or forces into their own attacks, discover recipes, fill an ability book and test builds in an arena. Use for element fusion fighting, ability crafting and discover-by-mixing games. |
| [`roblox-ball-deflect`](skills/roblox-ball-deflect/SKILL.md) | Build a deflect-the-ball arena where a homing ball picks a target, speeds up after every parry and knocks out whoever misses. Use for parry ball elimination games, timing duels and catch or dodge arenas. |
| [`roblox-battlegrounds`](skills/roblox-battlegrounds/SKILL.md) | Build a battlegrounds arena fighter with light combos, blocking, stun, ragdoll escapes, an ultimate meter and original characters. Use for free-for-all arenas where every player picks a move set and fights anyone nearby. |
| [`roblox-bed-defense`](skills/roblox-bed-defense/SKILL.md) | Build a team bed or base defense game with island generators, block bridging, layered defenses, a respawn that ends when the base falls, and match shops. Use for bed battles, sky island fights, egg or core defense PvP. |
| [`roblox-fighting-1v1`](skills/roblox-fighting-1v1/SKILL.md) | Build a one against one fighting or boxing game with jabs, heavies, feints, guard, stamina, counters and short ranked rounds. Use for boxing rings, martial arts duels, arm's length brawls and best of three matches. |
| [`roblox-mech-kaiju`](skills/roblox-mech-kaiju/SKILL.md) | Build a giant battle game with piloted mechs, titans or monsters, breakable armor parts, heat management, weighty movement and collapsing scenery. Use for mech arenas, mech against kaiju and giant hunting games. |
| [`roblox-ninja`](skills/roblox-ninja/SKILL.md) | Build a ninja game with hand sign technique casting, a chakra-like focus meter, substitution dodges, stealth, clan styles and missions, using original characters and lore. Use for ninja arenas, open world ninja RPGs and technique fighting. |
| [`roblox-open-world-crime`](skills/roblox-open-world-crime/SKILL.md) | Build an open city cops and robbers game with wanted heat, robbery timers, carried loot, arrests, jail, escape and vehicles, kept suitable for all ages. Use for jailbreak style escapes, heist cities and police roleplay with progression. |
| [`roblox-pirate-seas`](skills/roblox-pirate-seas/SKILL.md) | Build a pirate or sea adventure game with crewed ships, cannons, hull damage and flooding, repairs, islands, treasure and boss encounters. Use for ship battles, island-hopping adventure fighting and crew voyages. |
| [`roblox-superhero`](skills/roblox-superhero/SKILL.md) | Build a superhero game with original heroes, a power energy bar, telekinesis grab and throw, flight, rescue calls and a city that reacts. Use for open city hero play, superpower training and rescue games. |
| [`roblox-sword-fighting`](skills/roblox-sword-fighting/SKILL.md) | Build a sword fighting arena with windups, active swing windows, directional parries, clashes, lunges and server-checked blade reach. Use for samurai duels, knight melees, free-for-all sword maps and tower fights. |

</details>

<details>
<summary><b>Music, media and social games</b> (11): Rhythm, bands, dance, events, showcases, hangouts, trading and avatar catalogs</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-avatar-catalog`](skills/roblox-avatar-catalog/SKILL.md) | Build an avatar catalog and outfit maker with search, try on, saved outfits, purchase prompts, themes and sharing. Use for catalog editors, outfit inspiration feeds or dress and vote games. |
| [`roblox-concert-event`](skills/roblox-concert-event/SKILL.md) | Build a live concert, award show or brand event with a show timeline synced for every viewer, crowd energy, replays and safe hosting. Use for virtual tours, festivals or seasonal events. |
| [`roblox-dance-emotes`](skills/roblox-dance-emotes/SKILL.md) | Build a dance and emote hangout with synced group dancing, an emote menu, song-timed routines and formations. Use for emote testers, dance floors, random play dance or dance battles. |
| [`roblox-donation-booths`](skills/roblox-donation-booths/SKILL.md) | Build a donation booth game with claimable stands, filtered signs, official Robux transfers or purchases, raised totals and anti-spam rules. Use for booth plazas, tip stages or stand games. |
| [`roblox-idol-career`](skills/roblox-idol-career/SKILL.md) | Build a fame career game where players audition, train, debut, perform and grow an audience as a singer, actor or video creator. Use for trainee stories, group labels or channel tycoons. |
| [`roblox-instruments-bands`](skills/roblox-instruments-bands/SKILL.md) | Build playable instruments, band stages and orchestras with seats, live note relay between players, pitch from samples, sheet guides, conducting and audience features. Use for piano halls, band simulators, marching bands and karaoke rooms. |
| [`roblox-movie-animation-makers`](skills/roblox-movie-animation-makers/SKILL.md) | Build an in-game movie or animation maker with actors, keyframes, a timeline, playback, safe captions and sharing. Use for video editors, meme animation places or director games. |
| [`roblox-rhythm`](skills/roblox-rhythm/SKILL.md) | Build a rhythm game with note charts timed to the song, timing windows, combo scoring, latency calibration, a synced multiplayer start and server-checked results. Use for falling note lanes, tap tiles, note battles and slicing games. |
| [`roblox-roleplay-hangout`](skills/roblox-roleplay-hangout/SKILL.md) | Build a hangout or voice chat place with cozy gathering spots, private rooms with owner controls, shared activities and strong safety tools. Use for chill spots, lounges, voice games or social towns. |
| [`roblox-showcase`](skills/roblox-showcase/SKILL.md) | Build a showcase or atmosphere world that people explore for its beauty, mood or craft, with viewpoints, secrets, photo tools and smooth performance. Use for scenic places, museums or walkthroughs. |
| [`roblox-trading-hub`](skills/roblox-trading-hub/SKILL.md) | Build a trading hub where players post have and want listings, browse stands, meet and swap safely. Use for trade plazas, collectible swap games, card or toy trading and market places. |

</details>

<details>
<summary><b>Obby and movement games</b> (11): Classic, tower, troll, teamwork and escape obbies, runners, rides and parkour</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-auto-runner`](skills/roblox-auto-runner/SKILL.md) | Build an auto runner or rhythm dash game with constant forward speed, one-button jumps, beat-synced levels, instant retry and verified finishes. Use for music platformers, lane runners and endless runners. |
| [`roblox-classic-obby`](skills/roblox-classic-obby/SKILL.md) | Build a long classic or mega obby with hundreds of stages in themed worlds, server-checked progress, stage select, streaming and a fair skip. Use for mega obbies, easy obbies or themed stage courses. |
| [`roblox-difficulty-chart-obby`](skills/roblox-difficulty-chart-obby/SKILL.md) | Build a difficulty chart obby with color coded tiers, a visible chart, a tuned difficulty curve, tier badges and death data for rebalancing. Use for chart obbies or chart towers. |
| [`roblox-dont-touch-horror-obby`](skills/roblox-dont-touch-horror-obby/SKILL.md) | Build a do-not-do-that horror obby where one rule, such as no splashing or no noise, wakes a monster. Covers noise meters, fair hazards, co-op rescue and mild scares. Use for stay-quiet, stay-dry or keep-moving games. |
| [`roblox-escape-obby`](skills/roblox-escape-obby/SKILL.md) | Build an escape-the-villain obby with a chasing character, fair catches, checkpoints, themed stages and co-op moments. Use for prison runs, spooky house escapes or any run-from-someone obstacle course. |
| [`roblox-parkour`](skills/roblox-parkour/SKILL.md) | Build a parkour movement game with momentum, wall runs, vaults, slides, ledge grabs, timed routes and server checks. Use for city free running, first-person parkour, speedrun courses or parkour tag. |
| [`roblox-ride-games`](skills/roblox-ride-games/SKILL.md) | Build cart rides, coasters and downhill rides with smooth track movement, speed control, derailing, checkpoints and co-op seats. Use for cart rides, sled or bike descents and silly-vehicle downhill runs. |
| [`roblox-scale-twist-obby`](skills/roblox-scale-twist-obby/SKILL.md) | Build a one-twist obby where you shrink, grow, speed up, ride something or lose a move, with server-set body stats and stages designed around them. Use for obby-but-you titles and step-by-step speed escapes. |
| [`roblox-teamwork-obby`](skills/roblox-teamwork-obby/SKILL.md) | Build a co-op or two player obby with pressure plate gates, partner pairing, shared checkpoints, tethers, roles and a plan for leavers. Use for duo obbies, carry puzzles or team escapes. |
| [`roblox-tower-obby`](skills/roblox-tower-obby/SKILL.md) | Build a randomized tower obby with stacked sections, a shared round timer, no checkpoints, server-checked finishes and safe power-ups. Use for tower climbs, round obbies or daily towers. |
| [`roblox-troll-tower`](skills/roblox-troll-tower/SKILL.md) | Build a social troll tower where players climb together and can grab, carry and toss each other, with free escapes, immunity, safe zones and anti-abuse rules. Use for carry towers or prank obbies. |

</details>

<details>
<summary><b>Party and table games</b> (11): Minigames, elimination shows, hide and seek, drawing, quizzes, words, chess and cards</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-board-card-games`](skills/roblox-board-card-games/SKILL.md) | Build chess, checkers, card, tile and bingo games with a server rules engine, private hands, turn order, reconnect handling and bots. Use for any tabletop game, classic or newly invented. |
| [`roblox-category-quiz`](skills/roblox-category-quiz/SKILL.md) | Build name-it, category, feud and trivia games with forgiving answer matching, rarity scoring, reviewed question banks and filtered player text. Use for name all the animals, flag quizzes or survey show games. |
| [`roblox-co-op-comedy`](skills/roblox-co-op-comedy/SKILL.md) | Build a co-op comedy game where players are chained, carry each other or share one vehicle, with safe ropes, shared checkpoints, rescue moves and solo fallback. Use for two player obbies and wobbly physics parties. |
| [`roblox-drawing-coloring`](skills/roblox-drawing-coloring/SKILL.md) | Build drawing, copying, color-by-number and color-matching games with a server-owned canvas, fair accuracy scoring, safe sharing and duels. Use for copy the picture, draw from memory, flag painting or coloring books. |
| [`roblox-elimination-show`](skills/roblox-elimination-show/SKILL.md) | Build an elimination game show with stop-and-go rounds, memory bridges, votes, spectating and a final winner. Use for survive-the-challenge shows, reality contests and last-player-standing round series. |
| [`roblox-hide-and-seek`](skills/roblox-hide-and-seek/SKILL.md) | Build hide and seek or prop hunt with server-run disguises, fair seeker tags, hiding maps, taunts and role rotation. Use for classic seek, object morphs, paint-to-blend games or monster hunts. |
| [`roblox-math-education`](skills/roblox-math-education/SKILL.md) | Build a learning or school game with server-made questions, fair answer checks, adaptive difficulty and feedback that teaches. Use for math races, quiz survival, classroom sims and study games. |
| [`roblox-minigame-party`](skills/roblox-minigame-party/SKILL.md) | Build a minigame party game with a plug-in minigame contract, fair picking by player count, safe cleanup, spectating and party-friendly rewards. Use for round-based party collections, duel tables and festival stalls. |
| [`roblox-table-duels`](skills/roblox-table-duels/SKILL.md) | Build seated table duels and pressure minigames with fair turns, hidden information the server protects, turn timers, clean forfeits and rematches. Use for bluffing, risk and take-a-turn games for 2 to 4. |
| [`roblox-tag-and-chase`](skills/roblox-tag-and-chase/SKILL.md) | Build tag games and playground chases with server-checked tags, lag-fair ranges, no tag-backs, bomb timers, freeze tag and musical chairs. Use for tag, hot potato, dodgeball and infection modes. |
| [`roblox-word-battle`](skills/roblox-word-battle/SKILL.md) | Build word chain, word bomb and spelling games with a server turn clock, dictionary checks, no repeats, filtered display and fair elimination. Use for last-letter duels, letter bomb tables and spelling races. |

</details>

<details>
<summary><b>Puzzle, story and adventure games</b> (11): Escape rooms, merging, cleaning, scavenger hunts, chapter stories, jobs and road trips</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-casual-puzzle`](skills/roblox-casual-puzzle/SKILL.md) | Build one-screen puzzles such as block fitting, one stroke paths, unscrewing, line drawing and minesweeper, with server-checked moves, level data, daily boards, hints and stars. Use for phone friendly puzzle games. |
| [`roblox-choice-adventure`](skills/roblox-choice-adventure/SKILL.md) | Build short goal and choice games with timed errands, two-door decisions, visible consequences and several endings, using a server route graph. Use for catch-your-flight, shopping errands and would-you-rather towers. |
| [`roblox-cleaning-satisfying`](skills/roblox-cleaning-satisfying/SKILL.md) | Build cleaning, washing, tidying and other satisfying games with a server dirt grid, fair brush checks, completion feedback, tools and upgrades. Use for power washing, pool, room and ASMR style games. |
| [`roblox-driving-test-comedy`](skills/roblox-driving-test-comedy/SKILL.md) | Build pass-the-test comedy games with a server examiner that tracks speed, stop lines and cones, a reacting instructor, penalty points and retries. Use for driving, boat or bike license games and exam day comedies. |
| [`roblox-escape-room`](skills/roblox-escape-room/SKILL.md) | Build escape rooms with chained puzzles, clues, keypads and locks, per-party room copies, hints and timers, all checked by the server. Use for themed rooms, endless room series and co-op puzzle escapes. |
| [`roblox-exploration-expedition`](skills/roblox-exploration-expedition/SKILL.md) | Build expedition and exploration games with stamina, warmth, supplies, camps as checkpoints, weather, landmarks and team rescue. Use for mountain climbing, polar treks, caving, hiking and backpacking games. |
| [`roblox-job-operator`](skills/roblox-job-operator/SKILL.md) | Build job and operator simulators where players take requests, judge them, act in steps and get scored, from dispatcher and lifeguard to barber, mechanic or courier. Includes a server ticket queue and ranks. |
| [`roblox-merge-puzzle`](skills/roblox-merge-puzzle/SKILL.md) | Build merge and combine games with a server grid or recipe book, item tiers, spawners, orders, discovery and offline rules. Use for number merging, drop-and-merge, element crafting and merge shops. |
| [`roblox-road-trip`](skills/roblox-road-trip/SKILL.md) | Build a co-op road trip game with a car that burns fuel and breaks down, scavenging stops, an endless or staged road and distance goals. Use for desert drives, camper vans, RV escapes and train journeys. |
| [`roblox-scavenger-hunt`](skills/roblox-scavenger-hunt/SKILL.md) | Build find-them-all games with hidden collectibles, server-checked pickup, a saved index, hints, difficulty tiers and new areas. Use for collect-the-items, secret hunting, seasonal egg style hunts and hidden object games. |
| [`roblox-story-games`](skills/roblox-story-games/SKILL.md) | Build chapter based story games with a server director, party objectives, group choices, cutscene beats, checkpoints and multiple endings. Use for co-op stories, mystery chapters and family adventure episodes. |

</details>

<details>
<summary><b>RPG and creature games</b> (11): Action, turn-based and dungeon RPGs, taming, civilizations, animals, dragons and horses</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-action-rpg`](skills/roblox-action-rpg/SKILL.md) | Build an action RPG with real-time combat, classes, quests, bosses, loot and levels, where the server decides every hit and reward. Use for open world RPGs, sword adventures and roguelite survivor games. |
| [`roblox-animal-life`](skills/roblox-animal-life/SKILL.md) | Build an animal life simulator where players live as wolves, cats, birds or insects, follow scents, form packs, find food, raise young and roleplay in the wild. Use for feral survival and pet-eye-view games. |
| [`roblox-anime-rpg`](skills/roblox-anime-rpg/SKILL.md) | Build an original anime style RPG with combo strings, flashy techniques, a power-up meter, lineages and story arcs, using your own world and characters. Use for cursed-energy, demon-hunter or ninja style adventures. |
| [`roblox-civilization-survival`](skills/roblox-civilization-survival/SKILL.md) | Build a tribe or village survival game where players found settlements, gather and share stockpiles, take jobs, advance through ages, trade and fight rival towns. Use for civilization, dynasty and tribe games. |
| [`roblox-dragon-dinosaur`](skills/roblox-dragon-dinosaur/SKILL.md) | Build a dragon or dinosaur game where players hatch, feed and grow a creature through life stages, survive, fly or hunt, collect species and breed. Use for creature survival, dragon riding and dino parks. |
| [`roblox-dungeon-crawler`](skills/roblox-dungeon-crawler/SKILL.md) | Build a dungeon crawler or raid game with party lobbies, randomized rooms, clear-to-open doors, boss phases, difficulty tiers and personal loot. Use for dungeon runs, roguelite descents and raid bosses. |
| [`roblox-forge-crafting`](skills/roblox-forge-crafting/SKILL.md) | Build a mine and forge game where players dig ores, choose a recipe mix, hammer in a timing minigame and get weapons or tools with traits. Use for blacksmith RPGs, mining tycoons and forge simulators. |
| [`roblox-horse-riding`](skills/roblox-horse-riding/SKILL.md) | Build a horse game with gaits, stamina, care and bonding, wild horse taming, breeding with inherited coats, stables, trails and competitions. Use for ranches, equestrian roleplay, show jumping and horse racing. |
| [`roblox-medieval-kingdom`](skills/roblox-medieval-kingdom/SKILL.md) | Build a medieval or fantasy kingdom roleplay with roles from peasant to monarch, jobs, decrees, guards, courts, castles and fair limits on power. Use for castle roleplay, royal towns and kingdom tycoons. |
| [`roblox-monster-taming`](skills/roblox-monster-taming/SKILL.md) | Build a creature catching game with wild encounters, catch chances, unique stats, a team and storage, habitats and evolution, using your own creatures. Use for monster collectors, lasso taming and creature ranches. |
| [`roblox-turn-based-rpg`](skills/roblox-turn-based-rpg/SKILL.md) | Build a turn-based RPG with a server-run battle system, speed order, skills and statuses, timed blocks, parties and roguelike runs. Use for JRPG adventures, deckbuilder dungeons and tactical battles. |

</details>

<details>
<summary><b>Roleplay and life games</b> (11): Towns, schools, emergency services, pets, fashion, makeup, food and careers</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-camp-school-horror-roleplay`](skills/roblox-camp-school-horror-roleplay/SKILL.md) | Build themed night roleplay at a summer camp, sleepover or night school with day and night phases, safe light, campfire fuel, gentle scares, a visitor character and comfort settings. Use for spooky social games. |
| [`roblox-dress-up`](skills/roblox-dress-up/SKILL.md) | Build a dress up or fashion show game with themes, a timed wardrobe, a runway, anonymous peer voting, fair scoring, ranks and outfit saving. Use for runway contests, outfit battles or styling games. |
| [`roblox-emergency-services`](skills/roblox-emergency-services/SKILL.md) | Build police, fire, medical or rescue roleplay with a dispatch queue, call types, unit roles, scene work, civilians and fair enforcement rules. Use for patrol, firefighter, paramedic or lifeguard games. |
| [`roblox-facility-roleplay`](skills/roblox-facility-roleplay/SKILL.md) | Build facility, containment, prison or asylum roleplay with clearance keycards, lockdowns, teams with different goals, breaches and fair capture rules. Use for secret lab or anomaly containment games. |
| [`roblox-food-mukbang`](skills/roblox-food-mukbang/SKILL.md) | Build cooking, bakery, restaurant roleplay or eating show games with server-run stations, recipe steps, cook and burn timers, orders, shared kitchens and eating emotes. Use for food and mukbang games. |
| [`roblox-life-simulator`](skills/roblox-life-simulator/SKILL.md) | Build a life or career simulator with jobs, multi-step shifts, promotions, paychecks, homes, gentle needs and player choices. Use for work-your-way-up, town job or grow-up life games. |
| [`roblox-makeup-decorating`](skills/roblox-makeup-decorating/SKILL.md) | Build makeup, nail, cake, lunch box or room decorating contests with a layered paint canvas, server-checked strokes, undo, themes, judging and client commissions. Use for creative styling and decorate games. |
| [`roblox-morph-roleplay`](skills/roblox-morph-roleplay/SKILL.md) | Build a morph or character roleplay game with a server-checked costume catalog, unlocks, hidden morph hunting, factions and ability-light roleplay. Use for creature, robot, animal or original character roleplay. |
| [`roblox-pet-care`](skills/roblox-pet-care/SKILL.md) | Build a pet care and adoption game with gentle needs, care actions, growth stages, following pets, homes and safe trading. Use for adopt-a-pet, raise-a-creature, baby care or animal rescue games. |
| [`roblox-school-roleplay`](skills/roblox-school-roleplay/SKILL.md) | Build a school roleplay game with a bell timetable, limited staff roles, classrooms, attendance, clubs and moderation. Use for high school, academy, boarding school or magic school roleplay. |
| [`roblox-town-roleplay`](skills/roblox-town-roleplay/SKILL.md) | Build a town or family roleplay game with claimable houses, door permissions, jobs, vehicles, outfits, props, filtered name signs and moderation. Use for city life, family, daycare and dollhouse roleplay. |

</details>

<details>
<summary><b>Shooter and vehicle combat games</b> (10): Arena, sniper, tactical and zombie shooters, battle royale, heists, tanks and ships</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-arena-shooter`](skills/roblox-arena-shooter/SKILL.md) | Build a fast arena or duel first person shooter with safe spawn picking, spawn protection, kill and assist credit, movement, small maps, ranks and fair weapons. Use for free for all, team deathmatch or 1v1 duels. |
| [`roblox-battle-royale`](skills/roblox-battle-royale/SKILL.md) | Build a battle royale with a lobby, drop, floor loot, a server-run shrinking zone, spectating, squads and placements. Use for last one standing shooters, building royales or small arena royales. |
| [`roblox-gun-knife-duels`](skills/roblox-gun-knife-duels/SKILL.md) | Build short knife and gun showdown duels with challenge pads, 1v1 to 4v4 rounds, thrown blades, one-shot accuracy, ranks and skins. Use for sheriff style duels, knife arenas, revolver duels or quick draw games. |
| [`roblox-heist-stealth`](skills/roblox-heist-stealth/SKILL.md) | Build heist and stealth games with guard vision and suspicion, noise, alarms, loot bags, crew roles and a getaway. Use for bank jobs, house burglary comedy, co-op robberies or sneaking games. |
| [`roblox-hunting`](skills/roblox-hunting/SKILL.md) | Build a hunting game with animals that see, hear and smell, tracks and blood trails, fair shot placement, trophies and gear. Use for deer or hog hunting, falconry, dinosaur tracking or open-world wildlife games. |
| [`roblox-naval-air-combat`](skills/roblox-naval-air-combat/SKILL.md) | Build warship, plane and combined arms battles with simple flight and sailing, turrets, missile lock and flares, carriers and team objectives. Use for dogfights, sea battles, ship duels or air and sea wars. |
| [`roblox-sniper`](skills/roblox-sniper/SKILL.md) | Build a sniper game with scoped aiming, server-simulated bullets with travel time and drop, breath control, headshots, counterplay, contracts and duels. Use for sniper arenas, sniper versus runners or find the target games. |
| [`roblox-tactical-shooter`](skills/roblox-tactical-shooter/SKILL.md) | Build a team tactical shooter with slow deliberate fights, downed and revive states, squads, objectives, loadout classes and mission or large battle modes. Use for police raid, milsim or capture the point games. |
| [`roblox-tank-combat`](skills/roblox-tank-combat/SKILL.md) | Build a tank game with weighty driving, slow turrets, server shells, armor angles, weak spots, upgrade trees and team battles. Use for realistic tank battles, crew tanks, tank arenas or tank evolution games. |
| [`roblox-zombie-waves`](skills/roblox-zombie-waves/SKILL.md) | Build a co-op wave shooter with a server wave director, spawn budgets, validated shots, downed teammates and between-wave upgrades. Use for zombie survival, horde arenas or base defense shooting. |

</details>

<details>
<summary><b>Simulator and collecting games</b> (11): Fishing, gardens, pets, mining, clickers, rarity rolls, stealing and training</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-fishing`](skills/roblox-fishing/SKILL.md) | Build a fishing game with casting, bites, a fair reel fight, rarity tables, zones, rods and selling. Use for cast-and-collect, realistic angling, ice fishing or fishing tycoons. |
| [`roblox-garden-growing`](skills/roblox-garden-growing/SKILL.md) | Build a garden or farm game with plots, real time crop growth that continues offline, seed shop restocks, mutations, harvest and selling. Use for grow a plant games, idle gardens, crop or animal farms. |
| [`roblox-idle-clicker`](skills/roblox-idle-clicker/SKILL.md) | Build a clicker or idle game with server counted clicks, generators, growing costs, offline earnings, rebirths and readable big numbers. Use for clicker simulators, idle tycoon style incrementals or click to gain games. |
| [`roblox-launch-throw`](skills/roblox-launch-throw/SKILL.md) | Build a throw, launch or distance game with a power meter, server-computed arcs, landing zones, prizes and range upgrades. Use for throw-for-pets, cannon launch, long-drive or fling games. |
| [`roblox-mining-digging`](skills/roblox-mining-digging/SKILL.md) | Build a mining, digging or drilling game with a server owned block grid made on demand, tool power, backpack limits, depth layers, ores and selling. Use for dig to find games, mine tycoons, drill games or hole digging. |
| [`roblox-pet-collecting`](skills/roblox-pet-collecting/SKILL.md) | Build a pet hatching game with eggs, displayed hatch odds, unique pet copies, equip slots, multipliers, fusing and worlds. Use for hatch and collect simulators, egg hunting games or pet raising collections. |
| [`roblox-rng-rolling`](skills/roblox-rng-rolling/SKILL.md) | Build a roll for rarity game with server rolls, exact displayed odds, luck boosts, pity, auto roll, a collection index and crafting sinks. Use for aura RNG, roll for army or cars, or any 1 in N chase game. |
| [`roblox-speed-incremental`](skills/roblox-speed-incremental/SKILL.md) | Build a plus one per step incremental where moving raises speed, jump or size, which opens longer courses, wins and rebirths. Use for speed simulators, keyboard escape courses, plus one evolution or train to get further games. |
| [`roblox-steal-collect`](skills/roblox-steal-collect/SKILL.md) | Build a steal and defend collection game with plots that earn income, carrying stolen items home, base locks, chasing and protection for new players. Use for steal a pet, egg heist, or collect and raid base games. |
| [`roblox-strength-training`](skills/roblox-strength-training/SKILL.md) | Build a gym or training game with rep timing, per-muscle growth, weights, gates that test strength and contests. Use for lifting simulators, plus-one-strength games or train-and-fight loops. |
| [`roblox-swarm-colony`](skills/roblox-swarm-colony/SKILL.md) | Build a swarm, colony or army game where one player commands many units that gather, fight and multiply. Use for bee hives, ant nests, army tycoons, troop rolling or follower armies. |

</details>

<details>
<summary><b>Tycoon, building and vehicle games</b> (13): Shops, parks, factories, block building, physics, crashes, driving, flight and trains</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-build-and-ride`](skills/roblox-build-and-ride/SKILL.md) | Build a game where players assemble a boat, car or cart from blocks and parts, launch it through hazards, earn by distance and upgrade. Use for boat-for-treasure, build-a-car or draw-a-cart games. |
| [`roblox-creative-building`](skills/roblox-creative-building/SKILL.md) | Build a home building and decorating game with plots, furniture placement, painting, budgets, saving and visiting. Use for house builders, dream home roleplay, interior design or renovation games. |
| [`roblox-destruction-crash`](skills/roblox-destruction-crash/SKILL.md) | Build a crash or destruction game with breakable structures, support collapse, vehicle impact damage, debris budgets and resets. Use for car crash sandboxes, demolition games or smash-to-earn loops. |
| [`roblox-driving-world`](skills/roblox-driving-world/SKILL.md) | Build an open-world driving game with a road network, delivery and passenger jobs, fuel, traffic, car meets and map streaming. Use for cruising, truck, bus, taxi, road trip or driving roleplay games. |
| [`roblox-factory-automation`](skills/roblox-factory-automation/SKILL.md) | Build a factory or automation game with droppers, conveyors, processors, sellers, bottlenecks and offline production. Use for conveyor tycoons, product factories or planning-style industry games. |
| [`roblox-flight-simulator`](skills/roblox-flight-simulator/SKILL.md) | Build a flight game with a forgiving flight model, takeoff and landing, routes and passengers, cockpit controls and server-checked rewards. Use for airliner sims, landing challenges or light air games. |
| [`roblox-motorcycle-offroad`](skills/roblox-motorcycle-offroad/SKILL.md) | Build a dirt bike, moped or 4x4 game with wheelies, flips, trick combos, mud and rock trails, winching and crashes. Use for motocross, bike life, stunt riding, mudding or off-road trail games. |
| [`roblox-physics-playground`](skills/roblox-physics-playground/SKILL.md) | Build a ragdoll or physics sandbox with grabbing, throwing, spawnable toys, safe network ownership and anti-grief rules. Use for fling games, ragdoll playgrounds, dummy sandboxes or toy physics worlds. |
| [`roblox-shop-tycoon`](skills/roblox-shop-tycoon/SKILL.md) | Build a restaurant, bakery, cafe, salon or store tycoon with customers, orders, hands-on service, staff and decoration. Use when players run a business by serving visitors and expanding it. |
| [`roblox-theme-park-tycoon`](skills/roblox-theme-park-tycoon/SKILL.md) | Build a theme park, water park, zoo, aquarium, hotel or airport tycoon where placed attractions draw simulated guests who queue, rate and pay. Use for park builders and hospitality management. |
| [`roblox-train-bus-truck`](skills/roblox-train-bus-truck/SKILL.md) | Build a train, bus or truck game with routes, stops, timetables, doors, passengers, cargo contracts and scoring for smooth driving. Use for railway sims, bus sims, trucking or delivery hauling. |
| [`roblox-vehicle-collection-tycoon`](skills/roblox-vehicle-collection-tycoon/SKILL.md) | Build a car dealership, garage or vehicle collecting game with showrooms, buying, restoring, selling and driving owned cars. Use for dealership tycoons, car flipping, auctions or roll-for-cars games. |
| [`roblox-voxel-sandbox`](skills/roblox-voxel-sandbox/SKILL.md) | Build a block building sandbox with a voxel grid, placing and breaking, chunked saving, plots or worlds and permissions. Use for block builders, pixel islands, build battles or mine-and-build games. |

</details>

<details>
<summary><b>Racing and sports games</b> (10): Circuit racing, drift, soccer, basketball, volleyball, golf, skating and more</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-american-football-baseball`](skills/roblox-american-football-baseball/SKILL.md) | Build American football, baseball or ice hockey games with timed pitches and swings, passing and catching, downs, innings and positions. Use for bat and ball games, gridiron matches or rink sports. |
| [`roblox-anime-sports`](skills/roblox-anime-sports/SKILL.md) | Build an ability-based sports game where styles give special shots, dashes, a charged awakening meter and dramatic moments on top of soccer, volleyball, basketball or other ball rules. Use for super-powered sports. |
| [`roblox-basketball`](skills/roblox-basketball/SKILL.md) | Build a basketball game with a timed shot meter, contests, dunks, steals, rebounds, half court or full court matches and player builds. Use for pickup parks, ranked teams, arcade hoops or career modes. |
| [`roblox-board-sports`](skills/roblox-board-sports/SKILL.md) | Build a skateboarding, snowboarding, skiing, surfing or skating game with air tricks, spins, grabs, grinds, clean landings, lines and combos. Use for skate parks, ski resorts, wave riding or downhill runs. |
| [`roblox-circuit-racing`](skills/roblox-circuit-racing/SKILL.md) | Build a circuit or formula racing game with qualifying, sector times, track limits, penalties, pit stops and tire wear. Use for grand prix, touring car, motorcycle road racing or drag events. |
| [`roblox-drift`](skills/roblox-drift/SKILL.md) | Build a drift or touge game with slide scoring, angle and speed combos, wall clipping rules, tandem runs, tuning and car meets. Use for drifting, mountain pass runs, drift karts or gymkhana. |
| [`roblox-golf-bowling-pool`](skills/roblox-golf-bowling-pool/SKILL.md) | Build golf, mini golf, bowling, pool, darts or other take-turns aiming games with aim and power input, physics balls, turns, scoring and spin. Use for precision target sports and casual table games. |
| [`roblox-soccer`](skills/roblox-soccer/SKILL.md) | Build a soccer (association football) game with a server-owned ball, dribbling, charged kicks, passing, tackles, goals, keepers and teams. Use for pitch matches, street football, penalty duels, car soccer or career modes. |
| [`roblox-tennis-combat-sports`](skills/roblox-tennis-combat-sports/SKILL.md) | Build tennis, table tennis, badminton, wrestling, sumo, arm wrestling and other one against one sports with timing, stamina, rallies, pins and referee calls. Use for duel style or tournament sport games. |
| [`roblox-volleyball`](skills/roblox-volleyball/SKILL.md) | Build a volleyball game with serves, bumps, sets, spikes, blocks, three-touch rallies and timed hits. Use for court or beach volleyball, 2D volleyball, sepak takraw or slap ball games. |

</details>

<details>
<summary><b>Strategy games</b> (4): Map conquest, base building, unit tower defense and attacking lanes</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-country-conquest`](skills/roblox-country-conquest/SKILL.md) | Build a map conquest or nation strategy game with provinces, troop growth, attacks, income, buildings, alliances and clear readable maps. Use for territory wars, grand strategy, map painting or nation roleplay. |
| [`roblox-reverse-attack-defense`](skills/roblox-reverse-attack-defense/SKILL.md) | Build a game where the player attacks, sending units down lanes or besieging a fortress against automated defenses. Use for reverse tower defense, lane battlers, siege and raid games. |
| [`roblox-rts-base-building`](skills/roblox-rts-base-building/SKILL.md) | Build a strategy game with a base, an economy, squads that follow orders and fair battles. Use for army builders, military or medieval bases, map conquest and real-time commander games. |
| [`roblox-unit-tower-defense`](skills/roblox-unit-tower-defense/SKILL.md) | Build a unit collecting tower defense with summons, a loadout, placement limits, in-match upgrades and co-op waves. Use for hero, creature or troop collecting tower defense games. |

</details>

<details>
<summary><b>Survival and horror games</b> (11): Anomalies, killers, social deduction, disasters, backrooms, islands and ape movement</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-anomaly`](skills/roblox-anomaly/SKILL.md) | Build a spot the anomaly horror game with loops, night shifts, suspicious visitors, clues and fair judgment. Use for anomaly hunts, inspector jobs, is it human games and looping corridor horror. |
| [`roblox-ape-vr`](skills/roblox-ape-vr/SKILL.md) | Build arm movement games where players climb and leap by pushing with their hands, in VR and on screens. Use for ape and monkey games, VR tag, climbing horror and hand locomotion chases. |
| [`roblox-bunker-paranoia`](skills/roblox-bunker-paranoia/SKILL.md) | Build a knock at the door shelter game with visitors, team votes, limited supplies, hidden impostors and delayed consequences. Use for bunker survival, let them in games and house sitting horror. |
| [`roblox-disaster-survival`](skills/roblox-disaster-survival/SKILL.md) | Build a disaster survival game with warnings, readable hazards, shelter rules, rising floods, maps and short rounds. Use for natural disasters, rising lava, tsunami escape and build to survive games. |
| [`roblox-killer-vs-survivors`](skills/roblox-killer-vs-survivors/SKILL.md) | Build an asymmetric chase game with one hunter and a team of survivors, objectives, downs, rescues and escapes. Use for killer versus survivor, beast escape and last one standing horror games. |
| [`roblox-liminal-backrooms`](skills/roblox-liminal-backrooms/SKILL.md) | Build liminal horror with endless rooms, level design that unsettles, seeded generation, rare creatures and co-op escape goals. Use for backrooms, poolrooms, empty malls and other liminal exploration. |
| [`roblox-monster-chase-horror`](skills/roblox-monster-chase-horror/SKILL.md) | Build room by room monster horror with numbered doors, fair tells, hiding spots, keys, chases and co-op runs. Use for door progression horror, mascot monster escapes and chapter chase games. |
| [`roblox-night-survival`](skills/roblox-night-survival/SKILL.md) | Build a survive the nights game with a day and night cycle, a camp fire, scavenging, growing night threats and co-op roles. Use for forest camping horror, 99 nights style survival and hideouts. |
| [`roblox-sea-island-survival`](skills/roblox-sea-island-survival/SKILL.md) | Build island, raft and one block survival with resource gathering, grid expansion, needs, night threats and escape goals. Use for stranded island, raft at sea, sky block and one block games. |
| [`roblox-social-deduction`](skills/roblox-social-deduction/SKILL.md) | Build a social deduction or murder mystery game with secret roles, clues, meetings, voting and fair reveals. Use for murder mystery, impostor, mafia, traitor and skinwalker games. |
| [`roblox-train-frontier-survival`](skills/roblox-train-frontier-survival/SKILL.md) | Build survival on a moving base such as a train, truck or RV with fuel, stops, looting, defense and a distance goal. Use for frontier rail survival, last train horror and road escape games. |

</details>

<details>
<summary><b>Monetization</b> (8): Passes, products, subscriptions, ads, pricing and payouts</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-ads-rewards`](skills/roblox-ads-rewards/SKILL.md) | Earn from rewarded video ads and immersive ads placed inside a game. Use when adding watch-to-earn rewards, billboards or portals. |
| [`roblox-developer-products`](skills/roblox-developer-products/SKILL.md) | Sell repeatable Robux purchases such as coins, boosts and revives, with receipt handling that never loses or double-grants. Use for developer products or ProcessReceipt. |
| [`roblox-earnings-payouts`](skills/roblox-earnings-payouts/SKILL.md) | Understand how Roblox creators earn and cash out, including fees, DevEx, Creator Rewards and group payouts. Use when asked how much a game makes or how to get paid. |
| [`roblox-economy-balance`](skills/roblox-economy-balance/SKILL.md) | Balance in-game currency with sources, sinks, pricing curves and inflation checks. Use when progression is too fast, too slow, or everyone has too much money. |
| [`roblox-game-passes`](skills/roblox-game-passes/SKILL.md) | Sell one-time permanent perks with ownership checks, instant activation and gifting alternatives. Use for VIP, double coins or any permanent unlock. |
| [`roblox-paid-random-items`](skills/roblox-paid-random-items/SKILL.md) | Follow Roblox rules for eggs, crates, spins and luck boosts bought with Robux, including odds display and regional limits. Use whenever randomness and Robux meet. |
| [`roblox-price-strategy`](skills/roblox-price-strategy/SKILL.md) | Set Robux prices, bundles, starter packs, regional and optimized pricing without hurting trust. Use when deciding what to sell and for how much. |
| [`roblox-subscriptions`](skills/roblox-subscriptions/SKILL.md) | Add monthly subscriptions with status checks, renewals, cancellations and lasting value. Use for memberships, monthly VIP or recurring perks. |

</details>

<details>
<summary><b>Marketing</b> (14): Plans, store pages, short videos, ads, creators, launches, communities and measurement</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-ad-rules`](skills/roblox-ad-rules/SKILL.md) | Check promotions, sponsorships, giveaways and brand deals against Roblox advertising rules, including limits for players under 13. Use before accepting a sponsor, adding branded content or running a giveaway. |
| [`roblox-ads-manager`](skills/roblox-ads-manager/SKILL.md) | Set up, test and judge Roblox ad campaigns with the right goal, budget, audience and thumbnails. Use before spending Robux or money on ads, or when ads bring players who leave. |
| [`roblox-community-building`](skills/roblox-community-building/SKILL.md) | Grow and run a player community on Roblox and social apps with safe rules, moderation, feedback and events. Use for groups, Discord servers, codes, announcements or handling angry players. |
| [`roblox-creator-partnerships`](skills/roblox-creator-partnerships/SKILL.md) | Find, contact and work with YouTubers, streamers and TikTok creators fairly, with clear briefs and honest disclosure. Use for influencer outreach, sponsorship messages or creator codes. |
| [`roblox-discovery`](skills/roblox-discovery/SKILL.md) | Grow a game through recommendations, ads, search, social media and events, based on how Roblox ranks games. Use when a game has few players or before spending on ads. |
| [`roblox-icons-thumbnails`](skills/roblox-icons-thumbnails/SKILL.md) | Design and test icons, thumbnails, names and trailers that honestly win clicks. Use when impressions are high but few people play, or before a launch. |
| [`roblox-launch-campaign`](skills/roblox-launch-campaign/SKILL.md) | Run a game launch or major update with a countdown plan, soft launch, launch-day checklist and follow-up. Use when a release date is near or a past launch faded fast. |
| [`roblox-marketing-measurement`](skills/roblox-marketing-measurement/SKILL.md) | Track where players come from with share links and launch data, and find which channel brings players who stay. Use for attribution, campaign tests or deciding where to spend time and money. |
| [`roblox-marketing-plan`](skills/roblox-marketing-plan/SKILL.md) | Build a simple marketing plan with audience, promise, channels, budget and a weekly routine. Use when someone asks how to promote or grow a Roblox game, or has made a game that nobody plays. |
| [`roblox-notifications`](skills/roblox-notifications/SKILL.md) | Bring players back with event reminders, update announcements and personal notifications, without spam. Use for returning players, RSVP prompts or notification text. |
| [`roblox-shareable-moments`](skills/roblox-shareable-moments/SKILL.md) | Design moments, photo spots, invites and challenges that players want to share, so the game spreads by itself. Use to grow by word of mouth, add screenshots or improve invites. |
| [`roblox-short-videos`](skills/roblox-short-videos/SKILL.md) | Plan, film and write short vertical videos for TikTok, YouTube Shorts and Reels that make people want to play. Use for video ideas, hooks, scripts, posting plans or when clips get no views. |
| [`roblox-store-page`](skills/roblox-store-page/SKILL.md) | Write the title, description, genre and page media so that people find a game and press play. Use when renaming a game, writing a description, improving search or fixing a weak details page. |
| [`roblox-trailers`](skills/roblox-trailers/SKILL.md) | Plan and record gameplay trailers and Roblox video thumbnails that pass review. Use for launch trailers, update videos or the video on a game page. |

</details>

<details>
<summary><b>Publishing</b> (6): Release, updates, analytics, badges, translation and policy</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-analytics`](skills/roblox-analytics/SKILL.md) | Track funnels, economy and custom events with AnalyticsService, and read retention, session and revenue charts. Use when asking why players leave or what to improve. |
| [`roblox-badges`](skills/roblox-badges/SKILL.md) | Create and award badges for achievements, milestones and events, safely and with good design. Use when adding badges or checking badge ownership. |
| [`roblox-content-policy`](skills/roblox-content-policy/SKILL.md) | Check a game against Roblox's Community Standards, content ratings, IP and monetization rules before release. Use when unsure whether something is allowed, or after moderation. |
| [`roblox-live-ops`](skills/roblox-live-ops/SKILL.md) | Plan updates, events, seasons and content calendars, and run them safely on a live game. Use after launch or when players stop returning. |
| [`roblox-localization`](skills/roblox-localization/SKILL.md) | Translate a game with automatic translation, localization tables, text keys and layouts that survive longer words. Use when adding languages or when text shows untranslated. |
| [`roblox-publishing`](skills/roblox-publishing/SKILL.md) | Take a game from Studio to public with settings, access, requirements, updates and rollback. Use when releasing, updating, or when a game shows as private or unavailable. |

</details>

<details>
<summary><b>Game design</b> (6): Choosing a game type, genre benchmarks, finding similar games, core loops and onboarding</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-game-design`](skills/roblox-game-design/SKILL.md) | Turn an idea into a focused, buildable Roblox game with a core loop, scope, hook and prototype plan. Use for brainstorming, planning, or when a game is not fun. |
| [`roblox-game-finder`](skills/roblox-game-finder/SKILL.md) | Search a dated list of thousands of real Roblox games by name, subgenre, players, likes, server size and pass prices. Use to find competitors, similar games or examples to study. |
| [`roblox-game-types`](skills/roblox-game-types/SKILL.md) | Pick the right skill for any type of Roblox game, from obbies and tycoons to shooters, RPGs, roleplay, sports and horror. Read this first when someone describes a game idea. |
| [`roblox-genre-benchmarks`](skills/roblox-genre-benchmarks/SKILL.md) | Compare Roblox genres and subgenres with real numbers for players, visits, likes, server size and game pass prices. Use when choosing a genre, setting prices or judging how a game is doing. |
| [`roblox-onboarding`](skills/roblox-onboarding/SKILL.md) | Design the first five minutes so new players understand, win early and stay. Use when many players leave quickly or when building a tutorial. |
| [`roblox-vr`](skills/roblox-vr/SKILL.md) | Build or adapt games for VR headsets with comfort, hand interaction and readable UI. Use for VR-first games or adding VR support. |

</details>

<details>
<summary><b>Performance</b> (3): Frame rate, memory and network</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-memory-leaks`](skills/roblox-memory-leaks/SKILL.md) | Track down memory that keeps growing on client or server from connections, tables, instances and threads. Use when a server slows after hours or memory never falls. |
| [`roblox-network-optimization`](skills/roblox-network-optimization/SKILL.md) | Cut bandwidth and remote traffic with batching, buffers, smaller payloads and smarter replication. Use when ping rises, remotes are throttled or many objects sync. |
| [`roblox-performance`](skills/roblox-performance/SKILL.md) | Find and fix low FPS, high memory, slow joins and server lag with a measured process. Use when a game lags, crashes on phones or has a slow heartbeat. |

</details>

<details>
<summary><b>Tools</b> (14): Studio, plugins, Rojo, Blender, Open Cloud, testing and teamwork</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-assets-packages`](skills/roblox-assets-packages/SKILL.md) | Manage images, audio, meshes, animations and packages, including uploads, permissions and team reuse. Use when assets do not load, are used in many places, or belong to the wrong owner. |
| [`roblox-blender-pipeline`](skills/roblox-blender-pipeline/SKILL.md) | Model, UV, rig, bake and export from Blender or Maya to Roblox without scale, pivot or shading problems. Use when making custom meshes or fixing imports. |
| [`roblox-code-review`](skills/roblox-code-review/SKILL.md) | Review Roblox code for exploits, data loss, leaks, lag and deprecated APIs, with severity levels. Use when asked to review, audit or clean up Luau code, or before merging. |
| [`roblox-debugging`](skills/roblox-debugging/SKILL.md) | Find the cause of Roblox script errors, silent failures and multiplayer-only bugs. Use when something errors, does nothing, or works in Studio but not in the live game. |
| [`roblox-editable-assets`](skills/roblox-editable-assets/SKILL.md) | Create and change meshes and images at runtime with EditableMesh and EditableImage. Use for drawing apps, deformation, procedural shapes, minimaps or custom graphs. |
| [`roblox-open-cloud`](skills/roblox-open-cloud/SKILL.md) | Use Open Cloud web APIs and API keys to publish places, edit data stores, upload assets and message servers from outside Roblox. Use for backends, dashboards, bots or CI. |
| [`roblox-open-cloud-api`](skills/roblox-open-cloud-api/SKILL.md) | Look up Roblox Open Cloud web endpoints with their paths, parameters, scopes and request shapes. Use when calling Roblox from a website, bot, script or CI job. |
| [`roblox-rojo-toolchain`](skills/roblox-rojo-toolchain/SKILL.md) | Set up professional Roblox development with Rojo, Git, Wally, Rokit, linting, formatting and automated publishing. Use for editing in VS Code, version control or team workflows. |
| [`roblox-studio-mcp`](skills/roblox-studio-mcp/SKILL.md) | Connect an AI coding tool to Roblox Studio through the built-in MCP server and work in it safely. Use when an agent should read, edit or playtest a place directly. |
| [`roblox-studio-plugins`](skills/roblox-studio-plugins/SKILL.md) | Create Roblox Studio plugins with toolbars, dock widgets, undo support and saved settings. Use to automate building work or make editor tools. |
| [`roblox-team-workflow`](skills/roblox-team-workflow/SKILL.md) | Organize a Roblox dev team with groups, roles, Team Create, tasks, safe permissions and fair agreements. Use when working with friends, hiring or managing contributors. |
| [`roblox-testing`](skills/roblox-testing/SKILL.md) | Test Roblox games with playtest modes, multi-client sessions, unit tests and a pre-release checklist. Use before publishing, after a risky change, or when asked to write tests. |
| [`roblox-ugc-accessories`](skills/roblox-ugc-accessories/SKILL.md) | Create and publish avatar items such as hats, hair and layered clothing for the Marketplace. Use when making UGC or fixing validation errors. |
| [`roblox-webhooks`](skills/roblox-webhooks/SKILL.md) | Connect Roblox with Discord, Slack or a backend for alerts, refunds, deletion requests and game logs. Use for notifications or reacting to purchases and refunds outside the game. |

</details>
<!-- catalogue:end -->

## How reliable is it?

- The text was written against the official [Roblox Creator Docs](https://create.roblox.com/docs), and each skill links the pages it relies on.
- The Luau samples were compiled and type-checked against the Roblox API definitions. They were not all run inside Roblox Studio, so test in Studio before you publish.
- Prices, fees, limits and policies change. Check the linked page before you depend on a number.
- The two API indexes are generated from Roblox's own data. The engine version is at the top of each file.

Found a mistake? Open an issue or see [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

[MIT](LICENSE). Use it in anything, including paid games. The generated API indexes come from Roblox data under CC BY 4.0, see [NOTICE.md](NOTICE.md).

This is a community project. It is not made, sponsored or endorsed by Roblox Corporation.
