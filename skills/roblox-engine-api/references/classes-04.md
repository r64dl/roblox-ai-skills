# Classes: PhysicsSettings to StarterPack

Generated from Roblox creator-docs (CC BY 4.0), Studio 0.751.0.7511598. Names, signatures and tags only.

## PhysicsSettings
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PhysicsSettings

Properties:
- AllowSleep: boolean  [Plugin only]
- AreAnchorsShown: boolean  [Plugin only]
- AreAssembliesShown: boolean  [Plugin only]
- AreAssemblyCentersOfMassShown: boolean  [RobloxScript only]
- AreAwakePartsHighlighted: boolean  [Plugin only]
- AreBodyTypesShown: boolean  [Plugin only]
- AreCollisionCostsShown: boolean  [RobloxScript only]
- AreConstraintForcesShownForSelectedOrHoveredInstances: boolean  [RobloxScript only]
- AreConstraintTorquesShownForSelectedOrHoveredInstances: boolean  [RobloxScript only]
- AreContactForcesShownForSelectedOrHoveredAssemblies: boolean  [RobloxScript only]
- AreContactIslandsShown: boolean  [Plugin only]
- AreContactPointsShown: boolean  [Plugin only]
- AreGravityForcesShownForSelectedOrHoveredAssemblies: boolean  [RobloxScript only]
- AreJointCoordinatesShown: boolean  [Plugin only]
- AreMagnitudesShownForDrawnForcesAndTorques: boolean  [RobloxScript only]
- AreMechanismsShown: boolean  [Plugin only]
- AreModelCoordsShown: boolean  [Plugin only]
- AreNonAnchorsShown: boolean  [Plugin only]
- AreOwnersShown: boolean  [Plugin only]
- ArePartCoordsShown: boolean  [Plugin only]
- AreRegionsShown: boolean  [Plugin only]
- AreSolverIslandsShown: boolean  [RobloxScript only]
- AreTerrainReplicationRegionsShown: boolean  [Plugin only]
- AreTimestepsShown: boolean  [RobloxScript only]
- AreUnalignedPartsShown: boolean  [Plugin only]
- AreWorldCoordsShown: boolean  [Plugin only]
- DisableCSGv2: boolean  [Plugin only]
- DisableCSGv3ForPlugins: boolean  [Plugin only]
- DrawConstraintsNetForce: boolean  [RobloxScript only]
- DrawContactsNetForce: boolean  [RobloxScript only]
- DrawShapecast: boolean  [Plugin only]
- DrawTotalNetForce: boolean  [RobloxScript only]
- EnableForceVisualizationSmoothing: boolean  [RobloxScript only]
- FluidForceDrawScale: float  [RobloxScript only]
- ForceCSGv2: boolean  [hidden, not replicated, Plugin only]
- ForceDrawScale: float  [RobloxScript only]
- ForceVisualizationSmoothingSteps: int  [RobloxScript only]
- IsInterpolationThrottleShown: boolean  [Plugin only]
- IsReceiveAgeShown: boolean  [Plugin only]
- IsTreeShown: boolean  [Plugin only]
- PhysicsEnvironmentalThrottle: EnviromentalPhysicsThrottle  [Plugin only]
- ShowDecompositionGeometry: boolean  [Plugin only]
- ShowFluidForcesForSelectedOrHoveredMechanisms: boolean  [RobloxScript only]
- ShowInstanceNamesForDrawnForcesAndTorques: boolean  [RobloxScript only]
- SolverConvergenceMetricType: SolverConvergenceMetricType  [RobloxScript only]
- SolverConvergenceVisualizationMode: SolverConvergenceVisualizationMode  [RobloxScript only]
- ThrottleAdjustTime: double  [Plugin only]
- TorqueDrawScale: float  [RobloxScript only]
- UseCSGv2: boolean  [Plugin only]

## PitchShiftSoundEffect
Inherits SoundEffect. https://create.roblox.com/docs/reference/engine/classes/PitchShiftSoundEffect

Properties:
- Octave: float

## PlaceSettings
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PlaceSettings

Methods:
- :GetActiveRollouts() -> Array
- :GetRolloutState(rolloutName: string) -> Variant
- :SetRolloutState(rolloutName: string, state: Variant) -> ()

## Plane
Inherits PlaneConstraint. deprecated. https://create.roblox.com/docs/reference/engine/classes/Plane

## PlaneConstraint
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/PlaneConstraint

## Platform
Inherits Part. not creatable. https://create.roblox.com/docs/reference/engine/classes/Platform

## Player
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Player

Properties:
- AccountAge: int  [read-only, not replicated]
- AgeChecked: AgeCheckStatus  [write: RobloxEngine only]
- AutoJumpEnabled: boolean
- CameraMaxZoomDistance: float
- CameraMinZoomDistance: float
- CameraMode: CameraMode
- CanLoadCharacterAppearance: boolean
- Character: Model
- CharacterAppearance: string  [deprecated]
- CharacterAppearanceId: int64
- DataComplexity: int  [hidden, read-only, not replicated, deprecated]
- DataReady: boolean  [hidden, read-only, not replicated, deprecated]
- DevCameraOcclusionMode: DevCameraOcclusionMode
- DevComputerCameraMode: DevComputerCameraMovementMode
- DevComputerMovementMode: DevComputerMovementMode
- DevEnableMouseLock: boolean
- DeviceTrustLevel: PlayerDeviceTrustLevel  [read-only, not replicated]
- DevTouchCameraMode: DevTouchCameraMovementMode
- DevTouchMovementMode: DevTouchMovementMode
- DisplayName: string
- FollowUserId: int64  [read-only, not replicated]
- FrustumStreaming: FrustumStreamingMode
- GameplayPaused: boolean  [hidden, write: NotAccessible only]
- HasRobloxSubscription: boolean  [write: RobloxEngine only]
- HasVerifiedBadge: boolean
- HealthDisplayDistance: float
- InputLatency: int  [RobloxEngine only]
- LocaleId: string  [hidden, read-only, not replicated]
- MembershipType: MembershipType  [read-only, not replicated]
- NameDisplayDistance: float
- Neutral: boolean
- PartyId: string  [hidden, not replicated, write: RobloxEngine only]
- Presence: PlayerPresence  [write: RobloxEngine only]
- ReplicationFocus: Instance
- RespawnLocation: SpawnLocation
- Team: Team  [not replicated]
- TeamColor: BrickColor
- ThirdPartyTextChatRestrictionStatus: ChatRestrictionStatus  [read-only, not replicated, RobloxScript only]
- User: User  [write: RobloxEngine only]
- UserId: int64
- userId: int64  [deprecated]

