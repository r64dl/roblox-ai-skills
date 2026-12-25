# Knock at the door: deeper design

## Visitors as data

```luau
export type Version = {
	hostile: boolean,
	greeting: string,
	answers: { [string]: string },
	visibleClue: string?,
}

export type Guest = { id: string, versions: { Version }, minDay: number }

local function pickVersion(guest: Guest, hostile: boolean, rng: Random): Version?
	local matching: { Version } = {}
	for _, version in guest.versions do
		if version.hostile == hostile then
			table.insert(matching, version)
		end
	end
	if #matching == 0 then
		return nil
	end
	return matching[rng:NextInteger(1, #matching)]
end

return { pickVersion = pickVersion }
```

Give each character a safe version and a hostile one. Players then judge the evidence, not the face. Keep all versions on the server and send one line at a time.

## Ways to check

| Check | What it shows | Cost |
| --- | --- | --- |
| Peephole | Hands, shoes, shadow | Free, limited view |
| Ask a question | A memory that is right or wrong | Uses vote time |
| Family photo | A face detail | Must remember where it is |
| Radio | News of a danger near you | Uses battery |
| Camera | What they did before knocking | One player must leave the door |

Spread the checks around the shelter so the group has to split up and report back. Testimony between players is where the fun is. Honest visitors may be nervous and hostile ones charming, but the rule for what counts as proof stays the same.

## Delayed consequences

Pay off a choice after one night, sometimes two. Signs first: food missing, a door left open, a guest awake at night. Let players act on suspicion by watching, locking a room or asking a guest to leave, with a cost if they are wrong. A refused visitor can return in a later story, which makes refusing a choice too.

## Writing a visitor

Keep the opening line short and give it one hook: a reason to be out, a claim to know someone, a small request. Then write two or three answers to likely questions. In the hostile version change a single detail that a player could have learned earlier, such as the name of a pet or which arm was in a sling. Read the lines aloud. If both versions sound the same after three runs, add a second clue that uses a different sense. Keep a note of which visitors testers trusted and why.

## Supplies and days

Daytime gives the group work: shop or scavenge against a timer, cook, repair, decorate. Each guest eats, and some help: a mechanic fixes the radio, a doctor revives. Without a benefit, refusing is always right.

## Endings

Write several: rescued with everyone, rescued alone, overrun, the guest who was never human. Show the run's choices on the ending screen, marking who was what. That reveal drives the next run more than any reward.

## Cozy variant

Let players haul and place furniture by day, raising a comfort score that eases fear at night (`roblox-placement-system`). Visitors react to the home. This gives players who dislike judging a full role.

## Progression

A journal of visitors and versions met, endings found, cosmetics for the shelter and pajamas. Harder difficulties hide clues better and add days.

## Server size and social play

One to six per shelter in a reserved server, with a lobby for parties. Use built in text chat so talk is filtered, and offer quick calls such as "open", "wait" and "look at the hands". A host kick tool helps private groups. A removed or dead player can haunt with small harmless sounds if the group allows it.

## Performance

- One shelter and a porch are cheap, so polish faces and sound.
- Swap clothing and parts on a shared rig.
- Clear furniture and guests between runs.
- Few shadow casting lights.

## Touch and gamepad

Proximity prompts for door, peephole and items. Two large vote buttons with a clear selected state. On gamepad, make both reachable with the D-pad and confirm with A.

## Accessibility

Captions for knocks and voices with a direction icon, a reduced flashing setting, no clue that depends only on color or only on sound and longer vote time in private servers.

## First three updates

1. Week 1: fix clues that testers could not see.
2. Week 3: eight visitors and one new check.
3. Week 6: a new shelter with a second entrance.

## Checklist for a designer

- [ ] The first knock comes within two minutes.
- [ ] Each hostile version leaves a findable trace.
- [ ] Opening is sometimes the right choice.
- [ ] The group can disagree and still play.
- [ ] The ending explains what happened.
