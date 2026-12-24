# Classes: StarterPlayer to ValueBase

Generated from Roblox creator-docs (CC BY 4.0), Studio 0.751.0.7511598. Names, signatures and tags only.

## StarterPlayer
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/StarterPlayer

Properties:
- AllowCustomAnimations: boolean  [hidden, write: RobloxScript only]
- AutoJumpEnabled: boolean
- AvatarJointUpgrade: RolloutState  [not replicated, RobloxScript only]
- CameraMaxZoomDistance: float
- CameraMinZoomDistance: float
- CameraMode: CameraMode
- CharacterBreakJointsOnDeath: boolean
- CharacterJumpHeight: float
- CharacterJumpPower: float
- CharacterMaxSlopeAngle: float
- CharacterUseJumpPower: boolean
- CharacterWalkSpeed: float
- ClassicDeath: boolean
- CreateDefaultPlayerModule: boolean
- DevCameraOcclusionMode: DevCameraOcclusionMode
- DevComputerCameraMovementMode: DevComputerCameraMovementMode
- DevComputerMovementMode: DevComputerMovementMode
- DevTouchCameraMovementMode: DevTouchCameraMovementMode
- DevTouchMovementMode: DevTouchMovementMode
- EnableDynamicHeads: LoadDynamicHeads  [not scriptable]
- EnableMouseLockOption: boolean
- HealthDisplayDistance: float
- LoadCharacterAppearance: boolean
- LoadCharacterLayeredClothing : LoadCharacterLayeredClothing  [not replicated, not scriptable]
- LuaCharacterController: CharacterControlMode
- NameDisplayDistance: float
- UserEmotesEnabled: boolean

Methods:
- :GetLoadCharacterLayeredClothing() -> LoadCharacterLayeredClothing
- :SetLoadCharacterLayeredClothing(mode: LoadCharacterLayeredClothing) -> ()

## StarterPlayerScripts
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/StarterPlayerScripts

## Stats
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/Stats

Properties:
- ContactsCount: int  [read-only, not replicated]
- DataReceiveKbps: float  [read-only, not replicated]
- DataSendKbps: float  [read-only, not replicated]
- FrameTime: float  [read-only, not replicated]
- HeartbeatTime: float  [read-only, not replicated]
- HeartbeatTimeMs: float  [read-only, not replicated, deprecated]
- InstanceCount: int  [read-only, not replicated]
- MemoryTrackingEnabled: boolean  [read-only, not replicated]
- MovingPrimitivesCount: int  [read-only, not replicated]
- PhysicsReceiveKbps: float  [read-only, not replicated]
- PhysicsSendKbps: float  [read-only, not replicated]
- PhysicsStepTime: float  [read-only, not replicated]
- PhysicsStepTimeMs: float  [read-only, not replicated, deprecated]
- PrimitivesCount: int  [read-only, not replicated]
- RenderCPUFrameTime: float  [read-only, not replicated]
- RenderGPUFrameTime: float  [read-only, not replicated]
- SceneDrawcallCount: int  [read-only, not replicated]
- SceneTriangleCount: int  [read-only, not replicated]
- ShadowsDrawcallCount: int  [read-only, not replicated]
- ShadowsTriangleCount: int  [read-only, not replicated]
- UI2DDrawcallCount: int  [read-only, not replicated]
- UI2DTriangleCount: int  [read-only, not replicated]
- UI3DDrawcallCount: int  [read-only, not replicated]
- UI3DTriangleCount: int  [read-only, not replicated]

Methods:
- :GetHarmonyQualityLevel() -> int
- :GetMemoryCategoryNames() -> Array
- :GetMemoryUsageMbAllCategories() -> Array
- :GetMemoryUsageMbForTag(tag: DeveloperMemoryTag) -> float
- :GetTotalMemoryUsageMb() -> float
- :ResetHarmonyMemoryTarget() -> ()
- :SetHarmonyMemoryTarget(targetMB: int) -> ()

## StatsItem
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/StatsItem

Methods:
- :GetValue() -> double  [Plugin only]
- :GetValueString() -> string  [Plugin only]

## Status
Inherits Model. not creatable, deprecated. https://create.roblox.com/docs/reference/engine/classes/Status

## StopWatchReporter
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/StopWatchReporter

## StringValue
Inherits ValueBase. https://create.roblox.com/docs/reference/engine/classes/StringValue

Properties:
- Value: string

Events:
- Changed(value: string)
- changed(value: string)  [deprecated]

## Studio
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/Studio

