---
name: roblox-dialogue
description: Build NPC conversations with branching choices, conditions, typewriter text and quest hooks. Use for story games, shopkeepers or tutorials.
license: MIT
metadata:
  category: systems
---

# Dialogue

Write conversations as data, so writers can edit them without touching code.

```luau
--!strict
type Choice = { text: string, next: string?, action: string?, condition: string? }
type Node = { speaker: string, text: string, choices: { Choice }?, next: string? }
export type Conversation = { start: string, nodes: { [string]: Node } }

local Blacksmith: Conversation = {
	start = "hello",
	nodes = {
		hello = {
			speaker = "Mara",
			text = "Careful, the forge is <b>hot</b>. What do you need?",
			choices = {
				{ text = "Show me your swords", action = "OpenShop" },
				{ text = "Any work for me?", next = "job", condition = "NoActiveQuest" },
				{ text = "Goodbye" },
			},
		},
		job = { speaker = "Mara", text = "Bring me 5 iron ore.", choices = { { text = "I'll do it", action = "AcceptQuest" } } },
	},
}

local function typewrite(label: TextLabel, text: string, isSkipped: () -> boolean)
	label.RichText = true
	label.Text = text
	label.MaxVisibleGraphemes = 0 -- keeps rich text and line wrapping correct
	local length = utf8.len(label.ContentText) or #label.ContentText
	for count = 1, length do
		if isSkipped() then
			break
		end
		label.MaxVisibleGraphemes = count
		task.wait(1 / 45)
	end
	label.MaxVisibleGraphemes = -1
end

return { Blacksmith = Blacksmith, typewrite = typewrite }
```

## Server part

The client shows text. When a choice has an action, it sends the NPC, node and choice index. The server checks that the player is near the NPC, that the choice exists and that its condition is met, and then runs the action. Never let the client name a reward.

## Writing

- At most two short sentences per box. Players skim.
- First tap completes the text, second tap continues. Always allow closing.
- Give each NPC one trait and one want.
- Do not lock the player in place for ordinary chat. Close it when they walk away.
- Write whole sentences with named slots for translation, rather than joining fragments.

## Related skills

`roblox-quests`, `roblox-cutscenes`, `roblox-localization`

## Official docs

- [Rich text markup](https://create.roblox.com/docs/ui/rich-text)
- [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts)