Methods:
- :AddReplicationFocus(part: BasePart) -> ()
- :ClearCachedAvatarAppearance() -> ()
- :ClearCharacterAppearance() -> ()
- :DistanceFromCharacter(point: Vector3) -> float
- :GetCameraState() -> CameraState
- :GetFriendsInServerAsync() -> List<Player>  [yields]
- :GetFriendsInUniverseAsync() -> Array  [yields]
- :GetFriendsOnline(maxFriends: int = 200) -> Array  [yields, deprecated]
- :GetFriendsOnlineAsync(maxFriends: int = 200) -> Array  [yields]
- :GetFriendsWhoPlayedAsync() -> Array  [yields]
- :GetJoinData() -> Dictionary
- :GetMouse() -> Mouse
- :GetNetworkPing() -> float
- :GetRankInGroup(groupId: int64) -> int  [yields, deprecated]
- :GetRankInGroupAsync(groupId: int64) -> int  [yields, deprecated]
- :GetRoleInGroup(groupId: int64) -> string  [yields, deprecated]
- :GetRoleInGroupAsync(groupId: int64) -> string  [yields, deprecated]
- :HasAppearanceLoaded() -> boolean
- :IsBestFriendsWith(userId: User) -> boolean  [yields, deprecated]
- :IsFriendsWith(userId: User) -> boolean  [yields, deprecated]
- :isFriendsWith(userId: User) -> boolean  [yields, deprecated]
- :IsFriendsWithAsync(userId: User) -> boolean  [yields]
- :IsInGroup(groupId: int64) -> boolean  [yields, deprecated]
- :IsInGroupAsync(groupId: int64) -> boolean  [yields]
- :IsVerified(level: VerifiedLevel = Low) -> boolean
- :Kick(message: string) -> ()
- :LoadBoolean(key: string) -> boolean  [deprecated]
- :loadBoolean(key: string) -> boolean  [deprecated]
- :LoadCharacter() -> ()  [yields, deprecated]
- :LoadCharacterAppearance(assetInstance: Instance) -> ()  [deprecated]
- :LoadCharacterAsync() -> ()  [yields]
- :LoadCharacterWithAvatarRulesAsync(avatarRules: AvatarRules | { [string]: any }) -> ()  [yields]
- :LoadCharacterWithHumanoidDescription(humanoidDescription: HumanoidDescription, assetTypeVerification: AssetTypeVerification = Default) -> ()  [yields, deprecated]
- :LoadCharacterWithHumanoidDescriptionAsync(humanoidDescription: HumanoidDescription, assetTypeVerification: AssetTypeVerification = Default) -> ()  [yields]
- :LoadInstance(key: string) -> Instance  [deprecated]
- :loadInstance(key: string) -> Instance  [deprecated]
- :LoadNumber(key: string) -> double  [deprecated]
- :loadNumber(key: string) -> double  [deprecated]
- :LoadString(key: string) -> string  [deprecated]
- :loadString(key: string) -> string  [deprecated]
- :Move(walkDirection: Vector3, relativeToCamera: boolean = false) -> ()
- :PromptAgeCheck() -> ()
- :RemoveReplicationFocus(part: BasePart) -> ()
- :RequestStreamAroundAsync(position: Vector3, timeOut: double = 0) -> ()  [yields]
- :SaveBoolean(key: string, value: boolean) -> ()  [deprecated]
- :saveBoolean(key: string, value: boolean) -> ()  [deprecated]
- :SaveInstance(key: string, value: Instance) -> ()  [deprecated]
- :saveInstance(key: string, value: Instance) -> ()  [deprecated]
- :SaveNumber(key: string, value: double) -> ()  [deprecated]
- :saveNumber(key: string, value: double) -> ()  [deprecated]
- :SaveString(key: string, value: string) -> ()  [deprecated]
- :saveString(key: string, value: string) -> ()  [deprecated]
- :SetAccountAge(accountAge: int) -> ()  [Plugin only]
- :SetSuperSafeChat(value: boolean) -> ()  [Plugin only]
- :WaitForDataReady() -> boolean  [yields, deprecated]
- :waitForDataReady() -> boolean  [yields, deprecated]

Events:
- CharacterAdded(character: Model)
- CharacterAppearanceLoaded(character: Model)
- CharacterRemoving(character: Model)
- Chatted(message: string, recipient: Player)
- Idled(time: double)
- OnTeleport(teleportState: TeleportState, placeId: int64, spawnName: string)

## PlayerGui
Inherits BasePlayerGui. not creatable. https://create.roblox.com/docs/reference/engine/classes/PlayerGui

Properties:
- CurrentScreenOrientation: ScreenOrientation  [read-only, not replicated]
- ScreenOrientation: ScreenOrientation
- SelectionImageObject: GuiObject

Methods:
- :GetTopbarTransparency() -> float  [deprecated]
- :SetTopbarTransparency(transparency: float) -> ()  [deprecated]

Events:
- TopbarTransparencyChangedSignal(transparency: float)  [deprecated]

## PlayerListConfiguration
Inherits BaseCoreGuiConfiguration. not creatable. https://create.roblox.com/docs/reference/engine/classes/PlayerListConfiguration

Properties:
- Open: boolean

## PlayerMouse
Inherits Mouse. not creatable. https://create.roblox.com/docs/reference/engine/classes/PlayerMouse

## Players
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/Players

Properties:
- BanningEnabled: boolean
- BubbleChat: boolean  [read-only, not replicated]
- CharacterAutoLoads: boolean  [not replicated]
- ClassicChat: boolean  [read-only, not replicated]
- LocalPlayer: Player  [read-only, not replicated]
- localPlayer: Player  [hidden, read-only, not replicated, deprecated]
- MaxPlayers: int  [read-only, not replicated]
- NumPlayers: int  [read-only, not replicated, deprecated]
- numPlayers: int  [hidden, read-only, not replicated, deprecated]
- PreferredPlayers: int  [read-only, not replicated]
- RespawnTime: float
- UseStrafingAnimations: boolean

Methods:
- :BanAsync(config: BanConfigType) -> ()  [yields]
- :Chat(message: string) -> ()  [Plugin only]
- :CreateHumanoidModelFromDescription(description: HumanoidDescription, rigType: HumanoidRigType, assetTypeVerification: AssetTypeVerification = Default) -> Model  [yields, deprecated]
- :CreateHumanoidModelFromDescriptionAsync(description: HumanoidDescription, rigType: HumanoidRigType, assetTypeVerification: AssetTypeVerification = Default) -> Model  [yields]
- :CreateHumanoidModelFromUserId(userId: User) -> Model  [yields, deprecated]
- :CreateHumanoidModelFromUserIdAsync(userId: User) -> Model  [yields]
- :GetBanHistoryAsync(userId: User) -> BanHistoryPages  [yields]
- :GetCharacterAppearanceAsync(userId: User) -> Model  [yields, deprecated]
- :GetCharacterAppearanceInfoAsync(userId: User) -> Dictionary  [yields]
- :GetFriendsAsync(userId: User) -> FriendPages  [yields]
- :GetHumanoidDescriptionFromOutfitId(outfitId: int64) -> HumanoidDescription  [yields, deprecated]
- :GetHumanoidDescriptionFromOutfitIdAsync(outfitId: int64) -> HumanoidDescription  [yields]
- :GetHumanoidDescriptionFromUserId(userId: User) -> HumanoidDescription  [yields, deprecated]
- :GetHumanoidDescriptionFromUserIdAsync(userId: User) -> HumanoidDescription  [yields]
- :GetNameFromUserIdAsync(userId: User) -> string  [yields]
- :GetPlayerByUserId(userId: User) -> Player
- :GetPlayerFromCharacter(character: Model) -> Player
- :GetPlayers() -> List<Player>
- :getPlayers() -> List<Player>  [deprecated]
- :GetProfileConfigurationFromUserIdAsync(userId: User) -> ProfileConfiguration  [yields]
- :GetUserIdFromNameAsync(userName: string) -> int64  [yields]
- :GetUserThumbnailAsync(userId: User, thumbnailType: ThumbnailType, thumbnailSize: ThumbnailSize) -> Tuple  [yields]
- :playerFromCharacter(character: Model) -> Player  [deprecated]
- :players() -> List<Player>  [deprecated]
- :SetChatStyle(style: ChatStyle = Classic) -> ()  [Plugin only]
- :TeamChat(message: string) -> ()  [Plugin only]
- :UnbanAsync(config: UnbanConfigType) -> ()  [yields]

Events:
- PlayerAdded(player: Player)
- PlayerMembershipChanged(player: Player)
- PlayerRemoving(player: Player, reason: PlayerExitReason)
- UserSubscriptionStatusChanged(user: Player, subscriptionId: string)

## PlayerScripts
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/PlayerScripts

