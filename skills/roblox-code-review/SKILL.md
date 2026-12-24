---
name: roblox-code-review
description: Review Roblox code for exploits, data loss, leaks, lag and deprecated APIs, with severity levels. Use when asked to review, audit or clean up Luau code, or before merging.
license: MIT
metadata:
  category: tools
---

# Code review

Review in this order. Report findings with file, line, what a player would experience, and the fix.

## 1. Critical: exploits and lost data

- Remote handlers that trust price, damage, target, amount or position from the client
- `loadstring`, or `require` of an asset ID you do not own (a common backdoor)
- Free-model scripts using `getfenv`, reversed strings, or HTTP calls you cannot explain
- `SetAsync` after a failed load, which overwrites a real save with defaults
- `ProcessReceipt` returning `PurchaseGranted` before the grant is saved, or despite an error
- Yields between checking a balance and deducting it

## 2. High: breaks for real players

- `Async` calls without `pcall`
- `InvokeClient`
- Client code indexing `workspace.X.Y` directly while streaming is on
- State tables keyed by player that are never cleared on `PlayerRemoving`
- Connections made inside handlers that run repeatedly

## 3. Medium: slow or fragile

- Work every frame that could follow an event
- `GetDescendants` or `GetTagged` inside a loop
- One script copied into many models instead of a tag

## 4. Low: modernize

| Old | Current |
| --- | --- |
| `wait`, `spawn`, `delay` | `task.wait`, `task.spawn`, `task.delay` |
| `BodyVelocity`, `BodyGyro`, `BodyPosition` | `LinearVelocity`, `AlignOrientation`, `AlignPosition` |
| `FindPartOnRay` | `workspace:Raycast` |
| `Model:SetPrimaryPartCFrame` | `Model:PivotTo` |
| `Humanoid:LoadAnimation` | `Animator:LoadAnimation` |
| `game.Players` | `game:GetService("Players")` |
| `Instance.new("Part", parent)` | Set `Parent` last |
| Legacy `Chat` service | `TextChatService` |
| `MarketplaceService:GetProductInfo` | `GetProductInfoAsync` |
| `BadgeService:AwardBadge` | `AwardBadgeAsync` |

Confirm a suspected problem by following the code before you report it. Separate what you verified from what you suspect.

## Related skills

`roblox-secure-remotes`, `roblox-memory-leaks`, `roblox-player-data`

## Official docs

- [Security and cheat mitigation tactics](https://create.roblox.com/docs/scripting/security/security-tactics)
- [Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
