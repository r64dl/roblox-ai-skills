# Globals: Luau globals to Roblox globals

Generated from Roblox creator-docs (CC BY 4.0), Studio 0.751.0.7511598. Names, signatures and tags only.

## Luau globals
https://create.roblox.com/docs/reference/engine/globals/LuauGlobals

Properties:
- _G: Array
- _VERSION: string

Functions:
- assert(value: Variant, errorMessage: string = assertion failed!) -> Variant
- collectgarbage(operation: string) -> Variant  [deprecated]
- error(message: Variant, level: int = 1) -> ()
- gcinfo() -> number
- getfenv(stack: Variant = 1) -> table  [deprecated]
- getmetatable(t: Variant) -> Variant
- ipairs(t: Array) -> (function, Array, int)
- loadstring(contents: string, chunkname: string) -> Variant
- newproxy(addMetatable: bool = false) -> userdata
- next(t: table, lastKey: Variant = nil) -> (Variant, Variant)
- pairs(t: table) -> (function, table, Variant)
- pcall(func: function, args: Tuple) -> (bool, Variant)
- print(params: Tuple) -> ()
- rawequal(v1: Variant, v2: Variant) -> bool
- rawget(t: table, index: Variant) -> Variant
- rawlen(t: table) -> number
- rawset(t: table, index: Variant, value: Variant) -> table
- require(module: ModuleScript | string | number) -> Variant
- select(index: Variant, args: Tuple) -> Tuple
- setfenv(f: Variant, fenv: table) -> Variant  [deprecated]
- setmetatable(t: table, newMeta: Variant) -> table
- tonumber(arg: Variant, base: int = 10) -> Variant
- tostring(e: Variant) -> string
- type(v: Variant) -> string
- unpack(list: table, i: int = 1, j: int = #list) -> Variant
- xpcall(f: function, err: function, args: Tuple) -> (bool, Variant)

## Roblox globals
https://create.roblox.com/docs/reference/engine/globals/RobloxGlobals

Properties:
- Enum: Enums
- game: DataModel
- plugin: Plugin
- shared: Array
- script: LuaSourceContainer
- workspace: Workspace

Functions:
- delay(delayTime: number, callback: function) -> ()  [deprecated]
- DebuggerManager() -> DebuggerManager  [deprecated]
- elapsedTime() -> number  [deprecated]
- PluginManager() -> PluginManager
- printidentity(prefix: string = Current identity is) -> ()  [deprecated]
- settings() -> GlobalSettings
- spawn(callback: function) -> ()  [deprecated]
- stats() -> Stats  [deprecated]
- tick() -> number
- time() -> number
- typeof(object: Variant) -> string
- UserSettings() -> UserSettings
- version() -> string  [deprecated]
- wait(seconds: number = 0.03) -> (number, number)  [deprecated]
- warn(params: Tuple) -> ()
- ypcall(f: function, args: Tuple) -> (bool, Variant)  [deprecated]