Properties:
- "function" Color: Color3  [not replicated, Plugin only]
- "local" Color: Color3  [not replicated, Plugin only]
- "nil" Color: Color3  [not replicated, Plugin only]
- "self" Color: Color3  [not replicated, Plugin only]
- "TODO" Color: Color3  [not replicated, Plugin only]
- ActionOnStopSync: ActionOnStopSync  [Plugin only]
- Active Color: Color3  [Plugin only]
- Active Hover Over Color: Color3  [Plugin only]
- Always Save Script Changes: boolean  [Plugin only]
- Animate Hover Over: boolean  [Plugin only]
- Auto Clean Empty Line: boolean  [Plugin only]
- Auto Closing Brackets: boolean  [Plugin only]
- Auto Closing Quotes: boolean  [Plugin only]
- Auto Delete Closing Brackets and Quotes: boolean  [Plugin only]
- Auto Indent Rule: AutoIndentRule  [Plugin only]
- Auto-Recovery Enabled: boolean  [Plugin only]
- Auto-Recovery Interval (Minutes): int  [Plugin only]
- AutocompleteAcceptanceBehavior: CompletionAcceptanceBehavior  [RobloxScript only]
- Automatically trigger AI Code Completion: boolean  [RobloxScript only]
- AutoResumeSyncOnPlaceOpen: boolean  [RobloxEngine only]
- AutoUpdateEnabled: boolean  [RobloxScript only]
- Background Color: Color3  [not replicated, Plugin only]
- Basic Objects Display Mode: ListDisplayMode  [Plugin only]
- Bool Color: Color3  [not replicated, Plugin only]
- Bracket Color: Color3  [not replicated, Plugin only]
- Built-in Function Color: Color3  [not replicated, Plugin only]
- Camera Mouse Wheel Speed: float  [Plugin only]
- Camera Pan Speed: float  [RobloxScript only]
- Camera Shift Speed: float  [Plugin only]
- Camera Speed: float  [Plugin only]
- Camera Speed Adjust Binding: CameraSpeedAdjustBinding  [RobloxScript only]
- Camera Zoom to Mouse Position: boolean  [Plugin only]
- CameraNavigationModel: CameraNavigationModel  [RobloxScript only]
- CameraShiftFactor: float  [RobloxScript only]
- CameraTweenFocus: boolean  [RobloxScript only]
- Clear Output On Start: boolean  [Plugin only]
- CommandBarEnterExec: boolean  [RobloxScript only]
- CommandBarFont: QFont  [RobloxScript only]
- CommandBarLocalState: boolean  [Plugin only]
- Comment Color: Color3  [not replicated, Plugin only]
- Current Line Highlight Color: Color3  [not replicated, Plugin only]
- Debugger Current Line Color: Color3  [not replicated, Plugin only]
- Debugger Error Line Color: Color3  [not replicated, Plugin only]
- DefaultInstancesDir: QDir  [RobloxEngine only]
- DefaultScriptSyncFileType: DefaultScriptSyncFileType  [RobloxScript only]
- DeprecatedObjectsShown: boolean  [Plugin only]
- DisplayLanguage: string  [RobloxScript only]
- DraggerActiveColor: Color3  [RobloxScript only]
- DraggerLengthFactor: float  [RobloxScript only]
- DraggerMajorGridIncrement: int  [RobloxScript only]
- DraggerMaxSoftSnaps: int  [RobloxScript only]
- DraggerPassiveColor: Color3  [RobloxScript only]
- DraggerScaleFactor: float  [RobloxScript only]
- DraggerShowAxisTicks: boolean  [RobloxScript only]
- DraggerShowHoverRuler: boolean  [RobloxScript only]
- DraggerShowMeasurement: boolean  [RobloxScript only]
- DraggerShowNegativeAxes: boolean  [RobloxScript only]
- DraggerShowPlanes: boolean  [RobloxScript only]
- DraggerShowTargetSnap: boolean  [RobloxScript only]
- DraggerShowTrackball: boolean  [RobloxScript only]
- DraggerShowWhileDragging: boolean  [RobloxScript only]
- DraggerSoftSnapMarginFactor: float  [RobloxScript only]
- DraggerSummonMarginFactor: float  [RobloxScript only]
- DraggerTiltRotateDuration: float  [RobloxScript only]
- Enable Autocomplete: boolean  [Plugin only]
- Enable Autocomplete Doc View: boolean  [RobloxScript only]
- Enable CoreScript Debugger: boolean  [Plugin only]
- Enable Http Sandboxing: boolean  [Plugin only]
- Enable Internal Beta Features: boolean  [Plugin only]
- Enable Internal Features: boolean  [Plugin only]
- Enable Script Analysis: boolean  [RobloxScript only]
- Enable Scrollbar Markers: boolean  [RobloxScript only]
- Enable Signature Help: boolean  [RobloxScript only]
- Enable Signature Help Doc View: boolean  [RobloxScript only]
- Enable Temporary Tabs: boolean  [Plugin only]
- Enable Temporary Tabs In Explorer: boolean  [Plugin only]
- Enable Type Hover: boolean  [RobloxScript only]
- EnableCodeAssist: boolean  [RobloxScript only]
- EnableFindOnType: boolean  [RobloxScript only]
- EnableIndentationRulers: boolean  [RobloxScript only]
- EnableSelectionTooltips: boolean  [RobloxScript only]
- EnableStudioStreaming: boolean  [RobloxScript only]
- Error Color: Color3  [not replicated, Plugin only]
- ExternalEditorMode: ExternalEditorMode  [RobloxScript only]
- ExternalEditorSelection: QDir  [RobloxScript only]
- Find Selection Background Color: Color3  [not replicated, Plugin only]
- Font: QFont  [Plugin only]
- Format On Paste: boolean  [Plugin only]
- Format On Type: boolean  [Plugin only]
- Function Name Color: Color3  [not replicated, Plugin only]
- Highlight Current Line: boolean  [Plugin only]
- Highlight Occurances: boolean  [Plugin only]
- HintColor: Color3  [not replicated, Plugin only]
- Hover Animate Speed: HoverAnimateSpeed  [Plugin only]
- Hover Box Thickness: float  [RobloxEngine only]
- Hover Line Thickness: int  [RobloxEngine only]
- Hover Over Color: Color3  [Plugin only]
- IconOverrideDir: QDir  [RobloxScript only]
- Indent Using Spaces: boolean  [Plugin only]
- IndentationRulerColor: Color3  [not replicated, RobloxScript only]
- InformationColor: Color3  [not replicated, Plugin only]
- Keyword Color: Color3  [not replicated, Plugin only]
- LargeFileLineCountThreshold: int  [RobloxScript only]
- LargeFileThreshold: int  [RobloxScript only]
- Line Thickness: float  [Plugin only]
- LoadAllBuiltinPluginsInRunModes: boolean  [RobloxScript only]
- LoadInternalPlugins: boolean  [RobloxEngine only]
- LoadUserPluginsInRunModes: boolean  [RobloxScript only]
- LocalAssetsFolder: QDir  [write: RobloxScript only]
- LuaDebuggerEnabled: boolean  [Plugin only]
- LuaDebuggerEnabledAtStartup: boolean  [hidden, read-only, not replicated, Plugin only]
- Luau Keyword Color: Color3  [not replicated, Plugin only]
- Main Volume: float  [RobloxScript only]
- Matching Word Background Color: Color3  [not replicated, Plugin only]
- MaxFindReplaceAllResults: int  [RobloxScript only]
- Maximum Output Lines: int  [Plugin only]
- Menu Item Background Color: Color3  [not replicated, Plugin only]
- Method Color: Color3  [not replicated, Plugin only]
- Number Color: Color3  [not replicated, Plugin only]
- Only Play Audio from Window in Focus: boolean  [Plugin only]
- Operator Color: Color3  [not replicated, Plugin only]
- Output Font: QFont  [Plugin only]
- Output Layout Mode: OutputLayoutMode  [Plugin only]
- PermissionLevelShown: PermissionLevelShown  [Plugin only]
- Physical Draggers Select Scope By Default: boolean  [RobloxScript only]
- Pivot Snap To Geometry Color: Color3  [RobloxEngine only]
- PluginDebuggingEnabled: boolean  [RobloxScript only]
- PluginsDir: QDir  [Plugin only]
- PreferredTextSize: PreferredTextSize  [Plugin only]
- Primary Text Color: Color3  [not replicated, Plugin only]
- Property Color: Color3  [not replicated, Plugin only]
- ReloadBuiltinPluginsOnChange: boolean  [RobloxEngine only]
- ReloadLocalPluginsOnChange: boolean  [RobloxEngine only]
- Respect Studio shortcuts when game has focus: boolean  [Plugin only]
- Ruler Color: Color3  [not replicated, Plugin only]
- Rulers: string  [Plugin only]
- RuntimeUndoBehavior: RuntimeUndoBehavior  [Plugin only]
- Script Editor Color Preset: StudioScriptEditorColorPresets  [Plugin only]
- Script Editor Scrollbar Background Color: Color3  [not replicated, Plugin only]
- Script Editor Scrollbar Handle Color: Color3  [not replicated, Plugin only]
- ScriptTimeoutLength: int  [Plugin only]
- Scroll Past Last Line: boolean  [Plugin only]
- Secondary Text Color: Color3  [not replicated, Plugin only]
- Select Color: Color3  [Plugin only]
- Select/Hover Color: Color3  [Plugin only]
- Selected Menu Item Background Color: Color3  [not replicated, Plugin only]
- Selected Text Color: Color3  [not replicated, Plugin only]
- Selection Background Color: Color3  [not replicated, Plugin only]
- Selection Box Thickness: float  [RobloxEngine only]
- Selection Color: Color3  [not replicated, Plugin only]
- Selection Line Thickness: int  [RobloxEngine only]
- Set Pivot of Imported Parts: boolean  [Plugin only]
- Show Core GUI in Explorer while Playing: boolean  [Plugin only]
- Show Diagnostics Bar: boolean  [Plugin only]
- Show FileSyncService: boolean  [Plugin only]
- Show Hidden Objects in Explorer: boolean  [Plugin only]
- Show Hover Over: boolean  [Plugin only]
- Show Light Guides: boolean  [RobloxScript only]
- Show Navigation Labels: boolean  [RobloxScript only]
- Show Navigation Mesh: boolean  [Plugin only]
- Show Pathfinding Links: boolean  [RobloxScript only]
- Show Plugin GUI Service in Explorer: boolean  [Plugin only]
- Show plus button on hover in Explorer: boolean  [Plugin only]
- Show Singly Selected Attachment Parent Frame: boolean  [RobloxScript only]
- Show Whitespace: boolean  [Plugin only]
- ShowCorePackagesInExplorer: boolean  [RobloxScript only]
- Skip Closing Brackets and Quotes: boolean  [Plugin only]
- String Color: Color3  [not replicated, Plugin only]
- Tab Width: int  [Plugin only]
- Text Color: Color3  [not replicated, Plugin only]
- Text Wrapping: boolean  [Plugin only]
- Theme: StudioTheme  [Plugin only]
- TypeColor: Color3  [not replicated, Plugin only]
- UI Theme: UITheme  [hidden, read-only, not replicated, deprecated, Plugin only]
- Use Bounding Box Move Handles: boolean  [RobloxScript only]
- UseDefaultExternalEditor: boolean  [RobloxScript only]
- VAxisColor: Color3  [RobloxScript only]
- Warning Color: Color3  [not replicated, Plugin only]
- Whitespace Color: Color3  [not replicated, Plugin only]
- XAxisColor: Color3  [RobloxScript only]
- YAxisColor: Color3  [RobloxScript only]
- ZAxisColor: Color3  [RobloxScript only]

Methods:
- :GetAvailableThemes() -> Array  [Plugin only]

