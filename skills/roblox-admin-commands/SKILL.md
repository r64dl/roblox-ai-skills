---
name: roblox-admin-commands
description: Build moderator commands and panels with server permission checks and audit logs. Use for kick, ban, give, teleport or announce tools for trusted staff.
license: MIT
metadata:
  category: systems
---

# Admin commands

```luau
local Players = game:GetService("Players")
local TextChatService = game:GetService("TextChatService")

local OWNER_ID = game.CreatorId -- valid when a user, not a group, owns the game
local RANKS: { [number]: number } = { [OWNER_ID] = 3 } -- 1 helper, 2 moderator, 3 owner

type Command = { rank: number, run: (caller: Player, args: { string }) -> string }

local function find(text: string?): Player?
	if not text or text == "" then
		return nil
	end
	for _, player in Players:GetPlayers() do
		if string.lower(player.Name) == string.lower(text) then
			return player
		end
	end
	return nil -- exact names only, so nobody gets kicked by accident
end

local commands: { [string]: Command } = {
	kick = {
		rank = 2,
		run = function(caller, args)
			local target = find(args[1])
			if not target then
				return "Player not found"
			end
			if (RANKS[target.UserId] or 0) >= (RANKS[caller.UserId] or 0) then
				return "You cannot kick that person"
			end
			target:Kick("Removed by a moderator.")
			return `Kicked {target.Name}`
		end,
	},
}

for name, command in commands do
	local chatCommand = Instance.new("TextChatCommand")
	chatCommand.PrimaryAlias = `/{name}`
	chatCommand.AutocompleteVisible = false
	chatCommand.Triggered:Connect(function(source, text)
		local caller = Players:GetPlayerByUserId(source.UserId)
		if not caller or (RANKS[caller.UserId] or 0) < command.rank then
			return
		end
		local args = string.split(text, " ")
		table.remove(args, 1)
		local result = command.run(caller, args)
		print(`[ADMIN] {caller.Name} ({caller.UserId}): {text} -> {result}`)
	end)
	chatCommand.Parent = TextChatService
end
```

## Rules

- Decide permission on the server, by `UserId` or group rank. Never by name, and never by hiding a button.
- An admin panel's remotes need the same check in every handler.
- Log every use: who, what, whom and when. Send important ones to your own records.
- Staff cannot act on equal or higher ranks.
- Give helpers the smallest set of powers. "Give currency" should be for the owner, with a cap.
- Do not insert unknown free admin systems. Many contain backdoors. If using a community system, take it from its official source and pin the version.

## Related skills

`roblox-moderation-bans`, `roblox-secure-remotes`, `roblox-text-filtering`

## Official docs

- [Text chat overview](https://create.roblox.com/docs/chat/in-experience-text-chat)
- [TextChatCommand](https://create.roblox.com/docs/reference/engine/classes/TextChatCommand)
