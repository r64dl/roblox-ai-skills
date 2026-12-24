---
name: roblox-studio-plugins
description: Create Roblox Studio plugins with toolbars, dock widgets, undo support and saved settings. Use to automate building work or make editor tools.
license: MIT
metadata:
  category: tools
---

# Studio plugins

```luau
-- Script saved with "Save as Local Plugin"
local ChangeHistoryService = game:GetService("ChangeHistoryService")
local Selection = game:GetService("Selection")

local toolbar = plugin:CreateToolbar("Map tools")
local button = toolbar:CreateButton("Anchor", "Anchor every part in the selection", "")
button.ClickableWhenViewportHidden = true

local function anchorSelection()
	local recording = ChangeHistoryService:TryBeginRecording("Anchor selection")
	if not recording then
		return -- another action is in progress
	end
	local count = 0
	local ok, err = pcall(function()
		for _, root in Selection:Get() do
			local items = root:GetDescendants()
			table.insert(items, root)
			for _, item in items do
				if item:IsA("BasePart") and not item.Anchored then
					item.Anchored = true
					count += 1
				end
			end
		end
	end)
	ChangeHistoryService:FinishRecording(recording, if ok then Enum.FinishRecordingOperation.Commit else Enum.FinishRecordingOperation.Cancel)
	if ok then
		print(`Anchored {count} parts`)
	else
		warn(err)
	end
end

button.Click:Connect(anchorSelection)
```

## Panel

Create one with `plugin:CreateDockWidgetPluginGuiAsync(id, DockWidgetPluginGuiInfo.new(...))` and put normal UI objects inside. Follow the editor's theme with `settings().Studio.Theme:GetColor(...)`, and update on `ThemeChanged`.

## Rules

- Every change goes inside a recording, so that Undo works in one step.
- Save options with `plugin:SetSetting` and `GetSetting`.
- Disconnect and tidy up in `plugin.Unloading`.
- Do nothing during play, unless that is the purpose. Check `RunService:IsEdit()`.
- Large jobs: work in batches with `task.wait()`, and show progress.
- To change script text use `ScriptEditorService:UpdateSourceAsync`, not `Source`.
- Ask for as few permissions as possible. People should be able to trust a plugin.

For one-time jobs, the Command Bar or a snippet run by an assistant is quicker than a plugin.

## Related skills

`roblox-building`, `roblox-rojo-toolchain`

## Official docs

- [Studio plugins](https://create.roblox.com/docs/studio/plugins)
- [Studio widgets](https://create.roblox.com/docs/studio/build-studio-widgets)
