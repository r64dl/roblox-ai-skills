# Contributing

Fixes and new skills are welcome.

## Add or change a skill

1. Create `skills/roblox-your-topic/SKILL.md`, or edit an existing one:

   ```markdown
   ---
   name: roblox-your-topic
   description: What it does. Use when the person asks for this or that.
   license: MIT
   metadata:
     category: systems
   ---

   # Your topic

   Instructions for the assistant.
   ```

2. Run `python3 tools/catalog.py`. It checks every skill and updates the README and the plugin list.
3. Open a pull request, and link the Roblox docs page that supports each fact.

The categories are listed at the top of `tools/catalog.py`.

## What makes a good skill

- One topic, under 500 lines. Put long tables in a `references/` folder.
- A description that says when to use it, in the words a player-developer would type.
- Code that runs, checks everything a client sends, and uses no deprecated API.
- Your own words. Do not paste from the docs, the DevForum or someone else's game.
- No exploits, stolen assets, scams or ways around Roblox's rules.
- No keys, cookies, webhooks or personal information.

## Refresh the API indexes

```bash
git clone --depth 1 https://github.com/Roblox/creator-docs ../creator-docs
pip install pyyaml
python3 tools/update_api_index.py ../creator-docs skills
```