Events:
- ThemeChanged()  [Plugin only]

## StudioCaptureService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/StudioCaptureService

Methods:
- :CanCaptureScreenshot() -> boolean  [Plugin only]
- :CaptureScreenshot(screenshotOptions: StudioScreenshotOptions) -> StudioScreenshotCapture  [Plugin only]
- :RequestScreenshotPermissionAsync() -> boolean  [yields, Plugin only]

## StudioDeviceSimulatorService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/StudioDeviceSimulatorService

Methods:
- :CreateDeviceAsync(config: Dictionary) -> string  [yields, Plugin only]
- :GetDeviceAsync() -> string  [yields, Plugin only]
- :GetDeviceInfoAsync(deviceId: string) -> Dictionary  [yields, Plugin only]
- :GetDeviceListAsync() -> Array  [yields, Plugin only]
- :GetOrientationAsync() -> ScreenOrientation  [yields, Plugin only]
- :GetPixelDensityAsync() -> float  [yields, Plugin only]
- :GetResolutionAsync() -> Vector2  [yields, Plugin only]
- :GetScalingModeAsync() -> DeviceSimulatorScalingMode  [yields, Plugin only]
- :RemoveDeviceAsync(deviceId: string) -> ()  [yields, Plugin only]
- :SetDeviceAsync(deviceId: string) -> ()  [yields, Plugin only]
- :SetOrientationAsync(orientation: ScreenOrientation) -> ()  [yields, Plugin only]
- :SetPixelDensityAsync(density: float) -> ()  [yields, Plugin only]
- :SetResolutionAsync(width: int, height: int) -> ()  [yields, Plugin only]
- :SetScalingModeAsync(mode: DeviceSimulatorScalingMode) -> ()  [yields, Plugin only]
- :StopSimulationAsync() -> ()  [yields, Plugin only]
- :UpdateDeviceAsync(deviceId: string, config: Dictionary) -> ()  [yields, Plugin only]

Events:
- ConfigurationChanged()  [Plugin only]

## StudioScreenshotCapture
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/StudioScreenshotCapture

Properties:
- BufferFormat: StudioCaptureScreenshotFormat  [read-only, not replicated, Plugin only]
- BufferStatus: StudioCaptureBufferStatus  [read-only, not replicated, Plugin only]
- OriginalSize: Vector2  [read-only, not replicated, Plugin only]
- Position: Vector2  [read-only, not replicated, Plugin only]
- Resolution: Vector2  [read-only, not replicated, Plugin only]
- UICaptureMode: UICaptureMode  [read-only, not replicated, Plugin only]

Methods:
- :GetBuffer() -> buffer  [Plugin only]
- :GetErrors() -> Array  [Plugin only]
- :ScaleAsync(strategy: ResamplerMode, newSize: Vector2) -> StudioScreenshotCapture  [yields, Plugin only]

## StudioService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/StudioService

Properties:
- ActiveScript: Instance  [read-only, not replicated]
- DraggerSolveConstraints: boolean  [read-only, not replicated]
- DrawConstraintsOnTop: boolean  [read-only, not replicated, deprecated]
- GridSize: float  [read-only, not replicated]
- RotateIncrement: float  [read-only, not replicated]
- Secrets: string  [RobloxScript only]
- ShowConstraintDetails: boolean  [read-only, not replicated]
- ShowWeldDetails: boolean  [read-only, not replicated, RobloxScript only]
- StudioLocaleId: string  [read-only, not replicated]
- UseLocalSpace: boolean  [not replicated]

Methods:
- :GetClassIcon(className: string) -> Dictionary  [Plugin only]
- :GetUserId() -> int64  [Plugin only]
- :PromptImportFile(fileTypeFilter: Array = {}) -> Instance  [yields, deprecated, Plugin only]
- :PromptImportFileAsync(fileTypeFilter: Array = {}) -> Instance  [yields, Plugin only]
- :PromptImportFiles(fileTypeFilter: Array = {}) -> Instances  [yields, deprecated, Plugin only]
- :PromptImportFilesAsync(fileTypeFilter: Array = {}) -> Instances  [yields, Plugin only]

## StudioTestService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/StudioTestService

Properties:
- EditModeActive: boolean  [Plugin only]

Methods:
- :AddPlayers(numPlayers: int) -> ()
- :CanLeaveTest() -> boolean
- :EndTest(value: Variant) -> ()
- :ExecuteMultiplayerTestAsync(numPlayers: int, args: Variant) -> Variant  [yields, Plugin only]
- :ExecutePlayModeAsync(args: Variant) -> Variant  [yields, Plugin only]
- :ExecuteRunModeAsync(args: Variant) -> Variant  [yields, Plugin only]
- :GetTestArgs() -> Variant
- :LeaveTest() -> ()

## StudioTheme
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/StudioTheme

Methods:
- :GetColor(styleguideitem: StudioStyleGuideColor, modifier: StudioStyleGuideModifier = Default) -> Color3  [Plugin only]

## StyleBase
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/StyleBase

Methods:
- :GetStyleRules() -> List<StyleRule>
- :InsertStyleRule(rule: StyleRule, priority: int?) -> ()
- :SetStyleRules(rules: Instances) -> ()

Events:
- StyleRulesChanged()

## StyleDerive
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/StyleDerive

Properties:
- Priority: int
- StyleSheet: StyleSheet

## StyleLink
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/StyleLink

Properties:
- StyleSheet: StyleSheet

## StyleQuery
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/StyleQuery

Properties:
- IsActive: boolean  [read-only, not replicated]

Methods:
- :GetCondition(name: string) -> Variant
- :GetConditions() -> Dictionary
- :SetCondition(name: string, value: Variant) -> ()
- :SetConditions(conditions: Dictionary) -> ()

## StyleRule
Inherits StyleBase. https://create.roblox.com/docs/reference/engine/classes/StyleRule

Properties:
- Priority: int
- Selector: string
- SelectorError: string  [read-only, not replicated]

Methods:
- :GetDefaultPropertyTransition() -> Variant
- :GetProperties() -> Dictionary
- :GetProperty(name: string) -> Variant
- :GetPropertyTransitions() -> Dictionary
- :SetDefaultPropertyTransition(transitionParams: Variant) -> ()
- :SetProperties(styleProperties: Dictionary) -> ()
- :SetProperty(name: string, value: Variant) -> ()
- :SetPropertyTransition(property: string, transitionParams: Variant) -> ()
- :SetPropertyTransitions(properties: Dictionary) -> ()

## StyleSheet
Inherits StyleBase. https://create.roblox.com/docs/reference/engine/classes/StyleSheet

Methods:
- :GetDerives() -> List<StyleSheet>
- :SetDerives(derives: Instances) -> ()

## SunRaysEffect
Inherits PostEffect. https://create.roblox.com/docs/reference/engine/classes/SunRaysEffect

Properties:
- Intensity: float
- Spread: float

## SurfaceAppearance
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance

Properties:
- AlphaMode: AlphaMode
- Color: Color3
- ColorMap: ContentId  [Plugin only]
- ColorMapContent: Content  [write: Plugin only]
- EmissiveMaskContent: Content  [write: Plugin only]
- EmissiveStrength: float
- EmissiveTint: Color3
- MetalnessMap: ContentId  [Plugin only]
- MetalnessMapContent: Content  [write: Plugin only]
- NormalMap: ContentId  [Plugin only]
- NormalMapContent: Content  [write: Plugin only]
- ResampleMode: ResamplerMode
- RoughnessMap: ContentId  [Plugin only]
- RoughnessMapContent: Content  [write: Plugin only]
- TexturePackContent: Content  [RobloxScript only]

## SurfaceGui
Inherits SurfaceGuiBase. https://create.roblox.com/docs/reference/engine/classes/SurfaceGui

Properties:
- AlwaysOnTop: boolean
- Brightness: float
- CanvasSize: Vector2
- ClipsDescendants: boolean
- LightInfluence: float
- MaxDistance: float
- PixelsPerStud: float
- SizingMode: SurfaceGuiSizingMode
- ToolPunchThroughDistance: float
- ZOffset: float

