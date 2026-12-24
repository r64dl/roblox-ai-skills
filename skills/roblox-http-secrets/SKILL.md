---
name: roblox-http-secrets
description: Call outside web APIs from Roblox servers with HttpService, and keep keys in the secrets store. Use when connecting a game to a backend, webhook or Open Cloud, or when an API key is about to be pasted in a script.
license: MIT
metadata:
  category: data
---

# Http secrets

## Setup

Turn on "Allow HTTP Requests" in Experience Settings, Security. Requests run on the server only, and are limited to 500 per minute per server. Calls to supported Open Cloud endpoints have their own limit of 2,500 per minute.

## Keys

Never paste a key into a script. Add it under Secrets on Creator Hub for the experience, limited to the domain it is for, and read it with `GetSecret`. The value cannot be printed or concatenated, only placed in headers or a URL.

```luau
local HttpService = game:GetService("HttpService")
local URL = "https://api.example.com/v1/scores"

local function postScore(userId: number, score: number): boolean
	local ok, response = pcall(function()
		return HttpService:RequestAsync({
			Url = URL,
			Method = "POST",
			Headers = {
				["Content-Type"] = "application/json",
				["Authorization"] = HttpService:GetSecret("scores_key"):AddPrefix("Bearer "),
			},
			Body = HttpService:JSONEncode({ userId = userId, score = score }),
		})
	end)
	if not ok then
		warn("request did not complete:", response)
		return false
	end
	if not response.Success then
		warn(`server answered {response.StatusCode}`)
		return false
	end
	return true
end

print(postScore(1, 10))
```

`RequestAsync` errors only when the request cannot complete. A 404 or 500 comes back normally, so check `Success`.

## Design

- Batch events and send every 10 to 30 seconds, not one per kill.
- Retry with backoff on 429 and 5xx. Do not retry other 4xx.
- Wrap `JSONDecode` in `pcall`. Error pages are often HTML.
- The game must keep working when your backend is down. Use a timeout path and a cached value.
- Do not send names, chat or other personal data to third parties.
- If a key was ever in a script, a repo or a chat, revoke it and issue another.

## Related skills

`roblox-open-cloud`, `roblox-webhooks`

## Official docs

- [In-game HTTP requests](https://create.roblox.com/docs/cloud-services/http-service)
- [Secrets stores](https://create.roblox.com/docs/cloud-services/secrets)
