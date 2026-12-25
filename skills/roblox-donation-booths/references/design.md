# Donation booths: deeper design

## Booth data

```luau
export type BoothLook = { theme: string, colorIndex: number, props: { string } }

export type BoothState = {
	ownerId: number?,
	signText: string,
	look: BoothLook,
	claimedAt: number,
	lastSeenNear: number,
}
```

Save the look and the raw sign per player, and apply them when they claim any stand. Filter the sign again every session before showing it, since filtering results depend on who reads and can change over time.

## Claiming and releasing

Use a proximity prompt on an empty booth. The server allows one booth per player. Release it when the owner leaves, and also when they stay far away for several minutes, with a warning first.

## Filtered signs

```luau
local TextService = game:GetService("TextService")

local function publicText(raw: string, authorId: number): string?
	if #raw == 0 or #raw > 240 then
		return nil
	end
	local ok, text = pcall(function()
		local result = TextService:FilterStringAsync(raw, authorId)
		return result:GetNonChatStringForBroadcastAsync()
	end)
	return if ok then text else nil
end

return publicText
```

The byte limit guards the server. Show a friendlier character counter on the client. If the call fails, leave the old sign in place.

## Other ways to give

Passes and developer products are the older route: your game sells its own thank you items, such as a firework that names the sender. A product purchase pays your game, not another player, so say that plainly on the button. Selling a different creator's pass inside your game depends on current platform settings and rules. Check the docs before relying on it, and never present a purchase as something it is not.

## A second mechanic: reasons to visit

| Feature | Visitor gets | Owner gets |
| --- | --- | --- |
| Art easel | A drawing to look at | A reason to chat |
| Stage turns | A short show | Attention in order |
| Question jar | A fun prompt | Conversation |
| Booth tour badge | A goal to visit many | More visitors, even quiet ones |

The tour badge matters most. It sends people to booths that are not already popular.

## Boards

Show two boards, raised and given, for the server and for the week (`roblox-leaderboards`). Let players hide their name. A giver board encourages spending, so keep it modest and add boards for other things, such as most booths visited or best decorated by vote.

## Economy of decoration

Visiting, hosting and time playing can earn tokens for booth paint and props. Keep tokens fully separate from Robux: never sold for Robux by other players, never exchangeable.

## Safety rules to publish in game

- No asking for passwords, codes or contact details.
- No promises of giving back, doubling or raffles.
- No pressure on younger players. A giver can always close the panel.
- Report button on every booth, hide button for the viewer, moderator removal of signs.

Roblox prompts handle consent and limits. Do not copy their look in your own interface.

## The thank you moment

This is the best part of the game, so build it well. When a receipt is processed, play a short effect at the booth: a banner with the names, a sound that only nearby players hear and an emote both can choose to join. Scale the effect in a few steps, not without limit, so one large gift does not take over the server. Let both people switch off name display. Never announce in a way that shames small amounts, and never show what someone has not given.

## The first five minutes

A new player usually arrives with nothing to give and nothing to show. Hand them a booth at once, offer three ready-made sign lines from your list, and point to something free to do: decorate, visit five booths, join a stage turn. If all stands are taken, show a fair queue with a visible position and release idle booths first. A game where newcomers only watch others receive will not keep them.

## What not to build

- A queue you can pay to skip that pushes free players back for long periods.
- Random rewards bought with Robux attached to giving.
- Ranks that unlock chat or movement only for big givers.
- Offline donation pleas sent as notifications.

## Server and performance

Keep booth decorations from a fixed set of low-part props. Text on surfaces is cheap, moving particles on thirty booths are not. Turn thank you effects down for players who ask.

## Controls and accessibility

Large prompt buttons, a gamepad path through the amount panel, readable sign fonts with strong contrast, and captions for performance audio where you script it. Confirm amounts with a second clear screen before the platform prompt.

## First three updates

1. Better booth claiming, sign fonts and report flow.
2. Decorations and a visit badge.
3. Weekly showcase for art or music chosen by rotation.

## Checklist

- [ ] Totals change only from receipts, once each.
- [ ] Every sign is filtered.
- [ ] Free players can claim a booth.
- [ ] Nothing promises free Robux or returns.
- [ ] Current platform rules have been checked this month.
