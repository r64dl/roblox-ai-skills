# Troll towers: deeper design

## Config

Keep the social limits in one place so you can tune them after watching real servers.

```luau
export type TrollConfig = {
	reach: number,
	holdLimit: number,
	tapsToEscape: number,
	immunity: number,
	cooldown: number,
	throwSpeed: number,
	sameTargetDelay: number,
}

local CONFIG: TrollConfig = {
	reach = 7,
	holdLimit = 6,
	tapsToEscape = 8,
	immunity = 8,
	cooldown = 5,
	throwSpeed = 45,
	sameTargetDelay = 45,
}

return CONFIG
```

## Repeat protection

Immunity alone does not stop a player waiting beside you. Remember who grabbed whom and refuse the same pair for longer.

```luau
local recent: { [string]: number } = {}

local function canTarget(carrier: Player, victim: Player, now: number, delaySeconds: number): boolean
	local key = `{carrier.UserId}:{victim.UserId}`
	if now < (recent[key] or 0) then
		return false
	end
	recent[key] = now + delaySeconds
	return true
end

return canTarget
```

Call it only after every other check passes, so a failed attempt does not start the delay. Clear old keys from time to time.

## Traps as a second mechanic

| Trap | Tell | Counter |
| --- | --- | --- |
| Spring pad another player arms | Raised, blinking | Jump over or wait |
| Banana patch | Visible peel | Walk around |
| Door that closes for 3 s | Sound first | Time it |
| Wind gust button | Flags move before | Stop behind cover |

The server arms traps, applies cooldowns per button and excludes safe floors. Each trap needs a tell long enough for a player with a slow connection.

## Level design

Give a bypass around the best ambush spots: a harder side route. Avoid narrow single jumps right after safe floors, where players camp. Make falls land on a lower ledge often enough that one toss costs seconds to a minute, and let a full drop happen only from the risky routes. Fake platforms work once; mark them subtly so a returning player can learn them.

## Gear balance

Every tool needs a wind-up, a cooldown, a range and a clear look in the hand. Tools push or slow, they do not kill. Disable all tools in safe zones and for peaceful players.

## Making falling fun

The reaction to a toss decides whether someone stays. Let the victim see where they will land, play a light cartoon sound and give a short speed boost or a shortcut ladder after several falls close together. A victim can tap a single Rematch marker that shows where the thrower is, but it should not teleport them there. Show a friendly counter such as times escaped rather than times thrown.

New players need a calm start. Make the first floor a safe practice area with a dummy that can be picked up, so they learn grab, drop and escape before meeting a person. Keep peaceful mode on for a first visit and offer to switch it off at the first safe floor, explaining in one line what changes.

## Testing with a crowd

Two testers will not find the problems. Run a session with ten or more, ask who felt picked on and where, then check those spots. Record how long players stay after their first and third grab. If people leave right after being grabbed, lengthen immunity or widen that path before adding any new tool.

## Safety beyond code

Some players use grabs to follow and pester one person. Give a block option that the grab checks: refuse grabs between players who have blocked each other. Show how to report. Add a vote or moderator removal only with server checks and protection against groups misusing it. Keep carry poses neutral, held overhead like a parcel.

## Progression

Coins for height reached and for finishing, carry styles, trails and titles. Count escapes as a stat with a badge, so being targeted earns something. Do not reward the number of players thrown; it encourages piling on.

## Server, performance and controls

Carried characters add physics work, so cap simultaneous holds if low-end phones struggle. On touch, the grab button appears when someone is in reach, and Escape fills a large central area. On gamepad, one face button grabs and throws and the same button taps free. Offer a hold-to-escape option for players who cannot tap quickly, with the same total time, and avoid screen shake by default.

## First three updates

1. Tune escape and immunity from reports and recordings.
2. A new floor theme with one trap type.
3. Cosmetics and a peaceful climbing leaderboard.

## Checklist

- [ ] Every hold ends by itself.
- [ ] Peaceful mode and safe floors work.
- [ ] Release restores movement and ownership.
- [ ] No paid power blocks escaping.
- [ ] Animations suit all ages.
