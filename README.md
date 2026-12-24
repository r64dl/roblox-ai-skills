# Roblox AI Skills

A free vault of skills that teach AI assistants how to make Roblox games: scripting, building, UI, combat, saving data, monetization, marketing and everything between.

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
./install.sh claude systems ui # only these categories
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

In Studio, open **Assistant > ... > Assistant Settings > Skills > Add**, then paste in the name, description and text of any `SKILL.md`. Studio skills are a single file, so `roblox-engine-api` and `roblox-open-cloud-api`, which need their reference files, do not fit there.

## Use

Ask for what you want in plain words. The right skills load on their own.

- "Make a round system with a lobby, map voting and a winner screen."
- "My players lose their data when they leave. Find out why."
- "Check my remotes for exploits."
- "Add a daily reward with a seven-day streak."
- "Build a low-poly floating island that looks professional."
- "Make a portal effect that looks epic and still runs on phones."
- "Plan my launch and write ten short video ideas for my game."

New to Roblox? Ask your assistant to start with `roblox-start-here`.

**Tip:** every installed description takes a little of your assistant's attention. If you only make one kind of game, install the categories you need rather than all of them.

## Skills

<!-- catalogue:start -->
**147 skills** in 18 categories.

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
<summary><b>Genres</b> (6): Full recipes for obbies, tycoons, simulators, horror and more</summary>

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
<summary><b>Game design</b> (3): Core loops, onboarding, economy and accessibility</summary>

| Skill | What it does |
| --- | --- |
| [`roblox-game-design`](skills/roblox-game-design/SKILL.md) | Turn an idea into a focused, buildable Roblox game with a core loop, scope, hook and prototype plan. Use for brainstorming, planning, or when a game is not fun. |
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
