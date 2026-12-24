---
name: roblox-configs-experiments
description: Change live values without publishing, target player segments and run A/B tests with ConfigService. Use for feature flags, balancing, price tests, timed events or measuring whether a change helped.
license: MIT
metadata:
  category: data
---

# Configs experiments

Create the key on Creator Hub (Configs), then read it on the server. Values can be strings, numbers, booleans or JSON.

```luau
local ConfigService = game:GetService("ConfigService")
local Players = game:GetService("Players")

local DEFAULTS: { [string]: any } = { bossHealth = 5000, newTutorial = false }

local function read(snapshot: ConfigSnapshot?, key: string): any
	local value = if snapshot then snapshot:GetValue(key) else nil
	return if value == nil then DEFAULTS[key] else value
end

local ok, global = pcall(function()
	return ConfigService:GetConfigAsync()
end)
print("boss health", read(if ok then global else nil, "bossHealth"))

Players.PlayerAdded:Connect(function(player)
	local loaded, snapshot = pcall(function()
		return ConfigService:GetConfigForPlayerAsync(player)
	end)
	player:SetAttribute("NewTutorial", read(if loaded then snapshot else nil, "newTutorial"))
end)
```

- Always keep a default in code. The service can fail, and keys get deleted.
- Use `GetConfigForPlayerAsync` for anything targeted or tested. `GetConfigAsync` ignores targeting.
- `ConfigService` is server only. Pass results to clients with attributes.
- Limits: 1,000 active configs, 100 conditions per game, 20 conditions per key.
- Changes are staged first. Test in Studio, then publish.

## Running an experiment

1. Write the hypothesis and one goal metric before starting: "A shorter tutorial raises D1 retention".
2. Change one thing. Control must equal today's behavior.
3. Decide the length up front, between 14 and 60 days. Do not stop early because the chart looks good.
4. Read guardrails too. More revenue with worse retention is usually a loss.
5. Ship the winner, delete the losing branch, and write down the result.

Do not test anything that breaks a promise to a player, such as removing an item they bought.

## Related skills

`roblox-analytics`, `roblox-live-ops`

## Official docs

- [Experience configs](https://create.roblox.com/docs/production/configs)
- [Experiments](https://create.roblox.com/docs/production/experiments)
