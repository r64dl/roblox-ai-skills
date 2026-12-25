# Word chains and spelling: deeper design

## Word lists

Use a list whose license allows your use, then clean it: remove slurs, sexual words, names of people and abbreviations. Split very large lists into modules by first letter so each stays manageable.

```luau
export type Lexicon = { has: { [string]: boolean }, startsWith: { [string]: number } }

local function build(list: { string }): Lexicon
	local lexicon: Lexicon = { has = {}, startsWith = {} }
	for _, word in list do
		if not lexicon.has[word] then
			lexicon.has[word] = true
			local first = string.sub(word, 1, 1)
			lexicon.startsWith[first] = (lexicon.startsWith[first] or 0) + 1
		end
	end
	return lexicon
end

return build
```

`startsWith` tells you which endings are traps. When fewer than twenty words remain for a letter, pick a new letter instead.

## Letter bomb variant

Choose a two or three letter fragment and require the word to contain it. Precompute how many words hold each fragment and only use common ones early, rarer ones later. Use a plain find, so typed symbols are not treated as patterns.

```luau
local function contains(word: string, fragment: string): boolean
	return string.find(word, fragment, 1, true) ~= nil
end

return contains
```

The fuse should not reset to full on every pass. Keep a little time from the previous turn so tension grows.

## Turn feel

Show what the active player types only after it is submitted, so half-typed text is never broadcast. Give an immediate private reason for a rejection and keep the box focused so a second try takes no extra taps. The clock keeps running during rejections. In the last three seconds, speed up the ticking and shake the fuse, not the text box.

When a player is out, keep them at the table as a spectator with a hidden practice box, where they can see how many words they could have found. That teaches without spoiling the live turn.

## Spelling bee

Play recorded or generated audio that you have rights to, offer a repeat button and a meaning hint, and never put the answer in anything the client can read before answering. Provide a picture mode for players without sound, or the game shuts them out.

## Choosing a fair prompt

At match start, pick an opening letter with a large word count. During long matches, track how many unused words remain for the required letter and switch when it runs low, saying so on screen. For fragments, keep a table of fragment to word count built once at server start, then sample from a band: broad fragments in round one, narrower ones later. Never pick a fragment that could read as something rude on its own, and keep a hand-reviewed block list for them.

## Daily puzzle

One word per day, the same for everyone, chosen by the date on the server. Compare letters on the server and send back only the color pattern. Mark colors with shapes too. Make your own look and name.

## Other languages

Chains differ by writing system. Some join by syllable, some have letters that never start words, and accents matter in some and not others. Build each language with a fluent speaker, and match players by language, not only by region. Count characters with `utf8.len`, not `#`.

## Cheating

Scripts can type perfect words instantly. In ranked play, note impossibly fast and regular answers, avoid rewards that are worth farming and let friends play private tables where it does not matter.

## Lives and rejoining

For two or more lives, keep a count per seated player on the server, subtract one on a timeout and remove the player only at zero. Do not restore lives to someone who leaves the seat and sits again during a match; they join the next one.

## Progression

Longest word, total words, win streak, a collection of rare words used, titles and table cosmetics. A lifetime word book gives solo players a goal.

## Server size and social play

Several tables in one room with 16 to 30 players. Watching is half the fun, so let people stand by a table. Keep the word bubbles readable from a few steps away.

## Performance

- Keep the dictionary on the server only.
- Send turn changes, not the whole match.
- One match table per physical table, each with its own serial number.

## Touch, gamepad and access

Use the system keyboard through a TextBox and keep the letter and clock above it. Offer an on-screen letter picker for gamepad. Add a casual room with longer clocks, large text and a setting to reduce shaking.

## First three updates

1. Add missed words from rejection logs and remove bad ones.
2. Letter bomb tables.
3. Daily puzzle and ranked seasons.

## Checklist

- [ ] Every displayed word passed filtering.
- [ ] No used word can be repeated.
- [ ] A leaver never freezes a table.
- [ ] Each language was checked by a speaker.
- [ ] Rejection feels clear: wrong letter, unknown or already used.
