---
name: roblox-ads-manager
description: Set up, test and judge Roblox ad campaigns with the right goal, budget, audience and thumbnails. Use before spending Robux or money on ads, or when ads bring players who leave.
license: MIT
metadata:
  category: marketing
---

# Ads manager

Ads show as sponsored tiles on Home and in Search. They buy a **chance**. The game must keep the player.

Know this first: play from people who came through ads is left out of the signals that rank you in recommendations. Ads can help you to be noticed sooner, but they do not raise your ranking directly.

## Basics, as documented

- You need to be 13 or older with a verified email. Paying by card needs 18 or older.
- Robux can be converted to ad credit, and **never back**.
- Each ad is reviewed, usually within a day. Plan two days before a launch.
- You cannot change goal, audience, budget type or payment method after publishing.

## Choose the goal

| You want | Goal |
| --- | --- |
| As many plays as possible, or a thumbnail test | All plays |
| Useful feedback on a new game or update | Only longer plays (beta). Fewer players and a higher price per play |
| Spending players for a game with a proven economy | Earnings |
| To meet the audience requirement for younger players | Roblox Kids and Select. It stops when reached |

## Choose the audience

Start with everyone. Narrow targeting (new, recent, lapsed, genre, gender) only reaches people who are eligible for personalized ads, so it cuts your reach a lot. Recent and lapsed audiences also need 10,000 and 20,000 such players. Restrict device only if the game is truly bad on some.

## A first test

1. Write what you want to learn: "Which of 4 thumbnails gets people to play?"
2. Make 4 to 6 **different ideas**, not 4 colors of one idea: character, action, world, friends.
3. Small daily budget, 4 to 7 days that include a weekend.
4. Change nothing in the game during the test.
5. Do not judge on day one. Plays can take up to 48 hours to appear.
6. Turn off the weakest half. Replace it with variations of the best.

## Judge it

| Number | Meaning |
| --- | --- |
| Click-through rate | Thumbnail and name |
| Cost per play | Price of one try |
| Average session of ad players | Did the picture tell the truth? |
| Day 1 and day 7 retention | In Creator Analytics, for all players together. Compare with the week before |
| Earnings compared with cost | Only after 2 to 4 weeks, since spending comes late |

**Cost per kept player** = cost ÷ (plays × day 1 retention). Two campaigns with the same cost per play can differ by three times here.

```luau
--!strict
type Campaign = { name: string, cost: number, plays: number, day1: number }

local function costPerKept(campaign: Campaign): number
	local kept = campaign.plays * campaign.day1
	return if kept > 0 then campaign.cost / kept else math.huge
end

local campaigns: { Campaign } = {
	{ name = "Character", cost = 100, plays = 2000, day1 = 0.05 },
	{ name = "Gameplay", cost = 100, plays = 1400, day1 = 0.12 },
}
table.sort(campaigns, function(a, b)
	return costPerKept(a) < costPerKept(b)
end)
for _, campaign in campaigns do
	print(`{campaign.name}: {string.format("%.2f", costPerKept(campaign))} per kept player`)
end
```

Here the picture with fewer clicks wins clearly.

## Stop rules

Set them before you start: a maximum total, and "stop if the average session is under 3 minutes after 500 plays". Losing money slowly is the usual mistake.

## Land them well

Send ad players to the place the picture shows, using the start place and launch data in the advanced options. A small cosmetic welcome gift is fine. Launch data can be seen and shared, so never attach anything valuable to it.

## When ads make sense

- Testing a new game with strangers
- The first days of a large update
- Bringing back lapsed players for a real reason
- A steady small budget, when earnings per ad player are higher than the cost

They do not make sense to rescue a game that people leave.

## Related skills

`roblox-discovery`, `roblox-icons-thumbnails`, `roblox-marketing-measurement`, `roblox-ad-rules`

## Official docs

- [Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager)
- [Advertising for creators](https://create.roblox.com/docs/production/promotion/advertise)
- [Discovery](https://create.roblox.com/docs/discovery)
