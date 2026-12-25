# Avatar catalog: deeper design

## Outfit data

Save ids, never instances. A version field lets you add slots later.

```luau
export type Outfit = {
	version: number,
	name: string,
	singles: { [string]: number },
	accessories: { [string]: string },
	colors: { [string]: { number } },
	scales: { [string]: number },
}
```

Name outfits from a fixed list or filter typed names for every viewer.

## Search on the client

```luau
local AvatarEditorService = game:GetService("AvatarEditorService")

local function search(keyword: string): { any }
	local params = CatalogSearchParams.new()
	params.SearchKeyword = keyword
	local ok, pages = pcall(function()
		return AvatarEditorService:SearchCatalogAsync(params)
	end)
	if not ok then
		return {}
	end
	return pages:GetCurrentPage()
end

return search
```

Wait about half a second after typing stops before searching, cache pages by query, and show placeholders while thumbnails load. Show a retry button when a search fails instead of an empty grid that looks like no results.

Reading a player's inventory or saving an outfit to their account needs the official permission or save prompts. Ask only when the player taps a button that needs it, and keep working if they decline.

## Second mechanic: copy a look

With the owner's permission toggle on, a viewer taps a player and sees their outfit as a list of items, then applies it. The server reads the target's applied description and applies it to the requester, so the client sends only the target player. Credit the original in the panel. Players who turned copying off show a closed hanger.

## Theme rounds

| Stage | Length | Server does |
| --- | --- | --- |
| Theme reveal | 10 s | Picks from your list |
| Dressing | 4 to 5 min | Accepts try ons |
| Showcase | 10 s each | Moves one player to the stage |
| Voting | With showcase | One score per viewer, none for self |
| Results | 15 s | Shows top three kindly |

Use votes averaged over viewers, hide running scores and never show a lowest rank.

## Gallery safety

Outfit combinations can be inappropriate even from approved items. Offer report on every gallery entry, remove fast, deny list problem ids, and set limits on scales so bodies cannot be distorted. Review your content maturity answers.

## Progression and return

Daily theme with a slot or pose reward, a lookbook of saved outfits, collections you curate each week and badges for trying different styles. Do not reward spending Robux with contest points.

## Try on feel

Show a highlight on the tapped tile at once, before the server answers, and remove it if the request fails. Queue only the latest tap when several arrive during a slow load. Keep the camera still while the outfit changes, and play a short idle pose afterwards so the player can judge the look in motion. Offer quick views: full body, head and back. A comparison button that flips between the last two looks helps players decide without rebuilding.

## Keeping outfits safe

Before the first change, store the applied description the player joined with and use it for Reset and for leaving the editor in games where outfits are temporary. After death, reapply the current outfit on the new character, or players lose their work. If the game continues into another mode, say clearly whether the look carries over. Never save to a player's Roblox account without the official prompt and their yes.

## Curating

A short row of picks that you change weekly helps players who do not know what to search. Label them by style, not by body or gender, and include free and cheap items in every row so nobody feels shut out.

## Performance

Thirty layered avatars are heavy. Limit layered items, pause distant preview animations, reuse one viewport for previews and release thumbnail images you no longer show. Test memory after ten minutes of browsing.

## Controls and accessibility

Touch: large tiles, drag to rotate, pinch to zoom. Gamepad: bumpers change category, a button toggles the item, another undoes. Label colors by name, keep text contrast high and allow a plain background behind the avatar.

## What to watch

Track time to first try on, try ons per session, outfits saved and how many searches return nothing. Empty searches tell you which filters or curated rows are missing. A long load before the first try on usually explains early exits better than anything else.

## First three updates

1. Faster search, filters and undo fixes.
2. Outfit sharing with consent and more poses.
3. Weekly themes with a winners wall.

## Checklist

- [ ] Original avatar always restorable.
- [ ] Server validates every id.
- [ ] Prompts appear only from a clear purchase button.
- [ ] Copying a look respects the owner's toggle.
- [ ] Report exists on anything public.
