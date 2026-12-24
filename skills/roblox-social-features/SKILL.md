---
name: roblox-social-features
description: Add friend bonuses, invites, parties, group perks, gifting and emotes. Use when players should bring friends or play together.
license: MIT
metadata:
  category: systems
---

# Social features

```luau
-- Client: invite friends
local SocialService = game:GetService("SocialService")
local Players = game:GetService("Players")
local player = Players.LocalPlayer

local function invite()
	local ok, canInvite = pcall(function()
		return SocialService:CanSendGameInviteAsync(player)
	end)
	if ok and canInvite then
		pcall(function()
			SocialService:PromptGameInvite(player)
		end)
	end
end

print(invite)
```

```luau
-- Server: a bonus while friends are in the same server
local Players = game:GetService("Players")

local function refresh()
	local players = Players:GetPlayers()
	for _, player in players do
		local friends = 0
		for _, other in players do
			if other ~= player then
				local ok, areFriends = pcall(player.IsFriendsWithAsync, player, other.UserId)
				if ok and areFriends then
					friends += 1
				end
			end
		end
		player:SetAttribute("FriendBonus", 1 + math.min(friends, 4) * 0.1)
	end
end

Players.PlayerAdded:Connect(refresh)
Players.PlayerRemoving:Connect(function()
	task.defer(refresh)
end)
```

- **Groups**: `player:IsInGroupAsync(groupId)` and `GetRankInGroupAsync`. Give a cosmetic or a small bonus. The result is cached for the session, so tell players to rejoin after joining the group.
- **Platform parties**: `player.PartyId` shows who arrived together. Keep them on the same team and teleport them together.
- **Prompt timing**: invite after a win or when a mode needs more players. Never on join.
- **Referrals**: Roblox has a referral system that says who invited a player. Reward both sides after the newcomer reaches a milestone, not on join.
- **Player-written text**, such as party names, must be filtered.
- Build reasons to cooperate: two-person doors, trading, group bosses, sharing a base.

## Related skills

`roblox-teleport-matchmaking`, `roblox-chat`, `roblox-discovery`, `roblox-shareable-moments`, `roblox-community-building`

## Official docs

- [Player invite prompts](https://create.roblox.com/docs/production/promotion/invite-prompts)
- [Friend referral system](https://create.roblox.com/docs/production/promotion/referral-system)
- [Groups (teams)](https://create.roblox.com/docs/projects/groups)