## SurfaceGuiBase
Inherits LayerCollector. not creatable. https://create.roblox.com/docs/reference/engine/classes/SurfaceGuiBase

Properties:
- Active: boolean
- Adornee: Instance
- Face: NormalId

## SurfaceLight
Inherits Light. https://create.roblox.com/docs/reference/engine/classes/SurfaceLight

Properties:
- Angle: float
- Face: NormalId
- Range: float

## SurfaceSelection
Inherits PartAdornment. https://create.roblox.com/docs/reference/engine/classes/SurfaceSelection

Properties:
- TargetSurface: NormalId

## SwimController
Inherits ControllerBase. https://create.roblox.com/docs/reference/engine/classes/SwimController

Properties:
- PitchMaxTorque: float
- PitchSpeedFactor: float
- RollMaxTorque: float
- RollSpeedFactor: float

## TaskScheduler
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/TaskScheduler

Properties:
- SchedulerDutyCycle: double  [read-only, not replicated]
- SchedulerRate: double  [read-only, not replicated]
- ThreadPoolConfig: ThreadPoolConfig
- ThreadPoolSize: int  [read-only, not replicated]

## Team
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Team

Properties:
- AutoAssignable: boolean
- AutoColorCharacters: boolean  [not replicated, deprecated]
- Score: int  [not replicated, deprecated]
- TeamColor: BrickColor

Methods:
- :GetPlayers() -> List<Player>

Events:
- PlayerAdded(player: Player)
- PlayerRemoved(player: Player)

## Teams
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/Teams

Methods:
- :GetTeams() -> List<Team>
- :RebalanceTeams() -> ()  [deprecated]

## TeleportAsyncResult
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/TeleportAsyncResult

Properties:
- PrivateServerId: string  [read-only, not replicated]
- ReservedServerAccessCode: string  [read-only, not replicated]

## TeleportOptions
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/TeleportOptions

Properties:
- ForcePublicServer: boolean
- ReservedServerId: string
- VipServerId: string
- ReservedServerAccessCode: string  [deprecated]
- ServerInstanceId: string
- ShouldReserveServer: boolean  [deprecated]

Methods:
- :GetTeleportData() -> Variant
- :SetTeleportData(teleportData: Variant) -> ()

## TeleportService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/TeleportService

Properties:
- CustomizedTeleportUI: boolean  [not replicated, deprecated]

Methods:
- :GetArrivingTeleportGui() -> Instance
- :GetLocalPlayerTeleportData() -> Variant
- :GetPlayerPlaceInstanceAsync(userId: User) -> Tuple  [yields]
- :GetTeleportSetting(setting: string) -> Variant
- :PromptExperienceDetailsAsync(player: Player, universeId: int64) -> PromptExperienceDetailsResult  [yields]
- :ReserveServer(placeId: int64) -> Tuple  [yields, deprecated]
- :ReserveServerAsync(placeId: int64) -> Tuple  [yields, deprecated]
- :SetTeleportGui(gui: Instance) -> ()
- :SetTeleportSetting(setting: string, value: Variant) -> ()
- :Teleport(placeId: int64, player: Instance = nil, teleportData: Variant, customLoadingScreen: Instance = nil) -> ()
- :TeleportAsync(placeId: int64, players: List<Player>, teleportOptions: Instance = nil) -> Instance  [yields]
- :TeleportPartyAsync(placeId: int64, players: Instances, teleportData: Variant, customLoadingScreen: Instance = nil) -> string  [yields, deprecated]
- :TeleportToPlaceInstance(placeId: int64, instanceId: string, player: Instance = nil, spawnName: string, teleportData: Variant, customLoadingScreen: Instance = nil) -> ()  [deprecated]
- :TeleportToPrivateServer(placeId: int64, reservedServerAccessCode: string, players: Instances, spawnName: string, teleportData: Variant, customLoadingScreen: Instance = nil) -> ()  [deprecated]
- :TeleportToSpawnByName(placeId: int64, spawnName: string, player: Instance = nil, teleportData: Variant, customLoadingScreen: Instance = nil) -> ()  [deprecated]

Events:
- LocalPlayerArrivedFromTeleport(loadingGui: Instance, dataTable: Variant)
- TeleportInitFailed(player: Instance, teleportResult: TeleportResult, errorMessage: string, placeId: int64, teleportOptions: Instance)

## Terrain
Inherits BasePart. not creatable. https://create.roblox.com/docs/reference/engine/classes/Terrain

Properties:
- Decoration: boolean
- GrassLength: float
- IsSmooth: boolean  [read-only, not replicated, deprecated]
- MaterialColors: BinaryString  [not scriptable]
- MaxExtents: Region3int16  [read-only, not replicated]
- WaterColor: Color3
- WaterReflectance: float
- WaterTransparency: float
- WaterWaveSize: float
- WaterWaveSpeed: float

Methods:
- :AutowedgeCell(x: int, y: int, z: int) -> boolean  [deprecated]
- :AutowedgeCells(region: Region3int16) -> ()  [deprecated]
- :CellCenterToWorld(x: int, y: int, z: int) -> Vector3
- :CellCornerToWorld(x: int, y: int, z: int) -> Vector3
- :Clear() -> ()
- :ConvertToSmooth() -> ()  [deprecated, Plugin only]
- :CopyRegion(region: Region3int16) -> TerrainRegion
- :CountCells() -> int
- :FillBall(center: Vector3, radius: float, material: Material) -> ()
- :FillBlock(cframe: CFrame, size: Vector3, material: Material) -> ()
- :FillCylinder(cframe: CFrame, height: float, radius: float, material: Material) -> ()
- :FillRegion(region: Region3, resolution: float, material: Material) -> ()
- :FillWedge(cframe: CFrame, size: Vector3, material: Material) -> ()
- :GetCell(x: int, y: int, z: int) -> Tuple  [deprecated]
- :GetMaterialColor(material: Material) -> Color3
- :GetMaterialSlot(slotIndex: int) -> Tuple
- :GetWaterCell(x: int, y: int, z: int) -> Tuple  [deprecated]
- :PasteRegion(region: TerrainRegion, corner: Vector3int16, pasteEmptyCells: boolean) -> ()
- :ReadVoxelChannels(region: Region3, resolution: float, channelIds: Array) -> Dictionary
- :ReadVoxels(region: Region3, resolution: float) -> Tuple
- :ReplaceMaterial(region: Region3, resolution: float, sourceMaterial: Material, targetMaterial: Material) -> ()
- :ResetMaterialSlot(slotIndex: int) -> ()
- :SetCell(x: int, y: int, z: int, material: CellMaterial, block: CellBlock, orientation: CellOrientation) -> ()  [deprecated]
- :SetCells(region: Region3int16, material: CellMaterial, block: CellBlock, orientation: CellOrientation) -> ()  [deprecated]
- :SetMaterialColor(material: Material, value: Color3) -> ()
- :SetMaterialSlot(slotIndex: int, baseMaterial: Material, materialVariant: string, color: Color3) -> ()
- :SetWaterCell(x: int, y: int, z: int, force: WaterForce, direction: WaterDirection) -> ()  [deprecated]
- :WorldToCell(position: Vector3) -> Vector3
- :WorldToCellPreferEmpty(position: Vector3) -> Vector3
- :WorldToCellPreferSolid(position: Vector3) -> Vector3
- :WriteVoxelChannels(region: Region3, resolution: float, channels: Dictionary) -> ()
- :WriteVoxels(region: Region3, resolution: float, materials: Array, occupancy: Array) -> ()

## TerrainDetail
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/TerrainDetail

Properties:
- ColorMap: ContentId  [Plugin only]
- ColorMapContent: Content  [Plugin only]
- EmissiveMaskContent: Content  [Plugin only]
- EmissiveStrength: float
- EmissiveTint: Color3
- Face: TerrainFace
- MaterialPattern: MaterialPattern
- MetalnessMap: ContentId  [Plugin only]
- MetalnessMapContent: Content  [Plugin only]
- NormalMap: ContentId  [Plugin only]
- NormalMapContent: Content  [Plugin only]
- RoughnessMap: ContentId  [Plugin only]
- RoughnessMapContent: Content  [Plugin only]
- StudsPerTile: float