Methods:
- :ClearComputerCameraMovementModes() -> ()
- :ClearComputerMovementModes() -> ()
- :ClearTouchCameraMovementModes() -> ()
- :ClearTouchMovementModes() -> ()
- :RegisterComputerCameraMovementMode(cameraMovementMode: ComputerCameraMovementMode) -> ()
- :RegisterComputerMovementMode(movementMode: ComputerMovementMode) -> ()
- :RegisterTouchCameraMovementMode(cameraMovementMode: TouchCameraMovementMode) -> ()
- :RegisterTouchMovementMode(movementMode: TouchMovementMode) -> ()

## PlayerViewService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PlayerViewService

Methods:
- :GetDeviceCameraCFrame(player: Player = nil) -> CFrame

## Plugin
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/Plugin

Properties:
- CollisionEnabled: boolean  [read-only, not replicated]
- DisableUIDragDetectorDrags: boolean  [RobloxScript only]
- GridSize: float  [read-only, not replicated]
- IsDebuggable: boolean  [RobloxScript only]

Methods:
- :Activate(exclusiveMouse: boolean) -> ()  [Plugin only]
- :CreateDockWidgetPluginGui(pluginGuiId: string, dockWidgetPluginGuiInfo: DockWidgetPluginGuiInfo) -> DockWidgetPluginGui  [yields, deprecated, Plugin only]
- :CreateDockWidgetPluginGuiAsync(pluginGuiId: string, dockWidgetPluginGuiInfo: DockWidgetPluginGuiInfo) -> DockWidgetPluginGui  [yields, Plugin only]
- :CreatePluginAction(actionId: string, text: string, statusTip: string, iconName: string, allowBinding: boolean = true) -> PluginAction  [Plugin only]
- :CreatePluginMenu(id: string, title: string, icon: string) -> PluginMenu  [Plugin only]
- :CreateToolbar(name: string) -> PluginToolbar  [Plugin only]
- :Deactivate() -> ()  [Plugin only]
- :GetJoinMode() -> JointCreationMode  [Plugin only]
- :GetMouse() -> PluginMouse  [Plugin only]
- :GetSelectedRibbonTool() -> RibbonTool  [Plugin only]
- :GetSetting(key: string) -> Variant  [Plugin only]
- :GetStudioUserId() -> int64  [deprecated, Plugin only]
- :ImportFbxAnimation(rigModel: Instance, isR15: boolean = true) -> Instance  [yields, deprecated, Plugin only]
- :ImportFbxAnimationAsync(rigModel: Instance, isR15: boolean = true) -> Instance  [yields, Plugin only]
- :ImportFbxRig(isR15: boolean = true) -> Instance  [yields, deprecated, Plugin only]
- :ImportFbxRigAsync(isR15: boolean = true) -> Instance  [yields, Plugin only]
- :Intersect(objects: Instances) -> Instance  [Plugin only]
- :IsActivated() -> boolean  [Plugin only]
- :IsActivatedWithExclusiveMouse() -> boolean  [Plugin only]
- :Negate(objects: Instances) -> Instances  [Plugin only]
- :OpenScript(script: LuaSourceContainer, lineNumber: int = 1) -> ()  [deprecated, Plugin only]
- :OpenWikiPage(url: string) -> ()  [Plugin only]
- :PromptForExistingAssetId(assetType: string) -> int64  [yields, Plugin only]
- :PromptForExistingAssetIdAsync(assetType: string) -> int64  [yields, Plugin only]
- :PromptSaveSelection(suggestedFileName: string) -> boolean  [yields, deprecated, Plugin only]
- :PromptSaveSelectionAsync(suggestedFileName: string) -> boolean  [yields, Plugin only]
- :SaveSelectedToRoblox() -> ()  [Plugin only]
- :SelectRibbonTool(tool: RibbonTool, position: UDim2) -> ()  [Plugin only]
- :Separate(objects: Instances) -> Instances  [Plugin only]
- :SetSetting(key: string, value: Variant) -> ()  [Plugin only]
- :StartDrag(dragData: Dictionary) -> ()  [Plugin only]
- :Union(objects: Instances) -> Instance  [Plugin only]

Events:
- Deactivation()  [Plugin only]
- Unloading()  [Plugin only]

## PluginAction
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/PluginAction

Properties:
- ActionId: string  [read-only, not replicated]
- AllowBinding: boolean  [read-only, not replicated]
- StatusTip: string  [read-only, not replicated]
- Text: string  [not replicated, write: RobloxScript only]

Events:
- Triggered()  [Plugin only]

## PluginCapabilities
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/PluginCapabilities

Properties:
- Manifest: string  [RobloxScript only]

## PluginConnection
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/PluginConnection

Properties:
- Connected: boolean  [read-only, not replicated, Plugin only]
- TargetId: string  [read-only, not replicated, Plugin only]
- Type: PluginConnectionTargetType  [read-only, not replicated, Plugin only]

Methods:
- :BindToMessage(callback: Function) -> RBXScriptConnection  [Plugin only]
- :SendMessage(message: string | buffer) -> ()  [Plugin only]

## PluginConnectionService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PluginConnectionService

Methods:
- :CanHaveConnectionType(type: PluginConnectionTargetType) -> boolean  [Plugin only]
- :GetPluginConnectionsOfType(type: PluginConnectionTargetType) -> List<PluginConnection>  [Plugin only]

Events:
- Connected(conn: PluginConnection)  [Plugin only]

## PluginDebugService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PluginDebugService

Methods:
- :DebugPluginAsync(pluginId: string) -> ()  [yields]
- :DiscardPluginAsync(pluginId: string) -> ()  [yields]
- :ReloadPluginAsync(pluginId: string) -> ()  [yields]
- :SavePluginAsync(pluginId: string, expectedRevision: string?) -> (string, string)  [yields]

## PluginDragEvent
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/PluginDragEvent

Properties:
- Data: string  [read-only, not replicated]
- MimeType: string  [read-only, not replicated]
- Position: Vector2  [read-only, not replicated]
- Sender: string  [read-only, not replicated]

## PluginGui
Inherits LayerCollector. not creatable. https://create.roblox.com/docs/reference/engine/classes/PluginGui

Properties:
- Title: string

Methods:
- :BindToClose(function: Function = nil) -> ()
- :GetRelativeMousePosition() -> Vector2  [Plugin only]

Events:
- PluginDragDropped(dragData: Dictionary)  [Plugin only]
- PluginDragEntered(dragData: Dictionary)  [Plugin only]
- PluginDragLeft(dragData: Dictionary)  [Plugin only]
- PluginDragMoved(dragData: Dictionary)  [Plugin only]
- WindowFocused()  [Plugin only]
- WindowFocusReleased()  [Plugin only]

## PluginGuiService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PluginGuiService

## PluginManagementService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PluginManagementService

## PluginManager
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/PluginManager

Methods:
- :CreatePlugin() -> Instance  [deprecated, Plugin only]
- :ExportPlace(filePath: string) -> ()  [Plugin only]
- :ExportSelection(filePath: string) -> ()  [Plugin only]

## PluginManagerInterface
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/PluginManagerInterface

Methods:
- :CreatePlugin() -> Instance  [deprecated, Plugin only]
- :ExportPlace(filePath: string) -> ()  [Plugin only]
- :ExportSelection(filePath: string) -> ()  [Plugin only]

## PluginMenu
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/PluginMenu

Properties:
- Icon: string  [not replicated]
- Title: string  [not replicated]
- Visible: boolean  [RobloxScript only]

Methods:
- :AddAction(action: Instance) -> ()  [Plugin only]
- :AddMenu(menu: Instance) -> ()  [Plugin only]
- :AddNewAction(actionId: string, text: string, icon: string) -> Instance  [Plugin only]
- :AddSeparator() -> ()  [Plugin only]
- :Clear() -> ()  [Plugin only]
- :ShowAsync() -> Instance  [yields, Plugin only]

## PluginMouse
Inherits Mouse. not creatable. https://create.roblox.com/docs/reference/engine/classes/PluginMouse

Events:
- DragEnter(instances: Instances)  [Plugin only]

## PluginService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PluginService

