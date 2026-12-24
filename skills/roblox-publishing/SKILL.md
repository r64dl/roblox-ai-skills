---
name: roblox-publishing
description: Take a game from Studio to public with settings, access, requirements, updates and rollback. Use when releasing, updating, or when a game shows as private or unavailable.
license: MIT
metadata:
  category: publishing
---

# Publishing

Requirements here change often, especially those on age checks. Read the linked pages for the current state.

## First release

1. **File, Publish** in Studio. Fill in name, description, genre and devices.
2. Answer the content questionnaire honestly.
3. Complete the account checks for the audience you want. As documented: an age check for 16+, and more verification and requirements for Roblox Kids (5 to 8) and Roblox Select (9 to 15).
4. Upload icon and thumbnails.
5. In the audience settings on Creator Hub, open access to the public. A published game is still private until you do this.

**Save** is not **Publish**. Saving keeps the work, and publishing makes it playable.

## Settings to check

- Server size. Fewer players for combat, more for social games.
- Devices: untick only what truly does not work.
- Allow HTTP requests: only if you use them.
- Studio access to API services: only for the test game.
- Third-party teleports and sales: off unless needed.
- Private servers: free ones help growth.

## Updating a live game

1. Test in a separate copy with its own data.
2. Publish at a quiet hour, never just before you sleep.
3. Old servers keep running the old version. Restart them from Creator Hub when the update must be everywhere. "Migrate to latest update" moves players gently.
4. Watch errors, players online and purchases for 30 to 60 minutes.
5. Something broken? Restore the earlier version in Version History, publish it, and restart servers.

Old and new servers run side by side for a while. A new data format must not break when a player goes back to an old server.

## Description

First sentence: what you do. Then features, controls and how to contact you. No keyword lists and no "FREE ROBUX".

## Related skills

`roblox-content-policy`, `roblox-icons-thumbnails`, `roblox-testing`, `roblox-live-ops`, `roblox-launch-campaign`

## Official docs

- [Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places)
- [Roblox Kids and Select](https://create.roblox.com/docs/production/publishing/kids-and-select)
- [Account verification](https://create.roblox.com/docs/production/publishing/account-verification)
- [Release game updates](https://create.roblox.com/docs/projects/update-games)
- [Version History](https://create.roblox.com/docs/projects/version-history)
