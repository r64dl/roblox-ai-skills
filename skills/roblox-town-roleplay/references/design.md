# Town roleplay: deeper design

## Data model

```luau
export type Prop = {
	id: string,
	action: "Hold" | "Eat" | "Sit" | "Toggle" | "Carry",
	pass: number?,
}

export type Outfit = { name: string, accessories: { number }, shirt: number?, pants: number? }

export type Profile = {
	version: number,
	outfits: { Outfit },
	homeStyle: string,
	furniture: { { id: string, x: number, y: number, z: number, turn: number } },
	blocked: { [string]: boolean }, -- user ids as strings
	allowCarry: boolean,
}

local Mug: Prop = { id = "Mug", action = "Eat" }

return Mug
```

## Consent for carrying and family

Family play is popular and needs care. Every action that moves or poses another player should ask first.

```luau
local pending: { [Player]: Player } = {} -- target to asker

local function ask(asker: Player, target: Player)
	if asker ~= target and target:GetAttribute("AllowCarry") == true then
		pending[target] = asker
	end
end

local function answer(target: Player, yes: boolean): Player?
	local asker = pending[target]
	pending[target] = nil
	return if yes then asker else nil
end

return { ask = ask, answer = answer, pending = pending }
```

Expire requests after a few seconds, clear them when either player leaves and let jumping always end a carry. Default the setting to off. A caregiver role never gives power to force another player.

## Safety and moderation

- Use Roblox chat so filtering applies. Filter every typed name, sign and note, per viewer.
- Never add dating, marriage or romance features, and design furniture and poses with that in mind.
- Give block, mute, report and "remove from my house" within two taps.
- Keep rooms reachable by moderators and avoid private areas that hide behavior.
- Do not ask for or show age, location, school or other personal details.
- Read `roblox-content-policy`, answer the content maturity questions and check current rules for social and roleplay features in the docs.

## Houses

Sell or unlock styles, not safety: every player gets a free home with a lock. Spawn the house model on claim to save memory, keep furniture on a grid (`roblox-placement-system`) and save it to the profile. Offer a few color themes, which players use far more than complex tools.

## Props that create stories

The best props suggest a scene: a shopping cart, a stethoscope, a birthday cake, a school bell, a tent. Ship them in sets with a place to use them. Each prop needs one clear action and a way to put it away. Limit how many one player can place.

## Jobs and town services

Keep jobs optional and costume based: cook orders, put out a small fire, deliver parcels, teach a class. A small pay or badge is enough. Services make other players the content.

## Content plan

Launch with 8 buildings, 12 house plots, 6 vehicles, 60 outfit pieces, 40 props and 3 events. Release a small seasonal set monthly. Create your own town name, shops and characters, not those of another game, cartoon or toy.

## Progression

Little is needed. Daily visits can unlock a prop or a color. Do not gate basic roleplay behind grind.

## Social play and performance

Private servers matter for friend groups, so give owners simple tools. For speed, turn on instance streaming, load interiors only when near, reuse furniture meshes, limit unanchored props, remove abandoned vehicles after a delay and cap accessories per avatar.

## Controls and accessibility

Use proximity prompts for doors and seats. Make buttons large, label icons, add captions for event announcements, and allow players to lower music and hide others' effects.

## First three updates

1. Safety and bug fixes from reports.
2. A new place with its own prop set and job.
3. A home makeover system with more themes.

## Checklist

- [ ] A newcomer finds something to do without instructions.
- [ ] Nobody can be trapped, carried or followed into a home against their will.
- [ ] All typed text is filtered for each viewer.
- [ ] Leaving frees houses and vehicles.

## Events that invite without forcing

A good town event is something players can walk past. A parade moves down the main street, snow falls and a stall sells warm drinks, the school holds a talent show on an open stage, or the fire alarm rings at the bakery and anyone with the helmet can respond. Announce it with a short banner and a marker, never a teleport, and end it on its own. Events give shy players a reason to stand near others and something to talk about. Rotate seasonal decorations on a calendar you control from configuration, so an update is not needed to take the lights down (`roblox-configs-experiments`).

## Testing with real stories

Before launch, ask a few players to act out a morning: wake, eat, drive to school, visit the doctor, come home. Note every point where a prop is missing, a door is stuck or a menu takes more than two taps. Then ask one tester to try to be a nuisance for ten minutes and fix whatever worked.
