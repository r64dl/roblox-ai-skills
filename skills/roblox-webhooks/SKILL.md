---
name: roblox-webhooks
description: Connect Roblox with Discord, Slack or a backend for alerts, refunds, deletion requests and game logs. Use for notifications or reacting to purchases and refunds outside the game.
license: MIT
metadata:
  category: tools
---

# Webhooks

There are two directions, and they work differently.

## Roblox tells you (webhooks)

Set up on Creator Hub: subscription changes, deletion requests, refunds, commerce orders and experiment alarms go to Discord, Slack or your own HTTPS address.

For your own endpoint:

1. Set a secret, and verify the signature with a constant-time comparison **before** acting. Follow the header format in the docs.
2. Reject old timestamps, to stop repeats.
3. Answer with 2xx quickly and do the work afterwards.
4. The same event can arrive twice, so remember processed ids.

**Refunds**: Roblox takes back passes itself. For developer products the benefit exists only in your data, so decide on a rule: remove what remains, never go far below zero, and do not ban on a single refund.

## The game tells Discord

- Discord webhook addresses are secrets. Anyone with one can post. Never put one in a client script or a public repository.
- Discord may refuse requests from game servers and limits their rate. Sending through a small backend of your own is more reliable than public proxy sites, which can read everything you send.
- Group events and send at most a few messages per minute.
- Do not send chat, IP addresses or other personal details of players. User ids in moderation logs are enough, and they must be deleted on request too.
- Player text can contain mentions. Set `allowed_mentions` to `{ "parse": [] }`.

```js
// Backend: receives a batch from the game and forwards it
export async function forward(events) {
  const lines = events.slice(0, 20).map((event) => `• ${event.type}: ${event.userId}`);
  await fetch(process.env.DISCORD_WEBHOOK_URL, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ content: lines.join("\n").slice(0, 1900), allowed_mentions: { parse: [] } }),
  });
}
```

Protect that backend with a key, which the game reads through `HttpService:GetSecret`.

## Related skills

`roblox-open-cloud`, `roblox-http-secrets`, `roblox-privacy-rtbf`

## Official docs

- [Webhook notifications](https://create.roblox.com/docs/cloud/webhooks/webhook-notifications)
