---
name: roblox-open-cloud-api
description: Look up Roblox Open Cloud web endpoints with their paths, parameters, scopes and request shapes. Use when calling Roblox from a website, bot, script or CI job.
license: MIT
metadata:
  category: tools
---

# Open cloud api

An offline index of the Roblox web API that accepts API keys or OAuth 2.0. See `roblox-open-cloud` for keys, safety and working code.

## Look something up

Start at `references/index.md`, which lists one file per feature. Search instead of reading whole files:

```bash
grep -rn -i "messag" references/ --include=*.md | head
grep -n -A12 "POST /cloud/v2/universes" references/*.md
grep -n "^- \*\*DataStoreEntry\*\*" references/schemas-*.md
```

## Read the entries correctly

- The base URL is `https://apis.roblox.com` unless the entry shows a full URL.
- **scopes** are the permissions to tick when creating the API key. Add only those you need.
- `?` marks an optional field.
- **stability** below stable means it can change without much notice.
- **callable from HttpService** means a game server can call it with a key kept in the secrets store.
- Endpoints that only accept a browser cookie are left out on purpose. A `.ROBLOSECURITY` cookie gives full control of an account, so never ask for one, store one or build on one.
- Rate limits are on the docs page of each endpoint. On HTTP 429, wait and retry with growing delays.

## Related skills

`roblox-open-cloud`, `roblox-webhooks`

## Official docs

- [Cloud API reference](https://create.roblox.com/docs/cloud)
