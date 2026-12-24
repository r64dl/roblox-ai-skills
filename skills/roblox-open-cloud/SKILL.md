---
name: roblox-open-cloud
description: Use Open Cloud web APIs and API keys to publish places, edit data stores, upload assets and message servers from outside Roblox. Use for backends, dashboards, bots or CI.
license: MIT
metadata:
  category: tools
---

# Open cloud

## Keys

Create one on Creator Hub under API Keys. One key per job, limited to one game and the exact operations, with an IP limit and an end date where possible. Keep it in an environment variable or a secret store. Anyone with a data store key can erase your players' progress.

Use OAuth 2.0 instead when other people sign in to your app.

## Examples

```bash
# Send a message to every running server
curl -X POST "https://apis.roblox.com/cloud/v2/universes/$UNIVERSE_ID:publishMessage" \
  -H "x-api-key: $ROBLOX_API_KEY" -H "Content-Type: application/json" \
  -d '{"topic":"Announcements","message":"{\"key\":\"Restart\",\"value\":60}"}'

# Read one data store entry
curl "https://apis.roblox.com/cloud/v2/universes/$UNIVERSE_ID/data-stores/PlayerData/entries/User_123" \
  -H "x-api-key: $ROBLOX_API_KEY"
```

`UNIVERSE_ID` is the game's id, not the place id in the page address. Both are shown on Creator Hub.

```js
// Node 18 or later, with retry on rate limits
async function roblox(path, options = {}, attempts = 5) {
  for (let attempt = 1; ; attempt++) {
    const response = await fetch(`https://apis.roblox.com/cloud/v2/${path}`, {
      ...options,
      headers: { "x-api-key": process.env.ROBLOX_API_KEY, "content-type": "application/json" },
    });
    if (response.ok) {
      const text = await response.text();
      return text ? JSON.parse(text) : null; // some calls answer with an empty body
    }
    const retryable = response.status === 429 || response.status >= 500;
    if (!retryable || attempt >= attempts) throw new Error(`${response.status}: ${await response.text()}`);
    const wait = Number(response.headers.get("retry-after")) || 2 ** attempt;
    await new Promise((resolve) => setTimeout(resolve, wait * 1000));
  }
}
```

## Good uses

Publishing from CI, support tools that inspect or restore a save, uploading many images, live announcements, exporting leaderboards.

## Care

- Data store traffic from Open Cloud shares its budget with running servers. Go slowly.
- Do not edit the save of a player who is online. Their server will overwrite it, or you will overwrite theirs. Send a message to the server instead.
- For bulk edits: dry run first, keep a backup, then a batch of ten, then all.
- Some operations finish later and return an operation to poll.
- Look for the current endpoint in the reference. Older `v1` paths still appear in tutorials.

## Related skills

`roblox-webhooks`, `roblox-http-secrets`, `roblox-datastores`, `roblox-rojo-toolchain`

## Official docs

- [Cloud API reference](https://create.roblox.com/docs/cloud)
- [Manage API keys](https://create.roblox.com/docs/cloud/auth/api-keys)
- [Rate limits](https://create.roblox.com/docs/cloud/reference/rate-limits)
- [Messaging usage guide](https://create.roblox.com/docs/cloud/guides/usage-messaging)
- [Usage guide for place publishing](https://create.roblox.com/docs/cloud/guides/usage-place-publishing)