## TerrainRegion
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/TerrainRegion

Properties:
- IsSmooth: boolean  [read-only, not replicated, deprecated]
- SizeInCells: Vector3  [read-only, not replicated]

Methods:
- :ConvertToSmooth() -> ()  [deprecated, Plugin only]

## TestCase
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/TestCase

Properties:
- SuiteName: string  [read-only, not replicated]
- TestId: string  [read-only, not replicated]
- TestName: string  [read-only, not replicated]
- TimeoutSec: double  [read-only, not replicated]

Methods:
- :Check(actualValue: Variant, expectedValue: Variant, message: string) -> ()
- :GetTestTags() -> Array
- :Require(actualValue: Variant, expectedValue: Variant, message: string) -> ()

## TestExecutionContext
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/TestExecutionContext

Methods:
- :Skip(reason: string) -> ()

## TestFailure
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/TestFailure

Properties:
- Line: int  [read-only, not replicated]
- Matcher: string  [read-only, not replicated]
- Message: string  [read-only, not replicated]
- StackTrace: string  [read-only, not replicated]

Methods:
- :GetActual() -> Variant
- :GetExpected() -> Variant
- :GetSource() -> Instance

## TestResult
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/TestResult

Properties:
- Duration: double  [read-only, not replicated]
- FailedChecks: int  [read-only, not replicated]
- PassedChecks: int  [read-only, not replicated]
- SkipReason: string  [read-only, not replicated]
- Status: TestCaseStatus  [read-only, not replicated]
- SuiteName: string  [read-only, not replicated]
- TestId: string  [read-only, not replicated]
- TestName: string  [read-only, not replicated]
- UncaughtError: string  [read-only, not replicated]

Methods:
- :GetFailures() -> Array
- :GetTestTags() -> Array

## TestRunResult
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/TestRunResult

Properties:
- Duration: double  [read-only, not replicated]
- Failed: int  [read-only, not replicated]
- Passed: int  [read-only, not replicated]
- Skipped: int  [read-only, not replicated]
- Status: TestRunStatus  [read-only, not replicated]
- Summary: string  [read-only, not replicated]
- Total: int  [read-only, not replicated]

Methods:
- :GetTests() -> Array

## TestService
Inherits Instance. service. https://create.roblox.com/docs/reference/engine/classes/TestService

Properties:
- Enabled: boolean  [read-only, not replicated]

Methods:
- :ListTests() -> Array
- :RegisterSuite(suiteName: string, options: Dictionary = nil) -> TestSuite
- :RegisterTest(testName: string, callback: Function, options: Dictionary = nil) -> TestCase
- :ResetTestRegistry() -> ()
- :RunTestsAsync(filter: Dictionary = nil) -> TestRunResult  [yields]

Events:
- TestRegistryChanged()

## TestSuite
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/TestSuite

Properties:
- SuiteName: string  [read-only, not replicated]
- TimeoutSec: double  [read-only, not replicated]

Methods:
- :GetTestTags() -> Array
- :RegisterTest(testName: string, callback: Function, options: Dictionary = nil) -> TestCase

## TextBox
Inherits GuiObject. https://create.roblox.com/docs/reference/engine/classes/TextBox

Properties:
- ClearTextOnFocus: boolean
- ContentText: string  [read-only, not replicated]
- CursorPosition: int
- Font: Enum.Font  [hidden, not replicated]
- FontFace: Datatype.Font
- FontSize: FontSize  [not replicated, deprecated]
- LineHeight: float
- MaxVisibleGraphemes: int
- MultiLine: boolean
- OpenTypeFeatures: string
- OpenTypeFeaturesError: string  [read-only, not replicated]
- PlaceholderColor3: Color3
- PlaceholderText: string
- RichText: boolean
- SelectionStart: int
- ShowNativeInput: boolean
- Text: string
- TextBounds: Vector2  [read-only, not replicated]
- TextColor: BrickColor  [hidden, not replicated, deprecated]
- TextColor3: Color3
- TextDirection: TextDirection
- TextEditable: boolean
- TextFits: boolean  [read-only, not replicated]
- TextScaled: boolean
- TextSize: float
- TextStrokeColor3: Color3
- TextStrokeTransparency: float
- TextTransparency: float
- TextTruncate: TextTruncate
- TextWrap: boolean  [not replicated, deprecated]
- TextWrapped: boolean
- TextXAlignment: TextXAlignment
- TextYAlignment: TextYAlignment

Methods:
- :CaptureFocus() -> ()
- :IsFocused() -> boolean
- :ReleaseFocus(submitted: boolean = false) -> ()

Events:
- Focused()
- FocusLost(enterPressed: boolean, inputThatCausedFocusLoss: InputObject)
- ReturnPressedFromOnScreenKeyboard()

## TextBoxService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/TextBoxService

## TextButton
Inherits GuiButton. https://create.roblox.com/docs/reference/engine/classes/TextButton

Properties:
- ContentText: string  [read-only, not replicated]
- Font: Enum.Font  [hidden, not replicated]
- FontFace: Datatype.Font
- FontSize: FontSize  [not replicated, deprecated]
- LineHeight: float
- LocalizedText: string  [hidden, read-only, not replicated]
- MaxVisibleGraphemes: int
- OpenTypeFeatures: string
- OpenTypeFeaturesError: string  [read-only, not replicated]
- RichText: boolean
- Text: string
- TextBounds: Vector2  [read-only, not replicated]
- TextColor: BrickColor  [hidden, not replicated, deprecated]
- TextColor3: Color3
- TextDirection: TextDirection
- TextFits: boolean  [read-only, not replicated]
- TextScaled: boolean
- TextSize: float
- TextStrokeColor3: Color3
- TextStrokeTransparency: float
- TextTransparency: float
- TextTruncate: TextTruncate
- TextWrap: boolean  [not replicated, deprecated]
- TextWrapped: boolean
- TextXAlignment: TextXAlignment
- TextYAlignment: TextYAlignment

## TextChannel
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/TextChannel

Properties:
- DirectChatRequester: Player  [read-only, not replicated]

Methods:
- :AddUserAsync(userId: User) -> Tuple  [yields]
- :DisplaySystemMessage(systemMessage: string, metadata: string) -> TextChatMessage
- :SendAsync(message: string, metadata: string) -> TextChatMessage  [yields]
- :SetDirectChatRequester(requester: Player) -> ()

Events:
- MessageReceived(incomingMessage: TextChatMessage)

Callbacks:
- OnIncomingMessage(message: TextChatMessage) -> Tuple
- ShouldDeliverCallback(message: TextChatMessage, textSource: TextSource) -> Tuple

## TextChannelWindow
Inherits GuiObject. https://create.roblox.com/docs/reference/engine/classes/TextChannelWindow

Properties:
- Target: TextChannel
- FontFace: Datatype.Font
- UseDefaultFont: boolean

## TextChatCommand
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/TextChatCommand

Properties:
- MatchMode: TextChatCommandMatchMode
- AutocompleteVisible: boolean
- DeliverMessage: boolean
- Enabled: boolean
- PrimaryAlias: string
- SecondaryAlias: string

Events:
- Triggered(originTextSource: TextSource, unfilteredText: string)

## TextChatConfigurations
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/TextChatConfigurations

## TextChatMessage
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/TextChatMessage

Properties:
- BubbleChatMessageProperties: BubbleChatMessageProperties
- ChatWindowMessageProperties: ChatWindowMessageProperties
- MessageId: string
- Metadata: string
- PrefixText: string
- Status: TextChatMessageStatus
- Text: string
- TextChannel: TextChannel
- TextSource: TextSource
- Timestamp: DateTime
- Translation: string

## TextChatMessageProperties
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/TextChatMessageProperties

Properties:
- PrefixText: string
- Text: string
- Translation: string

## TextChatService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/TextChatService

Properties:
- ChatTranslationEnabled: boolean  [not replicated]
- ChatVersion: ChatVersion  [write: RobloxScript only]
- CreateDefaultCommands: boolean
- CreateDefaultTextChannels: boolean
- PlatformIntegratedChat: RolloutState  [RobloxScript only]