Methods:
- :CreatePluginAsync(name: string) -> string  [yields]
- :DeleteLocalPluginAsync(pluginId: string, expectedRevision: string) -> ()  [yields]
- :GetLocalPluginRevisionAsync(pluginId: string) -> string  [yields]
- :InstallCloudPluginAsync(assetId: int64) -> ()  [yields]
- :ListBuiltInPluginsAsync() -> List<string>  [yields]
- :ListCloudPluginsAsync() -> List<string>  [yields]
- :ListLocalPluginsAsync() -> List<string>  [yields]
- :UninstallCloudPluginAsync(pluginId: string) -> ()  [yields]

## PluginToolbar
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/PluginToolbar

Methods:
- :CreateButton(buttonId: string, tooltip: string, iconname: string, text: string) -> PluginToolbarButton  [Plugin only]

## PluginToolbarButton
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/PluginToolbarButton

Properties:
- ClickableWhenViewportHidden: boolean  [not replicated]
- Enabled: boolean  [not replicated]
- Icon: ContentId  [not replicated]
- IconContent: Content  [not replicated, Plugin only]

Methods:
- :SetActive(active: boolean) -> ()  [Plugin only]

Events:
- Click()  [Plugin only]

## PointLight
Inherits Light. https://create.roblox.com/docs/reference/engine/classes/PointLight

Properties:
- Range: float

## PointsService
Inherits Instance. not creatable, service, deprecated. https://create.roblox.com/docs/reference/engine/classes/PointsService

Methods:
- :AwardPoints(userId: int64, amount: int) -> Tuple  [yields, deprecated]
- :GetAwardablePoints() -> int  [deprecated]
- :GetGamePointBalance(userId: int64) -> int  [yields, deprecated]
- :GetPointBalance(userId: int64) -> int  [yields, deprecated]

Events:
- PointsAwarded(userId: int64, pointsAwarded: int, userBalanceInGame: int, userTotalBalance: int)

## PolicyService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PolicyService

Methods:
- :CanViewBrandProjectAsync(player: Player, brandProjectId: string) -> boolean  [yields]
- :GetPolicyInfoForPlayerAsync(player: Instance) -> Dictionary  [yields]

## Pose
Inherits PoseBase. https://create.roblox.com/docs/reference/engine/classes/Pose

Properties:
- CFrame: CFrame
- MaskWeight: float  [not replicated, deprecated]

Methods:
- :AddSubPose(pose: Instance) -> ()
- :GetSubPoses() -> Instances
- :RemoveSubPose(pose: Instance) -> ()

## PoseBase
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/PoseBase

Properties:
- EasingDirection: PoseEasingDirection
- EasingStyle: PoseEasingStyle
- Weight: float

## PostEffect
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/PostEffect

Properties:
- Enabled: boolean

## PrismaticConstraint
Inherits SlidingBallConstraint. https://create.roblox.com/docs/reference/engine/classes/PrismaticConstraint

## ProceduralModel
Inherits Model. https://create.roblox.com/docs/reference/engine/classes/ProceduralModel

Properties:
- GenerationError: string  [read-only, not replicated]
- Generator: ModuleScript
- Size: Vector3

Methods:
- :ForceGeneration() -> boolean
- :WaitForGenerationAsync() -> boolean  [yields]

## ProcessInstancePhysicsService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ProcessInstancePhysicsService

## ProximityPrompt
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt

Properties:
- ActionText: string
- AutoLocalize: boolean
- ClickablePrompt: boolean
- Enabled: boolean
- Exclusivity: ProximityPromptExclusivity
- GamepadKeyCode: KeyCode
- HoldDuration: float
- KeyboardKeyCode: KeyCode
- MaxActivationDistance: float
- MaxIndicatorDistance: float
- ObjectText: string
- RequiresLineOfSight: boolean
- RootLocalizationTable: LocalizationTable
- Style: ProximityPromptStyle
- UIOffset: Vector2

Methods:
- :InputHoldBegin() -> ()
- :InputHoldEnd() -> ()

Events:
- IndicatorHidden()
- IndicatorShown()
- PromptButtonHoldBegan(playerWhoTriggered: Player)
- PromptButtonHoldEnded(playerWhoTriggered: Player)
- PromptHidden()
- PromptShown(inputType: ProximityPromptInputType)
- Triggered(playerWhoTriggered: Player)
- TriggerEnded(playerWhoTriggered: Player)

## ProximityPromptService
Inherits Instance. service. https://create.roblox.com/docs/reference/engine/classes/ProximityPromptService

Properties:
- Enabled: boolean
- MaxIndicatorsVisible: int
- MaxPromptsVisible: int

Events:
- IndicatorHidden(prompt: ProximityPrompt)
- IndicatorShown(prompt: ProximityPrompt)
- PromptButtonHoldBegan(prompt: ProximityPrompt, playerWhoTriggered: Player)
- PromptButtonHoldEnded(prompt: ProximityPrompt, playerWhoTriggered: Player)
- PromptHidden(prompt: ProximityPrompt)
- PromptShown(prompt: ProximityPrompt, inputType: ProximityPromptInputType)
- PromptTriggered(prompt: ProximityPrompt, playerWhoTriggered: Player)
- PromptTriggerEnded(prompt: ProximityPrompt, playerWhoTriggered: Player)

## PublishService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PublishService

## PVAdornment
Inherits GuiBase3d. not creatable. https://create.roblox.com/docs/reference/engine/classes/PVAdornment

Properties:
- Adornee: PVInstance

## PVInstance
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/PVInstance

Properties:
- Origin: CFrame  [not replicated, not scriptable]
- Pivot Offset: CFrame  [not replicated, not scriptable]

Methods:
- :GetPivot() -> CFrame
- :PivotTo(targetCFrame: CFrame) -> ()

## PyramidHandleAdornment
Inherits HandleAdornment. https://create.roblox.com/docs/reference/engine/classes/PyramidHandleAdornment

Properties:
- DoubleSided: boolean
- Height: float
- Shading: AdornShading
- Sides: int
- Size: float

## RayValue
Inherits ValueBase. https://create.roblox.com/docs/reference/engine/classes/RayValue

Properties:
- Value: Ray

Events:
- Changed(value: Ray)
- changed(value: Ray)  [deprecated]

## RecommendationPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/RecommendationPages

## RecommendationService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/RecommendationService

Methods:
- :GenerateItemListAsync(generateRecommendationItemListRequest: GenerateRecommendationItemListRequest) -> RecommendationPages  [yields]
- :GetRecommendationItemAsync(itemId: string) -> Dictionary  [yields]
- :LogActionEvent(actionType: RecommendationActionType, itemId: string, tracingId: string, actionEventDetails: RecommendationActionEventDetails = nil) -> ()
- :LogImpressionEvent(impressionType: RecommendationImpressionType, itemId: string, tracingId: string, impressionEventDetails: RecommendationImpressionEventDetails = nil) -> ()
- :LogPreferenceEvent(preferenceType: RecommendationPreferenceType, targetType: RecommendationPreferenceTargetType, targetId: string, tracingId: string, itemId: string) -> ()
- :RegisterItemAsync(player: Player, registerRecommendationItemsRequest: RegisterRecommendationItemRequest) -> Dictionary  [yields]
- :RemoveItemAsync(itemId: string) -> ()  [yields]
- :UpdateItemAsync(updateRecommendationItemRequest: UpdateRecommendationItemRequest) -> ()  [yields]

## ReflectionMetadata
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadata

## ReflectionMetadataCallbacks
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataCallbacks

## ReflectionMetadataClass
Inherits ReflectionMetadataItem. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataClass

Properties:
- ExplorerImageIndex: int
- ExplorerOrder: int
- Insertable: boolean
- PreferredParent: string

## ReflectionMetadataClasses
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataClasses

## ReflectionMetadataEnum
Inherits ReflectionMetadataItem. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataEnum

