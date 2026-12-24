---
name: roblox-ai-npcs
description: Add AI-driven talking NPCs, speech and generated 3D content with Roblox's built-in generation services. Use for chatting NPCs, text-to-speech, or in-game object generation.
license: MIT
metadata:
  category: systems
---

# Ai npcs

`TextGenerator` runs a language model on Roblox's side, without an outside key. Availability can depend on the player's age and region.

```luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TextChatService = game:GetService("TextChatService")
local ask = ReplicatedStorage.Remotes.AskNpc :: RemoteEvent
local npcHead = workspace:WaitForChild("Beaver"):WaitForChild("Head") :: BasePart

local generator = Instance.new("TextGenerator")
generator.SystemPrompt = [[You are Bram, a grumpy beaver who guards the river bridge.
Answer in at most two short sentences. Only talk about the river, the bridge and the forest.
You cannot give items, money or quests, and you never claim that you did.]]
generator.Temperature = 0.7

local busy: { [Player]: boolean } = {}
ask.OnServerEvent:Connect(function(player, question: unknown)
	if typeof(question) ~= "string" or #question == 0 or #question > 200 or busy[player] then
		return
	end
	busy[player] = true
	local ok, response = pcall(function()
		return generator:GenerateTextAsync({ UserPrompt = question, MaxTokens = 80 })
	end)
	local reply = if ok and response.GeneratedText then response.GeneratedText else "Hmph. Ask me later."
	TextChatService:DisplayBubble(npcHead, reply)
	task.delay(3, function()
		busy[player] = nil
	end)
end)
```

## Rules

- Never let the model's words change the game. If it should give a quest, let it choose from a fixed list, and check that choice in code.
- Assume players will try to make it say silly things. Keep the prompt narrow, answers short, and always have a fallback line.
- The limit starts at about 100 requests per minute for the game. Use written lines for greetings, and the model only for open questions.
- Check that the player is near the NPC.
- Keep the last few exchanges for context, and drop older ones.

## Related services

- `AudioTextToSpeech` speaks written lines. `AudioSpeechToText` turns voice into text for commands.
- `GenerationService` creates 3D objects from prompts. Results take time, so show progress, limit use per player, and place them where they cannot block others.

A small, well-written character often works better than a large model with no goal. Use generation where surprise is the fun.

## Related skills

`roblox-dialogue`, `roblox-text-filtering`, `roblox-content-policy`

## Official docs

- [TextGenerator](https://create.roblox.com/docs/reference/engine/classes/TextGenerator)
- [GenerationService](https://create.roblox.com/docs/reference/engine/classes/GenerationService)