Methods:
- :CanUserChatAsync(userId: User) -> boolean  [yields]
- :CanUsersChatAsync(userIdFrom: User, userIdTo: User) -> boolean  [yields]
- :CanUsersDirectChatAsync(requesterUserId: User, userIds: Array) -> Array  [yields]
- :DisplayBubble(partOrCharacter: Instance, message: string) -> ()
- :GetChatGroupsAsync(players: Instances) -> Array  [yields]

Events:
- BubbleDisplayed(partOrCharacter: Instance, textChatMessage: TextChatMessage)
- MessageReceived(textChatMessage: TextChatMessage)
- SendingMessage(textChatMessage: TextChatMessage)

Callbacks:
- OnBubbleAdded(message: TextChatMessage, adornee: Instance) -> Tuple
- OnChatWindowAdded(message: TextChatMessage) -> Tuple
- OnIncomingMessage(message: TextChatMessage) -> Tuple

## TextFilterResult
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/TextFilterResult

Methods:
- :GetChatForUserAsync(toUserId: int64) -> string  [yields, deprecated]
- :GetNonChatStringForBroadcastAsync() -> string  [yields]
- :GetNonChatStringForUserAsync(toUserId: int64) -> string  [yields]

## TextFilterTranslatedResult
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/TextFilterTranslatedResult

Properties:
- SourceLanguage: string  [read-only, not replicated]
- SourceText: TextFilterResult  [read-only, not replicated]

Methods:
- :GetTranslationForLocale(locale: string) -> TextFilterResult
- :GetTranslations() -> Dictionary

## TextGenerator
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/TextGenerator

Properties:
- Seed: int
- SystemPrompt: string
- Temperature: float
- TopP: float

Methods:
- :GenerateTextAsync(request: Dictionary) -> Dictionary  [yields]

## TextLabel
Inherits GuiLabel. https://create.roblox.com/docs/reference/engine/classes/TextLabel

Properties:
- ContentText: string  [read-only, not replicated]
- Font: Enum.Font  [hidden, not replicated]
- FontFace: Datatype.Font
- FontSize: FontSize  [not replicated, deprecated]
- LineHeight: float
- LocalizedText: string  [hidden, read-only, not replicated]
- MaxVisibleGraphemes: int
- OpenTypeFeatures: string
- OpenTypeFeaturesError: string  [read-only, not replicated]
- RichText: boolean
- Text: string
- TextBounds: Vector2  [read-only, not replicated]
- TextColor: BrickColor  [hidden, not replicated, deprecated]
- TextColor3: Color3
- TextDirection: TextDirection
- TextFits: boolean  [read-only, not replicated]
- TextScaled: boolean
- TextSize: float
- TextStrokeColor3: Color3
- TextStrokeTransparency: float
- TextTransparency: float
- TextTruncate: TextTruncate
- TextWrap: boolean  [not replicated, deprecated]
- TextWrapped: boolean
- TextXAlignment: TextXAlignment
- TextYAlignment: TextYAlignment

## TextService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/TextService

Methods:
- :FilterAndTranslateStringAsync(stringToFilter: string, fromUserId: int64, targetLocales: Array, textContext: TextFilterContext = PrivateChat) -> TextFilterTranslatedResult  [yields]
- :FilterStringAsync(stringToFilter: string, fromUserId: int64, textContext: TextFilterContext = PrivateChat) -> TextFilterResult  [yields]
- :GetFamilyInfoAsync(assetId: ContentId) -> Dictionary  [yields]
- :GetTextBoundsAsync(params: GetTextBoundsParams) -> Vector2  [yields]
- :GetTextSize(string: string, fontSize: int, font: Enum.Font, frameSize: Vector2) -> Vector2
- :GetTextSizeOffsetAsync(fontSize: int, font: Datatype.Font) -> float  [yields]

## TextSource
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/TextSource

Properties:
- CanSend: boolean
- UserId: int64  [read-only, not replicated]

## Texture
Inherits Decal. https://create.roblox.com/docs/reference/engine/classes/Texture

Properties:
- OffsetStudsU: float
- OffsetStudsV: float
- StudsPerTileU: float
- StudsPerTileV: float

## TimerService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/TimerService

## Tool
Inherits BackpackItem. https://create.roblox.com/docs/reference/engine/classes/Tool

Properties:
- CanBeDropped: boolean
- Enabled: boolean
- Grip: CFrame
- GripForward: Vector3  [hidden, not replicated]
- GripPos: Vector3  [hidden, not replicated]
- GripRight: Vector3  [hidden, not replicated]
- GripUp: Vector3  [hidden, not replicated]
- ManualActivationOnly: boolean
- RequiresHandle: boolean
- ToolTip: string

Methods:
- :Activate() -> ()
- :Deactivate() -> ()

Events:
- Activated()
- Deactivated()
- Equipped(mouse: Mouse)
- Unequipped()

## Torque
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/Torque

Properties:
- RelativeTo: ActuatorRelativeTo
- Torque: Vector3

## TorsionSpringConstraint
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/TorsionSpringConstraint

Properties:
- Coils: float
- CurrentAngle: float  [read-only, not replicated]
- Damping: float
- LimitEnabled: boolean  [hidden, deprecated]
- LimitsEnabled: boolean
- MaxAngle: float
- MaxTorque: float
- Radius: float
- Restitution: float
- Stiffness: float

## TotalCountTimeIntervalItem
Inherits StatsItem. not creatable. https://create.roblox.com/docs/reference/engine/classes/TotalCountTimeIntervalItem

## TouchInputService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/TouchInputService

## TouchTransmitter
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/TouchTransmitter

## Trail
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Trail

Properties:
- Attachment0: Attachment
- Attachment1: Attachment
- Brightness: float
- Color: ColorSequence
- Enabled: boolean
- FaceCamera: boolean
- Lifetime: float
- LightEmission: float
- LightInfluence: float
- LocalTransparencyModifier: float  [hidden, not replicated]
- MaxLength: float
- MinLength: float
- Texture: ContentId
- TextureContent: Content
- TextureLength: float
- TextureMode: TextureMode
- Transparency: NumberSequence
- WidthScale: NumberSequence

Methods:
- :Clear() -> ()

## Translator
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/Translator

Properties:
- LocaleId: string  [read-only, not replicated]

Methods:
- :FormatByKey(key: string, args: Variant) -> string
- :Translate(context: Instance, text: string) -> string

## TremoloSoundEffect
Inherits SoundEffect. https://create.roblox.com/docs/reference/engine/classes/TremoloSoundEffect

Properties:
- Depth: float
- Duty: float
- Frequency: float

## TriangleMeshPart
Inherits BasePart. not creatable. https://create.roblox.com/docs/reference/engine/classes/TriangleMeshPart

Properties:
- CollisionFidelity: CollisionFidelity  [not replicated]
- CollisionPrecision: float  [not replicated, write: Plugin only]
- FluidFidelity: FluidFidelity  [not replicated]
- MeshSize: Vector3  [read-only, not replicated]

## TrussPart
Inherits BasePart. https://create.roblox.com/docs/reference/engine/classes/TrussPart

Properties:
- Style: Style  [not replicated]

## Tween
Inherits TweenBase. https://create.roblox.com/docs/reference/engine/classes/Tween

Properties:
- Instance: Instance  [read-only, not replicated]
- TweenInfo: TweenInfo  [read-only, not replicated]

## TweenBase
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/TweenBase

Properties:
- PlaybackState: PlaybackState  [read-only, not replicated]

Methods:
- :Cancel() -> ()
- :Pause() -> ()
- :Play() -> ()

Events:
- Completed(playbackState: PlaybackState)

## TweenService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/TweenService

Methods:
- :Create(instance: Instance, tweenInfo: TweenInfo, propertyTable: Dictionary) -> Tween
- :GetValue(alpha: float, easingStyle: EasingStyle, easingDirection: EasingDirection) -> float
- :SmoothDamp(current: Variant, target: Variant, velocity: Variant, smoothTime: float, maxSpeed: float?, dt: float?) -> Tuple

## UIAspectRatioConstraint
Inherits UIConstraint. https://create.roblox.com/docs/reference/engine/classes/UIAspectRatioConstraint