## ReflectionMetadataEnumItem
Inherits ReflectionMetadataItem. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataEnumItem

## ReflectionMetadataEnums
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataEnums

## ReflectionMetadataEvents
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataEvents

## ReflectionMetadataFunctions
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataFunctions

## ReflectionMetadataItem
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataItem

Properties:
- Browsable: boolean
- ClassCategory: string
- ClientOnly: boolean
- Constraint: string
- Deprecated: boolean
- EditingDisabled: boolean
- EditorType: string
- FFlag: string
- IsBackend: boolean
- PropertyOrder: int
- ScriptContext: string
- ServerOnly: boolean
- SliderScaling: string
- UIMaximum: double
- UIMinimum: double
- UINumTicks: double

## ReflectionMetadataMember
Inherits ReflectionMetadataItem. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataMember

## ReflectionMetadataProperties
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataProperties

## ReflectionMetadataYieldFunctions
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataYieldFunctions

## ReflectionService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ReflectionService

Methods:
- :GetClass(className: string, filter: ReflectionClassFilter = nil) -> ReflectedClass?
- :GetClasses(filter: ReflectionClassFilter = nil) -> List<ReflectedClass>
- :GetEventsOfClass(className: string, filter: ReflectionMemberFilter = nil) -> List<ReflectedEvent>
- :GetMethodsOfClass(className: string, filter: ReflectionMemberFilter = nil) -> List<ReflectedMethod>
- :GetPropertiesOfClass(className: string, filter: ReflectionMemberFilter = nil) -> List<ReflectedProperty>

## RemoteCommandService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/RemoteCommandService

Methods:
- :GetExecutingPlayer() -> Player
- :GetReceivedUpdateSignal() -> RBXScriptSignal
- :GetStoppingSignal() -> RBXScriptSignal
- :SendUpdate(args: Tuple) -> ()

## RemoteDebuggerServer
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/RemoteDebuggerServer

## RemoteEvent
Inherits BaseRemoteEvent. https://create.roblox.com/docs/reference/engine/classes/RemoteEvent

Methods:
- :FireAllClients(arguments: Tuple) -> ()
- :FireClient(player: Player, arguments: Tuple) -> ()
- :FireServer(arguments: Tuple) -> ()

Events:
- OnClientEvent(arguments: Tuple)
- OnServerEvent(player: Player, arguments: Tuple)

## RemoteFunction
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/RemoteFunction

Methods:
- :InvokeClient(player: Player, arguments: Tuple) -> Tuple  [yields]
- :InvokeServer(arguments: Tuple) -> Tuple  [yields]

Callbacks:
- OnClientInvoke(arguments: Tuple) -> Tuple
- OnServerInvoke(player: Player, arguments: Tuple) -> Tuple

## RenderSettings
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/RenderSettings

Properties:
- AutoFRMLevel: int  [Plugin only]
- EagerBulkExecution: boolean  [Plugin only]
- EditQualityLevel: QualityLevel  [Plugin only]
- Enable VR Mode: boolean  [Plugin only]
- EnableFRM: boolean  [hidden, not replicated, Plugin only]
- ExportMergeByMaterial: boolean  [Plugin only]
- FrameRateManager: FramerateManagerMode  [Plugin only]
- GraphicsMode: GraphicsMode  [Plugin only]
- MeshCacheSize: int  [Plugin only]
- MeshPartDetailLevel: MeshPartDetailLevel  [Plugin only]
- QualityLevel: QualityLevel  [Plugin only]
- ReloadAssets: boolean  [Plugin only]
- RenderCSGTrianglesDebug: boolean  [Plugin only]
- ShowBoundingBoxes: boolean  [Plugin only]
- ViewMode: ViewMode  [Plugin only]

Methods:
- :GetMaxQualityLevel() -> int  [Plugin only]

## ReplicatedFirst
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ReplicatedFirst

Methods:
- :RemoveDefaultLoadingScreen() -> ()

## ReplicatedStorage
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ReplicatedStorage

## ReverbSoundEffect
Inherits SoundEffect. https://create.roblox.com/docs/reference/engine/classes/ReverbSoundEffect

Properties:
- DecayTime: float
- Density: float
- Diffusion: float
- DryLevel: float
- WetLevel: float

## RigidConstraint
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/RigidConstraint

## RocketPropulsion
Inherits BodyMover. deprecated. https://create.roblox.com/docs/reference/engine/classes/RocketPropulsion

Properties:
- CartoonFactor: float
- MaxSpeed: float
- MaxThrust: float
- MaxTorque: Vector3
- Target: BasePart
- TargetOffset: Vector3
- TargetRadius: float
- ThrustD: float
- ThrustP: float
- TurnD: float
- TurnP: float

Methods:
- :Abort() -> ()
- :Fire() -> ()
- :fire() -> ()  [deprecated]

Events:
- ReachedTarget()

## RodConstraint
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/RodConstraint

Properties:
- CurrentDistance: float  [read-only, not replicated]
- Length: float
- LimitAngle0: float
- LimitAngle1: float
- LimitsEnabled: boolean
- Thickness: float

## RopeConstraint
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/RopeConstraint

Properties:
- CurrentDistance: float  [read-only, not replicated]
- Length: float
- Restitution: float
- Thickness: float
- WinchEnabled: boolean
- WinchForce: float
- WinchResponsiveness: float
- WinchSpeed: float
- WinchTarget: float

## Rotate
Inherits JointInstance. deprecated. https://create.roblox.com/docs/reference/engine/classes/Rotate

## RotateP
Inherits DynamicRotate. deprecated. https://create.roblox.com/docs/reference/engine/classes/RotateP

## RotateV
Inherits DynamicRotate. deprecated. https://create.roblox.com/docs/reference/engine/classes/RotateV

## RotationCurve
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/RotationCurve

Properties:
- Length: int  [read-only, not replicated]

Methods:
- :GetKeyAtIndex(index: int) -> RotationCurveKey
- :GetKeyIndicesAtTime(time: float) -> Array
- :GetKeys() -> Array
- :GetValueAtTime(time: float) -> CFrame?
- :InsertKey(key: RotationCurveKey) -> Array
- :RemoveKeyAtIndex(startingIndex: int, count: int = 1) -> int
- :SetKeys(keys: Array) -> int

## RunningAverageItemDouble
Inherits StatsItem. not creatable. https://create.roblox.com/docs/reference/engine/classes/RunningAverageItemDouble

## RunningAverageItemInt
Inherits StatsItem. not creatable. https://create.roblox.com/docs/reference/engine/classes/RunningAverageItemInt

## RunningAverageTimeIntervalItem
Inherits StatsItem. not creatable. https://create.roblox.com/docs/reference/engine/classes/RunningAverageTimeIntervalItem

## RunService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/RunService

Properties:
- RunState: RunState  [not replicated, write: Plugin only]

Methods:
- :BindToAnimation(function: (number) -> (), frequency: StepFrequency = Hz60, priority: int = 2000) -> RBXScriptConnection
- :BindToAnimationParallel(function: (number) -> (), frequency: StepFrequency = Hz60, priority: int = 2000) -> RBXScriptConnection
- :BindToRenderStep(name: string, priority: int, function: Function) -> ()
- :BindToSimulation(function: (number) -> (), frequency: StepFrequency = Hz60, priority: int = 2000) -> RBXScriptConnection
- :BindToSimulationParallel(function: (number) -> (), frequency: StepFrequency = Hz60, priority: int = 2000) -> RBXScriptConnection
- :GetPredictionStatus(context: Instance) -> PredictionStatus
- :IsClient() -> boolean
- :IsEdit() -> boolean
- :IsResimulating() -> boolean
- :IsRunMode() -> boolean
- :IsRunning() -> boolean
- :IsServer() -> boolean
- :IsStudio() -> boolean
- :Pause() -> ()  [Plugin only]
- :Reset() -> ()  [deprecated, Plugin only]
- :Run() -> ()  [Plugin only]
- :SetPredictionMode(context: Instance, mode: PredictionMode) -> ()
- :Stop() -> ()  [Plugin only]
- :UnbindFromRenderStep(name: string) -> ()

