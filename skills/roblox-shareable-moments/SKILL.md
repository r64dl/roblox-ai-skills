---
name: roblox-shareable-moments
description: Design moments, photo spots, invites and challenges that players want to share, so the game spreads by itself. Use to grow by word of mouth, add screenshots or improve invites.
license: MIT
metadata:
  category: marketing
---

# Shareable moments

People share to say something about **themselves**: I am funny, I am skilled, I found it first, look at us. Build moments that let them.

## Kinds of moments

| Feeling | Design |
| --- | --- |
| Pride | Rare finish, big number, a trophy others can see |
| Laughter | Physics, silly emotes, unfair traps that hurt nobody |
| Identity | A home, outfit or pet that looks different for everyone |
| Together | Actions that need two or more, group photo, shared build |
| Discovery | A secret with an unclear hint |
| Rivalry | "Beat my time" with a real time in it |

One strong moment in the first session is worth ten later.

## Make it easy to show

- Pause 1 to 2 seconds at the peak, with a good camera and light.
- Remove the interface while it happens.
- A place with a view, a pose spot, and the name of the game somewhere in the scene, such as on a sign.
- Results that read in one glance: name, number, picture.

## Offer a picture

Take it at the best moment, and ask afterwards. Never cover play, and never require sharing.

```luau
--!strict
-- LocalScript: call takePhoto at the peak, and offerShare from a button later
local CaptureService = game:GetService("CaptureService")

local latest: Content?

local function takePhoto(onReady: () -> ())
	CaptureService:CaptureScreenshot(function(contentId: string)
		latest = Content.fromUri(contentId)
		onReady() -- show a small "Share photo" button now
	end)
end

local function offerShare(moment: string)
	if not latest then
		return
	end
	-- friends who join through the picture arrive with this text as LaunchData
	CaptureService:PromptShareCapture(latest, `photo_{moment}`, function()
		print("Share sheet accepted")
	end, function()
		print("Share declined")
	end)
end

return { takePhoto = takePhoto, offerShare = offerShare }
```

Use the launch data to bring the friend to the same place and to count joins (`roblox-marketing-measurement`).

## Invites

- Ask when a friend makes things better **now**: a two-person door, a team that is one short, a boss that was nearly beaten.
- Say what both get. Reward the inviter and the friend after the friend finishes the first goal, with a limit per week, so that fake accounts are not worth it.
- Put the friend beside the inviter, and give them something to do together at once.
- One prompt per session. No reward for sending many invites.

## Challenges

Good ones have a rule in one sentence, a result in under a minute, and a way to look good even when losing. Name it, give it a place in the game, and post the first try yourself.

## Is it spreading?

**Invites per player × share of friends who join = new players per player.** 0.2 is already helpful: 100 new players bring 20 more, then 4 more. Improve the smaller of the two numbers first.

## Do not

Block progress until someone shares, promise prizes for likes or follows, copy private information into a picture, or show another player's name without a reason. Children should never feel pushed to bring friends or to use outside apps.

## Related skills

`roblox-social-features`, `roblox-short-videos`, `roblox-marketing-measurement`, `roblox-game-design`

## Official docs

- [Player invite prompts](https://create.roblox.com/docs/production/promotion/invite-prompts)
- [Friend referral system](https://create.roblox.com/docs/production/promotion/referral-system)
- [CaptureService](https://create.roblox.com/docs/reference/engine/classes/CaptureService)