Properties:
- AspectRatio: float
- AspectType: AspectType
- DominantAxis: DominantAxis

## UIBase
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/UIBase

## UIBlur
Inherits UIComponent. https://create.roblox.com/docs/reference/engine/classes/UIBlur

Properties:
- Color: Color3
- Enabled: boolean
- Strength: UIBlurStrength
- Transparency: float

## UIComponent
Inherits UIBase. not creatable. https://create.roblox.com/docs/reference/engine/classes/UIComponent

## UIConstraint
Inherits UIComponent. not creatable. https://create.roblox.com/docs/reference/engine/classes/UIConstraint

## UICorner
Inherits UIComponent. https://create.roblox.com/docs/reference/engine/classes/UICorner

Properties:
- BottomLeftRadius: UDim
- BottomRightRadius: UDim
- CornerRadius: UDim  [not replicated]
- TopLeftRadius: UDim
- TopRightRadius: UDim

## UIDragDetector
Inherits UIComponent. https://create.roblox.com/docs/reference/engine/classes/UIDragDetector

Properties:
- ActivatedCursorIcon: ContentId
- ActivatedCursorIconContent: Content
- BoundingBehavior: UIDragDetectorBoundingBehavior
- BoundingUI: GuiBase2d
- CursorIcon: ContentId
- CursorIconContent: Content
- DragAxis: Vector2
- DragRelativity: UIDragDetectorDragRelativity
- DragRotation: float
- DragSpace: UIDragDetectorDragSpace
- DragStyle: UIDragDetectorDragStyle
- DragUDim2: UDim2
- Enabled: boolean
- MaxDragAngle: float
- MaxDragTranslation: UDim2
- MinDragAngle: float
- MinDragTranslation: UDim2
- ReferenceUIInstance: GuiObject
- ResponseStyle: UIDragDetectorResponseStyle
- SelectionModeDragSpeed: UDim2
- SelectionModeRotateSpeed: float
- UIDragSpeedAxisMapping: UIDragSpeedAxisMapping

Methods:
- :AddConstraintFunction(priority: int, function: Function) -> RBXScriptConnection
- :GetReferencePosition() -> UDim2
- :GetReferenceRotation() -> float
- :SetDragStyleFunction(function: Function) -> ()

Events:
- DragContinue(inputPosition: Vector2)
- DragEnd(inputPosition: Vector2)
- DragStart(inputPosition: Vector2)

## UIFlexItem
Inherits UIComponent. https://create.roblox.com/docs/reference/engine/classes/UIFlexItem

Properties:
- FlexMode: UIFlexMode
- GrowRatio: float
- ItemLineAlignment: ItemLineAlignment
- ShrinkRatio: float

## UIGradient
Inherits UIComponent. https://create.roblox.com/docs/reference/engine/classes/UIGradient

Properties:
- Color: ColorSequence
- Enabled: boolean
- Offset: Vector2
- Rotation: float
- Scale: float
- TileMode: GradientTileMode
- Transparency: NumberSequence
- Type: GradientType

## UIGridLayout
Inherits UIGridStyleLayout. https://create.roblox.com/docs/reference/engine/classes/UIGridLayout

Properties:
- AbsoluteCellCount: Vector2  [read-only, not replicated]
- AbsoluteCellSize: Vector2  [read-only, not replicated]
- CellPadding: UDim2
- CellSize: UDim2
- FillDirectionMaxCells: int
- StartCorner: StartCorner

## UIGridStyleLayout
Inherits UILayout. not creatable. https://create.roblox.com/docs/reference/engine/classes/UIGridStyleLayout

Properties:
- AbsoluteContentSize: Vector2  [read-only, not replicated]
- FillDirection: FillDirection
- HorizontalAlignment: HorizontalAlignment
- SortOrder: SortOrder
- VerticalAlignment: VerticalAlignment

Methods:
- :ApplyLayout() -> ()  [deprecated]
- :SetCustomSortFunction(function: Function = nil) -> ()  [deprecated]

## UILayout
Inherits UIComponent. not creatable. https://create.roblox.com/docs/reference/engine/classes/UILayout

## UIListLayout
Inherits UIGridStyleLayout. https://create.roblox.com/docs/reference/engine/classes/UIListLayout

Properties:
- HorizontalFlex: UIFlexAlignment
- ItemLineAlignment: ItemLineAlignment
- Padding: UDim
- VerticalFlex: UIFlexAlignment
- Wraps: boolean

## UIPadding
Inherits UIComponent. https://create.roblox.com/docs/reference/engine/classes/UIPadding

Properties:
- PaddingBottom: UDim
- PaddingLeft: UDim
- PaddingRight: UDim
- PaddingTop: UDim

## UIPageLayout
Inherits UIGridStyleLayout. https://create.roblox.com/docs/reference/engine/classes/UIPageLayout

Properties:
- Animated: boolean
- Circular: boolean
- CurrentPage: GuiObject  [read-only, not replicated]
- EasingDirection: EasingDirection
- EasingStyle: EasingStyle
- GamepadInputEnabled: boolean
- Padding: UDim
- ScrollWheelInputEnabled: boolean
- TouchInputEnabled: boolean
- TweenTime: float

Methods:
- :JumpTo(page: Instance) -> ()
- :JumpToIndex(index: int) -> ()
- :Next() -> ()
- :Previous() -> ()

Events:
- PageEnter(page: Instance)
- PageLeave(page: Instance)
- Stopped(currentPage: Instance)

## UIScale
Inherits UIComponent. https://create.roblox.com/docs/reference/engine/classes/UIScale

Properties:
- Scale: float

## UIShadow
Inherits UIComponent. https://create.roblox.com/docs/reference/engine/classes/UIShadow

Properties:
- BlurRadius: UDim
- Color: Color3
- Enabled: boolean
- Inset: boolean
- Mode: ApplyShadowMode
- Offset: UDim2
- ShowBehindParent: boolean
- Spread: UDim2
- Transparency: float
- ZIndex: int

## UISizeConstraint
Inherits UIConstraint. https://create.roblox.com/docs/reference/engine/classes/UISizeConstraint

Properties:
- MaxSize: Vector2
- MinSize: Vector2

## UIStroke
Inherits UIComponent. https://create.roblox.com/docs/reference/engine/classes/UIStroke

Properties:
- ApplyStrokeMode: ApplyStrokeMode
- BorderOffset: UDim
- BorderStrokePosition: BorderStrokePosition
- Color: Color3
- Enabled: boolean
- LineJoinMode: LineJoinMode
- StrokeSizingMode: StrokeSizingMode
- Thickness: float
- Transparency: float
- ZIndex: int

## UITableLayout
Inherits UIGridStyleLayout. https://create.roblox.com/docs/reference/engine/classes/UITableLayout

Properties:
- FillEmptySpaceColumns: boolean
- FillEmptySpaceRows: boolean
- MajorAxis: TableMajorAxis
- Padding: UDim2

## UITextSizeConstraint
Inherits UIConstraint. https://create.roblox.com/docs/reference/engine/classes/UITextSizeConstraint

Properties:
- MaxTextSize: int
- MinTextSize: int

## UnionOperation
Inherits PartOperation. https://create.roblox.com/docs/reference/engine/classes/UnionOperation

## UniqueIdLookupService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/UniqueIdLookupService

Methods:
- :GetOrCreateUniqueIdRemoteCommand(instance: Instance) -> string

## UniversalConstraint
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/UniversalConstraint

Properties:
- LimitsEnabled: boolean
- MaxAngle: float
- Radius: float
- Restitution: float

## UnreliableRemoteEvent
Inherits BaseRemoteEvent. https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent

Methods:
- :FireAllClients(arguments: Tuple) -> ()
- :FireClient(player: Player, arguments: Tuple) -> ()
- :FireServer(arguments: Tuple) -> ()

Events:
- OnClientEvent(arguments: Tuple)
- OnServerEvent(player: Player, arguments: Tuple)

## UserGameSettings
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/UserGameSettings