Events:
- Heartbeat(deltaTime: double)
- Misprediction(time: double, instances: Array, stats: Dictionary)
- PostSimulation(deltaTimeSim: double)
- PreAnimation(deltaTimeSim: double)
- PreRender(deltaTimeRender: double)
- PreSimulation(deltaTimeSim: double)
- RenderStepped(deltaTime: double)
- Rollback(time: double)
- Stepped(time: double, deltaTime: double)

## SceneAnalysisService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/SceneAnalysisService

Methods:
- :GetAnimationMemoryAsync() -> AnimationMemoryResult  [yields]
- :GetAudioMemoryAsync() -> AudioMemoryResult  [yields]
- :GetInstanceCompositionAsync() -> InstanceCompositionResult  [yields]
- :GetScriptMemoryAsync() -> ScriptMemoryResult  [yields]
- :GetTriangleCompositionAsync() -> TriangleCompositionResult  [yields]
- :GetUnparentedInstancesAsync() -> UnparentedInstancesResult  [yields]

## ScreenGui
Inherits LayerCollector. https://create.roblox.com/docs/reference/engine/classes/ScreenGui

Properties:
- ClipToDeviceSafeArea: boolean
- DisplayOrder: int
- IgnoreGuiInset: boolean  [not replicated]
- SafeAreaCompatibility: SafeAreaCompatibility
- ScreenInsets: ScreenInsets

## ScreenshotCapture
Inherits Capture. not creatable. https://create.roblox.com/docs/reference/engine/classes/ScreenshotCapture

## ScreenshotHud
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/ScreenshotHud

Properties:
- CameraButtonIcon: ContentId
- CameraButtonIconContent: Content
- CameraButtonPosition: UDim2
- CloseButtonPosition: UDim2
- CloseWhenScreenshotTaken: boolean
- ExperienceNameOverlayEnabled: boolean  [hidden, deprecated]
- HideCoreGuiForCaptures: boolean
- HidePlayerGuiForCaptures: boolean
- OverlayFont: Enum.Font  [hidden, deprecated]
- UsernameOverlayEnabled: boolean  [hidden, deprecated]
- Visible: boolean

## Script
Inherits BaseScript. https://create.roblox.com/docs/reference/engine/classes/Script

Properties:
- Source: ProtectedString

## ScriptContext
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ScriptContext

Methods:
- :EnableCoverage(instance: Instance) -> ()
- :GetCoverageStats() -> Array
- :SetTimeout(seconds: double) -> ()  [Plugin only]

Events:
- Error(message: string, stackTrace: string, script: Instance)

## ScriptDebuggerService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ScriptDebuggerService

Methods:
- :AddBreakpoint(scriptInstance: LuaSourceContainer, breakpoint: ScriptBreakpoint) -> ScriptBreakpointResult  [Plugin only]
- :ClearBreakpoints() -> ()  [Plugin only]
- :Evaluate(expression: string, frameId: int? = nil) -> ScriptEvaluateResult  [Plugin only]
- :GetRootVariables(frameId: int) -> List<ScriptVariable>  [Plugin only]
- :GetStackTrace(threadId: int, startFrame: int? = nil) -> DebugStackTraceResult  [Plugin only]
- :GetThreads() -> List<ScriptDebugThread>  [Plugin only]
- :GetVariables(variablesReference: int) -> List<ScriptVariable>  [Plugin only]
- :Pause() -> ()  [Plugin only]
- :RemoveBreakpoint(scriptInstance: LuaSourceContainer, line: int) -> boolean  [Plugin only]
- :SetExceptionBreakMode(breakMode: DebugBreakModeType) -> ()  [Plugin only]

Events:
- Resumed(threadIds: Array)  [Plugin only]

Callbacks:
- OnStopped(stopped: ScriptDebugStopped) -> ScriptResumeAction  [Plugin only]

## ScriptDocument
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/ScriptDocument

Methods:
- :AddReadOnlyReasonsAsync(reasons: List<string>) -> ()  [yields, Plugin only]
- :CloseAsync() -> Tuple  [yields, Plugin only]
- :EditTextAsync(newText: string, startLine: int, startCharacter: int, endLine: int, endCharacter: int) -> Tuple  [yields, Plugin only]
- :ForceSetSelectionAsync(cursorLine: int, cursorCharacter: int, anchorLine: int? = nil, anchorCharacter: int? = nil) -> Tuple  [yields, Plugin only]
- :GetLine(lineIndex: int? = nil) -> string  [Plugin only]
- :GetLineCount() -> int  [Plugin only]
- :GetReadOnlyReasons() -> List<string>  [Plugin only]
- :GetScript() -> LuaSourceContainer  [Plugin only]
- :GetSelectedText() -> string  [Plugin only]
- :GetSelection() -> Tuple  [Plugin only]
- :GetSelectionEnd() -> Tuple  [Plugin only]
- :GetSelectionStart() -> Tuple  [Plugin only]
- :GetText(startLine: int? = nil, startCharacter: int? = nil, endLine: int? = nil, endCharacter: int? = nil) -> string  [Plugin only]
- :GetViewport() -> Tuple  [Plugin only]
- :HasSelectedText() -> boolean  [Plugin only]
- :IsCommandBar() -> boolean  [Plugin only]
- :IsReadOnly() -> boolean  [Plugin only]
- :MultiEditTextAsync(edits: Array) -> Tuple  [yields, Plugin only]
- :RemoveReadOnlyReasonsAsync(reasons: List<string>) -> ()  [yields, Plugin only]
- :RequestSetSelectionAsync(cursorLine: int, cursorCharacter: int, anchorLine: int? = nil, anchorCharacter: int? = nil) -> Tuple  [yields, Plugin only]
- :ReviewableTextEditsAsync(changes: {{Text: string, StartLine: number, EndLine: number?}}) -> Tuple  [yields, Plugin only]

Events:
- SelectionChanged(positionLine: int64, positionCharacter: int64, anchorLine: int64, anchorCharacter: int64)  [Plugin only]
- ViewportChanged(startLine: int64, endLine: int64)  [Plugin only]

## ScriptEditorService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ScriptEditorService

Methods:
- :DeregisterAutocompleteCallback(name: string) -> ()  [Plugin only]
- :DeregisterScriptAnalysisCallback(name: string) -> ()  [Plugin only]
- :FindScriptDocument(script: LuaSourceContainer) -> ScriptDocument  [Plugin only]
- :GetEditorSource(script: LuaSourceContainer) -> string  [Plugin only]
- :GetScriptDocuments() -> List<ScriptDocument>  [Plugin only]
- :OpenScriptDocumentAsync(script: LuaSourceContainer, options: Dictionary = nil) -> Tuple  [yields, Plugin only]
- :RegisterAutocompleteCallback(name: string, priority: int, callbackFunction: Function) -> ()  [Plugin only]
- :RegisterScriptAnalysisCallback(name: string, priority: int, callbackFunction: Function) -> ()  [Plugin only]
- :UpdateSourceAsync(script: LuaSourceContainer, callback: Function) -> ()  [yields, Plugin only]

Events:
- TextDocumentDidChange(document: ScriptDocument, changesArray: Variant)  [Plugin only]
- TextDocumentDidClose(oldDocument: ScriptDocument)  [Plugin only]
- TextDocumentDidOpen(newDocument: ScriptDocument)  [Plugin only]

## ScriptProfilerService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ScriptProfilerService

Methods:
- :ClientRequestData(player: Player) -> ()  [Plugin only]
- :ClientStart(player: Player, frequency: int?) -> ()  [Plugin only]
- :ClientStop(player: Player) -> ()  [Plugin only]
- :DeserializeJSON(jsonString: string?) -> Dictionary  [Plugin only]
- :ServerRequestData() -> ()  [Plugin only]
- :ServerStart(frequency: int?) -> ()  [Plugin only]
- :ServerStop() -> ()  [Plugin only]

Events:
- OnNewData(player: Player, jsonString: string)  [Plugin only]

## ScriptService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ScriptService

## ScrollingFrame
Inherits GuiObject. https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame

Properties:
- AbsoluteCanvasSize: Vector2  [read-only, not replicated]
- AbsoluteWindowSize: Vector2  [read-only, not replicated]
- AutomaticCanvasSize: AutomaticSize
- BottomImage: ContentId
- BottomImageContent: Content
- CanvasPosition: Vector2
- CanvasSize: UDim2
- ElasticBehavior: ElasticBehavior
- HorizontalScrollBarInset: ScrollBarInset
- MidImage: ContentId
- MidImageContent: Content
- ScrollBarImageColor3: Color3
- ScrollBarImageTransparency: float
- ScrollBarThickness: int
- ScrollingDirection: ScrollingDirection
- ScrollingEnabled: boolean
- TopImage: ContentId
- TopImageContent: Content
- VerticalScrollBarInset: ScrollBarInset
- VerticalScrollBarPosition: VerticalScrollBarPosition

Methods:
- :GetScrollVelocity() -> Vector2
- :ResetScrollVelocity() -> ()

## Seat
Inherits Part. https://create.roblox.com/docs/reference/engine/classes/Seat

Properties:
- Disabled: boolean
- Occupant: Humanoid  [read-only, not replicated]

Methods:
- :Sit(humanoid: Instance) -> ()

## Selection
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/Selection

Properties:
- SelectionThickness: float  [read-only, not replicated]

Methods:
- :Add(instancesToAdd: Instances) -> ()  [Plugin only]
- :Get() -> Instances  [Plugin only]
- :Remove(instancesToRemove: Instances) -> ()  [Plugin only]
- :Set(selection: Instances) -> ()  [Plugin only]

Events:
- SelectionChanged()

## SelectionBox
Inherits InstanceAdornment. https://create.roblox.com/docs/reference/engine/classes/SelectionBox

Properties:
- LineThickness: float
- SurfaceColor: BrickColor  [hidden, not replicated, deprecated]
- SurfaceColor3: Color3
- SurfaceTransparency: float

## SelectionHighlightManager
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/SelectionHighlightManager

## SelectionLasso
Inherits GuiBase3d. not creatable. https://create.roblox.com/docs/reference/engine/classes/SelectionLasso

Properties:
- Humanoid: Humanoid

## SelectionPartLasso
Inherits SelectionLasso. deprecated. https://create.roblox.com/docs/reference/engine/classes/SelectionPartLasso

Properties:
- Part: BasePart

## SelectionPointLasso
Inherits SelectionLasso. deprecated. https://create.roblox.com/docs/reference/engine/classes/SelectionPointLasso

Properties:
- Point: Vector3

## SelectionSphere
Inherits PVAdornment. https://create.roblox.com/docs/reference/engine/classes/SelectionSphere

Properties:
- SurfaceColor: BrickColor  [hidden, not replicated, deprecated]
- SurfaceColor3: Color3
- SurfaceTransparency: float

## SelfViewConfiguration
Inherits BaseCoreGuiConfiguration. not creatable. https://create.roblox.com/docs/reference/engine/classes/SelfViewConfiguration

Properties:
- Open: boolean

## SensorBase
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/SensorBase

Properties:
- UpdateType: SensorUpdateType

Methods:
- :Sense() -> ()  [deprecated]

Events:
- OnSensorOutputChanged()

## SerializationService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/SerializationService

Methods:
- :DeserializeInstancesAsync(buffer: buffer) -> List<Instance>  [yields]
- :DeserializeValue(buffer: buffer, format: SerializationFormat = Binary) -> Variant
- :SerializeInstancesAsync(inputInstances: List<Instance>) -> buffer  [yields]
- :SerializeValue(value: Variant, format: SerializationFormat = Binary) -> buffer

## ServerReplicator
Inherits NetworkReplicator. not creatable. https://create.roblox.com/docs/reference/engine/classes/ServerReplicator

## ServerScriptService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ServerScriptService

Properties:
- LoadStringEnabled: boolean  [not replicated, not scriptable]

## ServerStorage
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ServerStorage

## ServiceProvider
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/ServiceProvider

Methods:
- :FindService(className: string) -> Instance
- :GetService(className: string) -> Instance
- :getService(className: string) -> Instance  [deprecated]
- :service(className: string) -> Instance  [deprecated]

Events:
- Close()
- ServiceAdded(service: Instance)
- ServiceRemoving(service: Instance)

## SharedTableRegistry
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/SharedTableRegistry

Methods:
- :GetSharedTable(name: string) -> SharedTable
- :SetSharedTable(name: string, st: SharedTable?) -> ()

## Shirt
Inherits Clothing. https://create.roblox.com/docs/reference/engine/classes/Shirt

Properties:
- ShirtTemplate: ContentId
- ShirtTemplateContent: Content

## ShirtGraphic
Inherits CharacterAppearance. https://create.roblox.com/docs/reference/engine/classes/ShirtGraphic

Properties:
- Color3: Color3
- Graphic: ContentId
- TextureContent: Content

## SkateboardController
Inherits Controller. https://create.roblox.com/docs/reference/engine/classes/SkateboardController

Properties:
- Steer: float  [read-only, not replicated]
- Throttle: float  [read-only, not replicated]

Events:
- AxisChanged(axis: string)

## SkateboardPlatform
Inherits Part. deprecated. https://create.roblox.com/docs/reference/engine/classes/SkateboardPlatform

Properties:
- Controller: SkateboardController  [read-only, not replicated]
- ControllingHumanoid: Humanoid  [read-only, not replicated]
- Steer: int
- StickyWheels: boolean
- Throttle: int

Methods:
- :ApplySpecificImpulse(impulseWorld: Vector3) -> ()

Events:
- Equipped(humanoid: Instance, skateboardController: Instance)
- equipped(humanoid: Instance, skateboardController: Instance)  [deprecated]
- MoveStateChanged(newState: MoveState, oldState: MoveState)
- Unequipped(humanoid: Instance)
- unequipped(humanoid: Instance)  [deprecated]

## Skin
Inherits CharacterAppearance. deprecated. https://create.roblox.com/docs/reference/engine/classes/Skin

Properties:
- SkinColor: BrickColor

## Sky
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Sky

Properties:
- CelestialBodiesShown: boolean
- MoonAngularSize: float
- MoonTextureContent: Content
- MoonTextureId: ContentId
- SkyboxBackContent: Content
- SkyboxBk: ContentId
- SkyboxDn: ContentId
- SkyboxDownContent: Content
- SkyboxFrontContent: Content
- SkyboxFt: ContentId
- SkyboxLeftContent: Content
- SkyboxLf: ContentId
- SkyboxOrientation: Vector3
- SkyboxRightContent: Content
- SkyboxRt: ContentId
- SkyboxUp: ContentId
- SkyboxUpContent: Content
- StarCount: int
- SunAngularSize: float
- SunTextureContent: Content
- SunTextureId: ContentId

## SlidingBallConstraint
Inherits Constraint. not creatable. https://create.roblox.com/docs/reference/engine/classes/SlidingBallConstraint

Properties:
- ActuatorType: ActuatorType
- CurrentPosition: float  [read-only, not replicated]
- LimitsEnabled: boolean
- LinearResponsiveness: float
- LowerLimit: float
- MotorMaxAcceleration: float
- MotorMaxForce: float
- Restitution: float
- ServoMaxForce: float
- Size: float
- SoftlockServoUponReachingTarget: boolean  [deprecated]
- Speed: float
- TargetPosition: float
- UpperLimit: float
- Velocity: float