Properties:
- AllTutorialsDisabled: boolean  [RobloxScript only]
- BadgeVisible: boolean  [RobloxScript only]
- CameraMode: CustomCameraMode  [RobloxScript only]
- ChatVisible: boolean  [RobloxScript only]
- ComputerCameraMovementMode: ComputerCameraMovementMode
- ComputerMovementMode: ComputerMovementMode
- ControlMode: ControlMode
- Fullscreen: boolean  [RobloxScript only]
- GamepadCameraSensitivity: float
- GraphicsOptimizationMode: GraphicsOptimizationMode  [RobloxScript only]
- GraphicsQualityLevel: int  [RobloxScript only]
- HasEverUsedVR: boolean  [RobloxScript only]
- MasterVolume: float  [RobloxScript only]
- MasterVolumeStudio: float  [RobloxScript only]
- MaxQualityEnabled: boolean  [RobloxScript only]
- MouseSensitivity: float
- OnboardingsCompleted: string  [RobloxScript only]
- PartyVoiceVolume: float  [RobloxScript only]
- PeoplePageLayout: PeoplePageLayout  [RobloxScript only]
- PlayerListVisible: boolean  [RobloxScript only]
- PlayerNamesEnabled: boolean  [RobloxScript only]
- RCCProfilerRecordFrameRate: int
- RCCProfilerRecordTimeFrame: int
- RotationType: RotationType
- SavedQualityLevel: SavedQualitySetting
- StartMaximized: boolean  [not replicated, not scriptable, RobloxScript only]
- StartScreenPosition: Vector2  [not replicated, not scriptable, RobloxScript only]
- StartScreenSize: Vector2  [not replicated, not scriptable, RobloxScript only]
- TouchCameraMovementMode: TouchCameraMovementMode
- TouchMovementMode: TouchMovementMode
- UsedCoreGuiIsVisibleToggle: boolean  [RobloxScript only]
- UsedCustomGuiIsVisibleToggle: boolean  [RobloxScript only]
- UsedHideHudShortcut: boolean  [RobloxScript only]
- VignetteEnabled: boolean  [write: RobloxScript only]
- VoiceChatVolume: float  [RobloxScript only]
- VREnabled: boolean  [RobloxScript only]
- VRRotationIntensity: int  [RobloxScript only]
- VRSmoothRotationEnabled: boolean  [write: RobloxScript only]

Methods:
- :GetCameraYInvertValue() -> int
- :GetOnboardingCompleted(onboardingId: string) -> boolean
- :InFullScreen() -> boolean
- :InStudioMode() -> boolean
- :SetCameraYInvertVisible() -> ()
- :SetGamepadCameraSensitivityVisible() -> ()
- :SetOnboardingCompleted(onboardingId: string) -> ()

Events:
- FullscreenChanged(isFullscreen: boolean)
- StudioModeChanged(isStudioMode: boolean)

## UserInputService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/UserInputService

Properties:
- AccelerometerEnabled: boolean  [read-only, not replicated]
- GamepadEnabled: boolean  [read-only, not replicated]
- GyroscopeEnabled: boolean  [read-only, not replicated]
- KeyboardEnabled: boolean  [read-only, not replicated]
- ModalEnabled: boolean  [deprecated]
- MouseBehavior: MouseBehavior
- MouseDeltaSensitivity: float  [not replicated]
- MouseEnabled: boolean  [read-only, not replicated]
- MouseIcon: ContentId
- MouseIconContent: Content
- MouseIconEnabled: boolean
- OnScreenKeyboardPosition: Vector2  [read-only, not replicated]
- OnScreenKeyboardSize: Vector2  [read-only, not replicated]
- OnScreenKeyboardVisible: boolean  [read-only, not replicated]
- PreferredInput: PreferredInput  [read-only, not replicated]
- TouchEnabled: boolean  [read-only, not replicated]
- TouchScreenEnabled: boolean  [read-only, not replicated, RobloxScript only]
- UserHeadCFrame: CFrame  [read-only, not replicated, deprecated]
- VREnabled: boolean  [read-only, not replicated]

Methods:
- :CreateVirtualInput(target: Instance? = nil) -> Object
- :GamepadSupports(gamepadNum: UserInputType, gamepadKeyCode: KeyCode) -> boolean
- :GetConnectedGamepads() -> Array
- :GetDeviceAcceleration() -> InputObject
- :GetDeviceGravity() -> InputObject
- :GetDeviceRotation() -> Tuple
- :GetFocusedTextBox() -> TextBox
- :GetGamepadConnected(gamepadNum: UserInputType) -> boolean
- :GetGamepadState(gamepadNum: UserInputType) -> List<InputObject>
- :GetImageForKeyCode(keyCode: KeyCode) -> ContentId
- :GetKeysPressed() -> List<InputObject>
- :GetLastInputType() -> UserInputType
- :GetMouseButtonsPressed() -> List<InputObject>
- :GetMouseDelta() -> Vector2
- :GetMouseLocation() -> Vector2
- :GetNavigationGamepads() -> Array
- :GetStringForKeyCode(keyCode: KeyCode, format: KeyCodeStringFormat = Default) -> string
- :GetSupportedGamepadKeyCodes(gamepadNum: UserInputType) -> Array
- :GetUserCFrame(type: UserCFrame) -> CFrame  [deprecated]
- :IsGamepadButtonDown(gamepadNum: UserInputType, gamepadKeyCode: KeyCode) -> boolean
- :IsKeyDown(keyCode: KeyCode) -> boolean
- :IsMouseButtonPressed(mouseButton: UserInputType) -> boolean
- :IsNavigationGamepad(gamepadEnum: UserInputType) -> boolean
- :RecenterUserHeadCFrame() -> ()
- :SetNavigationGamepad(gamepadEnum: UserInputType, enabled: boolean) -> ()

Events:
- DeviceAccelerationChanged(acceleration: InputObject)
- DeviceGravityChanged(gravity: InputObject)
- DeviceRotationChanged(rotation: InputObject, cframe: CFrame)
- GamepadConnected(gamepadNum: UserInputType)
- GamepadDisconnected(gamepadNum: UserInputType)
- InputBegan(input: InputObject, gameProcessedEvent: boolean)
- InputChanged(input: InputObject, gameProcessedEvent: boolean)
- InputEnded(input: InputObject, gameProcessedEvent: boolean)
- JumpRequest()
- LastInputTypeChanged(lastInputType: UserInputType)
- PointerAction(wheel: float, pan: Vector2, pinch: float, gameProcessedEvent: boolean)
- TextBoxFocused(textboxFocused: TextBox)
- TextBoxFocusReleased(textboxReleased: TextBox)
- TouchDrag(dragDirection: SwipeDirection, numberOfTouches: int, gameProcessedEvent: boolean)
- TouchEnded(touch: InputObject, gameProcessedEvent: boolean)
- TouchLongPress(touchPositions: Array, state: UserInputState, gameProcessedEvent: boolean)
- TouchMoved(touch: InputObject, gameProcessedEvent: boolean)
- TouchPan(touchPositions: Array, totalTranslation: Vector2, velocity: Vector2, state: UserInputState, gameProcessedEvent: boolean)
- TouchPinch(touchPositions: Array, scale: float, velocity: float, state: UserInputState, gameProcessedEvent: boolean)
- TouchRotate(touchPositions: Array, rotation: float, velocity: float, state: UserInputState, gameProcessedEvent: boolean)
- TouchStarted(touch: InputObject, gameProcessedEvent: boolean)
- TouchSwipe(swipeDirection: SwipeDirection, numberOfTouches: int, gameProcessedEvent: boolean)
- TouchTap(touchPositions: Array, gameProcessedEvent: boolean)
- TouchTapInWorld(position: Vector2, processedByUI: boolean)
- UserCFrameChanged(type: UserCFrame, value: CFrame)  [deprecated]
- WindowFocused()
- WindowFocusReleased()

## UserService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/UserService

Methods:
- :GetUserInfosByUserIdsAsync(userIds: Array) -> Array  [yields]
- :GetUserFromGlobalUserIdAsync(userId: int64) -> User  [yields]

## UserSettings
Inherits GenericSettings. not creatable. https://create.roblox.com/docs/reference/engine/classes/UserSettings

Methods:
- :IsUserFeatureEnabled(name: string) -> boolean
- :Reset() -> ()

## ValueBase
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/ValueBase