## SlimContentProvider
Inherits CacheableContentProvider. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/SlimContentProvider

## Smoke
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Smoke

Properties:
- Color: Color3
- Enabled: boolean
- Opacity: float  [not replicated]
- RiseVelocity: float  [not replicated]
- Size: float  [not replicated]
- TimeScale: float

## Snap
Inherits JointInstance. deprecated. https://create.roblox.com/docs/reference/engine/classes/Snap

## SocialService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/SocialService

Methods:
- :CanSendCallInviteAsync(player: Instance) -> boolean  [yields, deprecated]
- :CanSendGameInviteAsync(player: Instance, recipientId: User = U1.AQAAAAAAAAAAAAAAAAAAAAA) -> boolean  [yields]
- :GetEventRsvpStatusAsync(eventId: string) -> RsvpStatus  [yields]
- :GetExperienceEventAsync(eventId: string) -> ExperienceEvent?  [yields]
- :GetPartyAsync(partyId: string) -> Array  [yields]
- :GetPlayersByPartyId(partyId: string) -> List<Player>
- :GetUpcomingExperienceEventsAsync() -> List<ExperienceEvent>  [yields]
- :HideSelfView() -> ()
- :PromptFeedbackSubmissionAsync(options: PromptFeedbackOptions) -> ()  [yields]
- :PromptGameInvite(player: Instance, experienceInviteOptions: Instance = nil) -> ()
- :PromptLinkSharing(player: Player, options: LinkSharingOptions = nil) -> Tuple  [yields, deprecated]
- :PromptLinkSharingAsync(player: Player, options: LinkSharingOptions = nil) -> Tuple  [yields]
- :PromptPhoneBook(player: Instance, tag: string) -> ()  [deprecated]
- :PromptRsvpToEventAsync(eventId: string) -> RsvpStatus  [yields]
- :ShowSelfView(selfViewPosition: SelfViewPosition = LastPosition) -> ()

Events:
- CallInviteStateChanged(player: Instance, inviteState: InviteState)  [deprecated]
- GameInvitePromptClosed(player: Instance, recipientIds: Array)
- PhoneBookPromptClosed(player: Instance)  [deprecated]
- ShareSheetClosed(player: Player)

Callbacks:
- OnCallInviteInvoked(tag: string, callParticipantIds: Array) -> Instance  [deprecated]

## SolidModelContentProvider
Inherits CacheableContentProvider. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/SolidModelContentProvider

## Sound
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Sound

Properties:
- AudioContent: Content
- EmitterSize: float  [deprecated]
- IsLoaded: boolean  [read-only, not replicated]
- IsPaused: boolean  [hidden, read-only, not replicated]
- IsPlaying: boolean  [hidden, read-only, not replicated]
- isPlaying: boolean  [read-only, not replicated, deprecated]
- Looped: boolean
- LoopRegion: NumberRange
- MaxDistance: float  [deprecated]
- MinDistance: float  [deprecated]
- Pitch: float  [deprecated]
- PlaybackLoudness: double  [read-only, not replicated]
- PlaybackRegion: NumberRange
- PlaybackRegionsEnabled: boolean
- PlaybackSpeed: float  [not replicated]
- Playing: boolean  [not replicated]
- PlayOnRemove: boolean
- RollOffMaxDistance: float
- RollOffMinDistance: float
- RollOffMode: RollOffMode
- SoundGroup: SoundGroup
- SoundId: ContentId
- TimeLength: double  [read-only, not replicated]
- TimePosition: double  [not replicated]
- Volume: float

Methods:
- :Pause() -> ()
- :pause() -> ()  [deprecated]
- :Play() -> ()
- :play() -> ()  [deprecated]
- :Resume() -> ()
- :Stop() -> ()
- :stop() -> ()  [deprecated]

Events:
- DidLoop(soundId: string, numOfTimesLooped: int)
- Ended(soundId: string)
- Loaded(soundId: string)
- Paused(soundId: string)
- Played(soundId: string)
- Resumed(soundId: string)
- Stopped(soundId: string)

## SoundEffect
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/SoundEffect

Properties:
- Enabled: boolean
- Priority: int

## SoundGroup
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/SoundGroup

Properties:
- Volume: float

## SoundService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/SoundService

Properties:
- AcousticSimulationEnabled: boolean
- AmbientReverb: ReverbType
- CharacterSoundsUseNewApi: RolloutState  [write: Plugin only]
- DefaultListenerLocation: ListenerLocation
- DistanceFactor: float
- DopplerScale: float
- ListenerCFrame: CFrame
- ListenerObject: Instance
- ListenerType: ListenerType
- RespectFilteringEnabled: boolean
- RolloffScale: float
- VolumetricAudio: VolumetricAudio  [not scriptable]

Methods:
- :GetListener() -> Tuple
- :GetMixerTime() -> double
- :OpenAttenuationCurveEditor(selectedCurveObjects: Instances) -> ()  [Plugin only]
- :OpenDirectionalCurveEditor(selectedCurveObjects: Instances) -> ()  [Plugin only]
- :PlayLocalSound(sound: Instance) -> ()
- :SetListener(listenerType: ListenerType, listener: Tuple) -> ()

## Sparkles
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Sparkles

Properties:
- Color: Color3  [hidden, not replicated]
- Enabled: boolean
- SparkleColor: Color3
- TimeScale: float

## SpawnerService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/SpawnerService

## SpawnLocation
Inherits Part. https://create.roblox.com/docs/reference/engine/classes/SpawnLocation

Properties:
- AllowTeamChangeOnTouch: boolean
- Duration: int
- Enabled: boolean
- Neutral: boolean
- TeamColor: BrickColor

## SpecialMesh
Inherits FileMesh. https://create.roblox.com/docs/reference/engine/classes/SpecialMesh

Properties:
- MeshType: MeshType

## SphereHandleAdornment
Inherits HandleAdornment. https://create.roblox.com/docs/reference/engine/classes/SphereHandleAdornment

Properties:
- DoubleSided: boolean
- Radius: float
- Shading: AdornShading

## SpotLight
Inherits Light. https://create.roblox.com/docs/reference/engine/classes/SpotLight

Properties:
- Angle: float
- Face: NormalId
- Range: float

## SpringConstraint
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/SpringConstraint

Properties:
- Coils: float
- CurrentLength: float  [read-only, not replicated]
- Damping: float
- FreeLength: float
- LimitsEnabled: boolean
- MaxForce: float
- MaxLength: float
- MinLength: float
- Radius: float
- Stiffness: float
- Thickness: float

## StandalonePluginScripts
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/StandalonePluginScripts

## StandardPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/StandardPages

## StarterCharacterScripts
Inherits StarterPlayerScripts. not creatable. https://create.roblox.com/docs/reference/engine/classes/StarterCharacterScripts

## StarterGear
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/StarterGear

## StarterGui
Inherits BasePlayerGui. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/StarterGui

Properties:
- ClipsDescendantsSupportsRotation: RolloutState  [not scriptable]
- ProcessUserInput: boolean  [hidden, not replicated, Plugin only]
- ResetPlayerGuiOnSpawn: boolean  [deprecated]
- RtlTextSupport: RtlTextSupport  [not scriptable]
- ScreenOrientation: ScreenOrientation
- ShowDevelopmentGui: boolean
- VirtualCursorMode: VirtualCursorMode

Methods:
- :GetCore(parameterName: string) -> Variant  [yields]
- :GetCoreGuiEnabled(coreGuiType: CoreGuiType) -> boolean
- :SetCore(parameterName: string, value: Variant) -> ()
- :SetCoreGuiEnabled(coreGuiType: CoreGuiType, enabled: boolean) -> ()

## StarterPack
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/StarterPack
