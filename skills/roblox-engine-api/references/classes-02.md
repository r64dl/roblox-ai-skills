# Classes: ChannelTabsConfiguration to Highlight

Generated from Roblox creator-docs (CC BY 4.0), Studio 0.751.0.7511598. Names, signatures and tags only.

## ChannelTabsConfiguration
Inherits TextChatConfigurations. not creatable. https://create.roblox.com/docs/reference/engine/classes/ChannelTabsConfiguration

Properties:
- AbsolutePosition: Vector2  [read-only, not replicated]
- AbsoluteSize: Vector2  [read-only, not replicated]
- BackgroundColor3: Color3
- BackgroundTransparency: double
- Enabled: boolean
- FontFace: Datatype.Font
- HoverBackgroundColor3: Color3
- SelectedTabTextColor3: Color3
- TextColor3: Color3
- TextSize: int64
- TextStrokeColor3: Color3
- TextStrokeTransparency: double

## CharacterAppearance
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/CharacterAppearance

## CharacterMesh
Inherits CharacterAppearance. https://create.roblox.com/docs/reference/engine/classes/CharacterMesh

Properties:
- BaseTextureContent: Content
- BaseTextureId: int64
- BodyPart: BodyPart
- MeshContent: Content
- MeshId: int64
- OverlayTextureContent: Content
- OverlayTextureId: int64

## Chat
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/Chat

Properties:
- BubbleChatEnabled: boolean
- LoadDefaultChat: boolean

Methods:
- :CanUserChatAsync(userId: int64) -> boolean  [yields]
- :CanUsersChatAsync(userIdFrom: int64, userIdTo: int64) -> boolean  [yields]
- :Chat(partOrCharacter: Instance, message: string, color: ChatColor = Blue) -> ()
- :FilterStringAsync(stringToFilter: string, playerFrom: Player, playerTo: Player) -> string  [yields]
- :FilterStringForBroadcast(stringToFilter: string, playerFrom: Player) -> string  [yields]
- :FilterStringForPlayerAsync(stringToFilter: string, playerToFilterFor: Player) -> string  [yields, deprecated]
- :InvokeChatCallback(callbackType: ChatCallbackType, callbackArguments: Tuple) -> Tuple
- :RegisterChatCallback(callbackType: ChatCallbackType, callbackFunction: Function) -> ()
- :SetBubbleChatSettings(settings: Variant) -> ()

Events:
- Chatted(part: Instance, message: string, color: ChatColor)

## ChatInputBarConfiguration
Inherits TextChatConfigurations. not creatable. https://create.roblox.com/docs/reference/engine/classes/ChatInputBarConfiguration

Properties:
- AbsolutePosition: Vector2  [read-only, not replicated]
- AbsoluteSize: Vector2  [read-only, not replicated]
- AutocompleteEnabled: boolean
- BackgroundColor3: Color3
- BackgroundTransparency: double
- Enabled: boolean
- FontFace: Datatype.Font
- IsFocused: boolean  [read-only, not replicated]
- KeyboardKeyCode: KeyCode
- PlaceholderColor3: Color3
- TargetTextChannel: TextChannel
- TextBox: TextBox
- TextColor3: Color3
- TextSize: int64
- TextStrokeColor3: Color3
- TextStrokeTransparency: double

## ChatWindowConfiguration
Inherits TextChatConfigurations. not creatable. https://create.roblox.com/docs/reference/engine/classes/ChatWindowConfiguration

Properties:
- AbsolutePosition: Vector2  [read-only, not replicated]
- AbsoluteSize: Vector2  [read-only, not replicated]
- BackgroundColor3: Color3
- BackgroundTransparency: double
- Enabled: boolean
- FontFace: Datatype.Font
- HeightScale: float
- HorizontalAlignment: HorizontalAlignment
- TextChannelDisplayMode: TextChannelDisplayMode
- TextColor3: Color3
- TextSize: int64
- TextStrokeColor3: Color3
- TextStrokeTransparency: double
- VerticalAlignment: VerticalAlignment
- WidthScale: float

Methods:
- :DeriveNewMessageProperties() -> ChatWindowMessageProperties

## ChatWindowMessageProperties
Inherits TextChatMessageProperties. not creatable. https://create.roblox.com/docs/reference/engine/classes/ChatWindowMessageProperties

Properties:
- FontFace: Datatype.Font
- PrefixTextProperties: ChatWindowMessageProperties
- TextColor3: Color3
- TextSize: int
- TextStrokeColor3: Color3
- TextStrokeTransparency: double

## ChorusSoundEffect
Inherits SoundEffect. https://create.roblox.com/docs/reference/engine/classes/ChorusSoundEffect

Properties:
- Depth: float
- Mix: float
- Rate: float

## ClickDetector
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ClickDetector

Properties:
- CursorIcon: ContentId
- CursorIconContent: Content
- MaxActivationDistance: float

Events:
- MouseClick(playerWhoClicked: Player)
- mouseClick(playerWhoClicked: Player)  [deprecated]
- MouseHoverEnter(playerWhoHovered: Player)
- MouseHoverLeave(playerWhoHovered: Player)
- RightMouseClick(playerWhoClicked: Player)

## ClientReplicator
Inherits NetworkReplicator. not creatable. https://create.roblox.com/docs/reference/engine/classes/ClientReplicator

## ClimbController
Inherits ControllerBase. https://create.roblox.com/docs/reference/engine/classes/ClimbController

Properties:
- AccelerationTime: float
- BalanceMaxTorque: float
- BalanceSpeed: float
- MoveMaxForce: float

## Clothing
Inherits CharacterAppearance. not creatable. https://create.roblox.com/docs/reference/engine/classes/Clothing

Properties:
- Color3: Color3

## Clouds
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Clouds

Properties:
- Color: Color3
- Cover: float
- Density: float
- Enabled: boolean

## ClusterPacketCache
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ClusterPacketCache

## CollectionService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/CollectionService

Methods:
- :AddTag(instance: Instance, tag: string) -> ()
- :CreateCollection(query: string, root: Instance = nil) -> Collection
- :GetAllTags() -> Array
- :GetCollection(class: string) -> Instances  [deprecated]
- :GetCollections(instance: Instance) -> Array
- :GetInstanceAddedSignal(tag: string) -> RBXScriptSignal
- :GetInstanceRemovedSignal(tag: string) -> RBXScriptSignal
- :GetTagged(tag: string) -> Instances
- :GetTags(instance: Instance) -> Array
- :HasTag(instance: Instance, tag: string) -> boolean
- :RemoveTag(instance: Instance, tag: string) -> ()

Events:
- ItemAdded(instance: Instance)  [deprecated]
- ItemRemoved(instance: Instance)  [deprecated]
- TagAdded(tag: string)
- TagRemoved(tag: string)

## Color3Value
Inherits ValueBase. https://create.roblox.com/docs/reference/engine/classes/Color3Value

Properties:
- Value: Color3

Events:
- Changed(value: Color3)
- changed(value: Color3)  [deprecated]

## ColorCorrectionEffect
Inherits PostEffect. https://create.roblox.com/docs/reference/engine/classes/ColorCorrectionEffect

Properties:
- Brightness: float
- Contrast: float
- Saturation: float
- TintColor: Color3

## ColorGradingEffect
Inherits PostEffect. https://create.roblox.com/docs/reference/engine/classes/ColorGradingEffect

Properties:
- TonemapperPreset: TonemapperPreset

## CommerceService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/CommerceService

Methods:
- :GetCommerceProductInfoAsync(commerceProductId: string) -> Dictionary  [yields]
- :PromptCommerceProductPurchase(user: Player, commerceProductId: string) -> ()
- :PromptRealWorldCommerceBrowser(player: Player, url: string) -> ()
- :UserEligibleForRealWorldCommerceAsync() -> boolean  [yields]

Events:
- PromptCommerceProductPurchaseFinished(user: Player, productId: string)

## CompositeValueCurve
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/CompositeValueCurve

Properties:
- CurveType: CompositeValueCurveType

Methods:
- :GetComponentCurves() -> List<FloatCurve>
- :GetValueAtTime(time: float) -> Variant

## CompressorSoundEffect
Inherits SoundEffect. https://create.roblox.com/docs/reference/engine/classes/CompressorSoundEffect

Properties:
- Attack: float
- GainMakeup: float
- Ratio: float
- Release: float
- SideChain: Instance
- Threshold: float

## ConeHandleAdornment
Inherits HandleAdornment. https://create.roblox.com/docs/reference/engine/classes/ConeHandleAdornment

Properties:
- DoubleSided: boolean
- Height: float
- Hollow: boolean
- Radius: float
- Shading: AdornShading

## ConfigService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ConfigService

Methods:
- :ClearTestingValue(key: string) -> ()
- :GetConfigAsync() -> ConfigSnapshot  [yields]
- :GetConfigForPlayerAsync(player: Player) -> ConfigSnapshot  [yields]
- :SetTestingValue(key: string, value: Variant) -> ()

## ConfigSnapshot
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/ConfigSnapshot

Properties:
- Error: ConfigSnapshotErrorState  [read-only, not replicated]
- Outdated: boolean  [read-only, not replicated]

Methods:
- :GetValue(key: string) -> Variant
- :GetValueChangedSignal(key: string) -> RBXScriptSignal
- :Refresh() -> ()

Events:
- UpdateAvailable()

## Configuration
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Configuration

## ConfigureServerService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ConfigureServerService

## Constraint
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/Constraint

Properties:
- Active: boolean  [read-only, not replicated]
- Attachment0: Attachment
- Attachment1: Attachment
- Color: BrickColor
- Enabled: boolean
- Visible: boolean

Methods:
- :GetDebugAppliedForce(bodyId: int) -> Vector3  [deprecated]
- :GetDebugAppliedTorque(bodyId: int) -> Vector3  [deprecated]

## ContentProvider
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ContentProvider

Properties:
- BaseUrl: string  [read-only, not replicated]
- RequestQueueSize: int  [read-only, not replicated]

Methods:
- :GetAssetFetchStatus(contentId: ContentId) -> AssetFetchStatus
- :GetAssetFetchStatusChangedSignal(contentId: ContentId) -> RBXScriptSignal
- :ListEncryptedAssets() -> Array
- :Preload(contentId: ContentId) -> ()  [deprecated]
- :PreloadAsync(contentIdList: Array, callbackFunction: Function = nil) -> ()  [yields]
- :RegisterDefaultEncryptionKey(encryptionKey: string) -> ()
- :RegisterDefaultSessionKey(sessionKey: string) -> ()
- :RegisterEncryptedAsset(assetId: ContentId, encryptionKey: string) -> ()
- :RegisterSessionEncryptedAsset(contentId: ContentId, sessionKey: string) -> ()
- :UnregisterDefaultEncryptionKey() -> ()
- :UnregisterEncryptedAsset(assetId: ContentId) -> ()

Events:
- AssetFetchFailed(assetId: ContentId)

## ContextActionService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ContextActionService

Methods:
- :BindAction(actionName: string, functionToBind: Function, createTouchButton: boolean, inputTypes: Tuple) -> ()
- :BindActionAtPriority(actionName: string, functionToBind: Function, createTouchButton: boolean, priorityLevel: int, inputTypes: Tuple) -> ()
- :BindActionToInputTypes(actionName: string, functionToBind: Function, createTouchButton: boolean, inputTypes: Tuple) -> ()  [deprecated]
- :BindActivate(userInputTypeForActivation: UserInputType, keyCodesForActivation: Tuple) -> ()
- :GetAllBoundActionInfo() -> Dictionary
- :GetBoundActionInfo(actionName: string) -> Dictionary
- :GetButton(actionName: string) -> Instance  [yields]
- :GetCurrentLocalToolIcon() -> string
- :SetDescription(actionName: string, description: string) -> ()
- :SetImage(actionName: string, image: string) -> ()
- :SetPosition(actionName: string, position: UDim2) -> ()
- :SetTitle(actionName: string, title: string) -> ()
- :UnbindAction(actionName: string) -> ()
- :UnbindActivate(userInputTypeForActivation: UserInputType, keyCodeForActivation: KeyCode = None) -> ()
- :UnbindAllActions() -> ()

Events:
- LocalToolEquipped(toolEquipped: Instance)
- LocalToolUnequipped(toolUnequipped: Instance)

## Controller
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/Controller

Methods:
- :BindButton(button: Button, caption: string) -> ()
- :bindButton(button: Button, caption: string) -> ()  [deprecated]
- :GetButton(button: Button) -> boolean
- :getButton(button: Button) -> boolean  [deprecated]
- :UnbindButton(button: Button) -> ()

Events:
- ButtonChanged(button: Button)

## ControllerBase
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/ControllerBase

Properties:
- Active: boolean  [read-only, not replicated]
- BalanceRigidityEnabled: boolean
- MoveSpeedFactor: float

## ControllerManager
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ControllerManager

Properties:
- ActiveController: ControllerBase
- BaseMoveSpeed: float
- BaseTurnSpeed: float
- ClimbSensor: ControllerSensor
- FacingDirection: Vector3
- GroundSensor: ControllerSensor
- MovingDirection: Vector3
- RootPart: BasePart
- UpDirection: Vector3

## ControllerPartSensor
Inherits ControllerSensor. https://create.roblox.com/docs/reference/engine/classes/ControllerPartSensor

Properties:
- HitFrame: CFrame
- HitNormal: Vector3
- LadderSearchHeight: float
- LadderSearchOffset: float
- SearchDistance: float
- SensedMaterial: Material
- SensedPart: BasePart
- SensorMode: SensorMode

## ControllerSensor
Inherits SensorBase. not creatable. https://create.roblox.com/docs/reference/engine/classes/ControllerSensor

## ControllerService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ControllerService

## CookiesService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/CookiesService

## CoreGui
Inherits BasePlayerGui. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/CoreGui

Properties:
- SelectionImageObject: GuiObject  [RobloxScript only]
- Version: int  [read-only, not replicated]

## CoreGuiConfiguration
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/CoreGuiConfiguration

Properties:
- CapturesViewConfiguration: CapturesViewConfiguration
- PlayerListConfiguration: PlayerListConfiguration
- SelfViewConfiguration: SelfViewConfiguration

## CornerWedgePart
Inherits BasePart. https://create.roblox.com/docs/reference/engine/classes/CornerWedgePart

## CreatorStoreService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/CreatorStoreService

## CurveAnimation
Inherits AnimationClip. https://create.roblox.com/docs/reference/engine/classes/CurveAnimation

## CustomEvent
Inherits Instance. deprecated. https://create.roblox.com/docs/reference/engine/classes/CustomEvent

Methods:
- :GetAttachedReceivers() -> Instances
- :SetValue(newValue: float) -> ()

Events:
- ReceiverConnected(receiver: Instance)
- ReceiverDisconnected(receiver: Instance)

## CustomEventReceiver
Inherits Instance. deprecated. https://create.roblox.com/docs/reference/engine/classes/CustomEventReceiver

Properties:
- Source: Instance

Methods:
- :GetCurrentValue() -> float

Events:
- EventConnected(event: Instance)
- EventDisconnected(event: Instance)
- SourceValueChanged(newValue: float)

## CustomLog
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/CustomLog

Methods:
- :Close() -> ()
- :GetLogPath() -> string
- :Open() -> ()
- :WriteAppend(append: string) -> ()

## CylinderHandleAdornment
Inherits HandleAdornment. https://create.roblox.com/docs/reference/engine/classes/CylinderHandleAdornment

Properties:
- Angle: float
- DoubleSided: boolean
- Height: float
- InnerRadius: float
- Radius: float
- Shading: AdornShading

## CylinderMesh
Inherits BevelMesh. deprecated. https://create.roblox.com/docs/reference/engine/classes/CylinderMesh

## CylindricalConstraint
Inherits SlidingBallConstraint. https://create.roblox.com/docs/reference/engine/classes/CylindricalConstraint

Properties:
- AngularActuatorType: ActuatorType
- AngularLimitsEnabled: boolean
- AngularResponsiveness: float
- AngularRestitution: float
- AngularSpeed: float
- AngularVelocity: float
- CurrentAngle: float  [read-only, not replicated]
- InclinationAngle: float
- LowerAngle: float
- MotorMaxAngularAcceleration: float
- MotorMaxTorque: float
- RotationAxisVisible: boolean
- ServoMaxTorque: float
- SoftlockAngularServoUponReachingTarget: boolean  [deprecated]
- TargetAngle: float
- UpperAngle: float
- WorldRotationAxis: Vector3  [read-only, not replicated]

## DataModel
Inherits ServiceProvider. not creatable. https://create.roblox.com/docs/reference/engine/classes/DataModel

Properties:
- CreatorId: int64  [read-only, not replicated]
- CreatorType: CreatorType  [read-only, not replicated]
- GameId: int64  [read-only, not replicated]
- GearGenreSetting: GearGenreSetting  [read-only, not replicated, deprecated]
- Genre: Genre  [read-only, not replicated]
- JobId: string  [read-only, not replicated]
- lighting: Instance  [read-only, not replicated, deprecated]
- MatchmakingType: MatchmakingType  [read-only, not replicated]
- PlaceId: int64  [read-only, not replicated]
- PlaceVersion: int  [read-only, not replicated]
- PrivateServerId: string  [read-only, not replicated]
- PrivateServerOwnerId: int64  [read-only, not replicated]
- RunService: RunService  [read-only, not replicated]
- ServerRegion: string  [read-only, not replicated]
- VIPServerId: string  [hidden, read-only, not replicated, deprecated]
- VIPServerOwnerId: int64  [hidden, read-only, not replicated, deprecated]
- Workspace: Workspace  [read-only, not replicated]
- workspace: Workspace  [read-only, not replicated, deprecated]

Methods:
- :BindToClose(function: (Enum.CloseReason) -> ()) -> ()
- :GetJobsInfo() -> Array  [Plugin only]
- :GetMessage() -> string  [deprecated]
- :GetObjects(url: ContentId) -> Instances  [Plugin only]
- :GetRemoteBuildMode() -> boolean  [deprecated]
- :IsGearTypeAllowed(gearType: GearType) -> boolean  [deprecated]
- :IsLoaded() -> boolean
- :SavePlace(saveFilter: SaveFilter = SaveAll) -> boolean  [yields, deprecated]
- :SetPlaceId(placeId: int64) -> ()  [Plugin only]
- :SetUniverseId(universeId: int64) -> ()  [Plugin only]

Events:
- AllowedGearTypeChanged()  [deprecated]
- GraphicsQualityChangeRequest(betterQuality: boolean)
- ItemChanged(object: Instance, descriptor: string)  [deprecated]
- Loaded()
- ServerLowMemoryWarning()
- ServerRestartScheduled(restartTime: DateTime, source: CloseReason, attributes: Dictionary)

Callbacks:
- OnClose() -> Tuple  [deprecated]

## DataModelMesh
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/DataModelMesh

Properties:
- Offset: Vector3
- Scale: Vector3
- VertexColor: Vector3

## DataStore
Inherits GlobalDataStore. not creatable. https://create.roblox.com/docs/reference/engine/classes/DataStore

Methods:
- :GetVersionAsync(key: string, version: string) -> Tuple  [yields]
- :GetVersionAtTimeAsync(key: string, timestamp: int64) -> Tuple  [yields]
- :ListKeysAsync(prefix: string, pageSize: int = 0, cursor: string, excludeDeleted: boolean = false) -> DataStoreKeyPages  [yields]
- :ListVersionsAsync(key: string, sortDirection: SortDirection = Ascending, minDate: int64 = 0, maxDate: int64 = 0, pageSize: int = 0) -> DataStoreVersionPages  [yields]
- :RemoveVersionAsync(key: string, version: string) -> ()  [yields, deprecated]

## DataStoreGetOptions
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/DataStoreGetOptions

Properties:
- UseCache: boolean

## DataStoreIncrementOptions
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/DataStoreIncrementOptions

Methods:
- :GetMetadata() -> Dictionary
- :SetMetadata(attributes: Dictionary) -> ()

## DataStoreInfo
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/DataStoreInfo

Properties:
- CreatedTime: int64  [read-only, not replicated]
- DataStoreName: string  [read-only, not replicated]
- UpdatedTime: int64  [read-only, not replicated]

## DataStoreKey
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/DataStoreKey

Properties:
- KeyName: string  [read-only, not replicated]

## DataStoreKeyInfo
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/DataStoreKeyInfo

Properties:
- CreatedTime: int64  [read-only, not replicated]
- UpdatedTime: int64  [read-only, not replicated]
- Version: string  [read-only, not replicated]

Methods:
- :GetMetadata() -> Dictionary
- :GetUserIds() -> Array

## DataStoreKeyPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/DataStoreKeyPages

Properties:
- Cursor: string  [read-only, not replicated]

## DataStoreListingPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/DataStoreListingPages

Properties:
- Cursor: string  [read-only, not replicated]

## DataStoreObjectVersionInfo
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/DataStoreObjectVersionInfo

Properties:
- CreatedTime: int64  [read-only, not replicated]
- IsDeleted: boolean  [read-only, not replicated]
- Version: string  [read-only, not replicated]

## DataStoreOptions
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/DataStoreOptions

Properties:
- AllScopes: boolean

Methods:
- :SetExperimentalFeatures(experimentalFeatures: Dictionary) -> ()

## DataStorePages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/DataStorePages

## DataStoreService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/DataStoreService

Methods:
- :GetDataStore(name: string, scope: string = global, options: Instance = nil) -> DataStore
- :GetGlobalDataStore() -> DataStore
- :GetOrderedDataStore(name: string, scope: string = global) -> OrderedDataStore
- :GetRequestBudgetForRequestType(requestType: DataStoreRequestType) -> int
- :ListDataStoresAsync(prefix: string, pageSize: int = 0, cursor: string) -> DataStoreListingPages  [yields]
- :SetRateLimitForRequestType(requestType: DataStoreRequestType, baseLimit: int, perPlayerLimit: int) -> ()

## DataStoreSetOptions
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/DataStoreSetOptions

Methods:
- :GetMetadata() -> Dictionary
- :SetMetadata(attributes: Dictionary) -> ()

## DataStoreVersionPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/DataStoreVersionPages

## Debris
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/Debris

Properties:
- MaxItems: int  [deprecated]

Methods:
- :AddItem(item: Instance, lifetime: double = 10) -> ()
- :addItem(item: Instance, lifetime: double = 10) -> ()  [deprecated]

## DebugSettings
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/DebugSettings

Properties:
- DataModel: int  [read-only, not replicated, Plugin only]
- InstanceCount: int  [read-only, not replicated, Plugin only]
- IsScriptStackTracingEnabled: boolean  [Plugin only]
- JobCount: int  [read-only, not replicated, Plugin only]
- PlayerCount: int  [read-only, not replicated, Plugin only]
- ReportSoundWarnings: boolean  [Plugin only]
- RobloxVersion: string  [read-only, not replicated, Plugin only]
- TickCountPreciseOverride: TickCountSampleMethod  [Plugin only]

## Decal
Inherits FaceInstance. https://create.roblox.com/docs/reference/engine/classes/Decal

Properties:
- AutoLocalize: boolean
- Color3: Color3
- ColorMap: ContentId  [not replicated]
- ColorMapContent: Content  [not replicated]
- EmissiveMaskContent: Content
- EmissiveStrength: float
- EmissiveTint: Color3
- LocalTransparencyModifier: float  [hidden, not replicated]
- MetalnessMap: ContentId  [hidden]
- MetalnessMapContent: Content
- NormalMap: ContentId  [hidden]
- NormalMapContent: Content
- ResampleMode: ResamplerMode
- Rotation: float
- RoughnessMap: ContentId  [hidden]
- RoughnessMapContent: Content
- Shiny: float  [not replicated, deprecated]
- Specular: float  [not replicated, deprecated]
- Texture: ContentId
- TextureContent: Content
- TexturePackContent: Content  [RobloxEngine only]
- Transparency: float
- UVOffset: Vector2
- UVScale: Vector2
- ZIndex: int

## DepthOfFieldEffect
Inherits PostEffect. https://create.roblox.com/docs/reference/engine/classes/DepthOfFieldEffect

Properties:
- FarIntensity: float
- FocusDistance: float
- InFocusRadius: float
- NearIntensity: float

## Dialog
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Dialog

Properties:
- BehaviorType: DialogBehaviorType
- ConversationDistance: float
- GoodbyeChoiceActive: boolean
- GoodbyeDialog: string
- InitialPrompt: string
- InUse: boolean
- Purpose: DialogPurpose
- Tone: DialogTone
- TriggerDistance: float
- TriggerOffset: Vector3

Methods:
- :GetCurrentPlayers() -> Instances

Events:
- DialogChoiceSelected(player: Instance, dialogChoice: Instance)

## DialogChoice
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/DialogChoice

Properties:
- GoodbyeChoiceActive: boolean
- GoodbyeDialog: string
- ResponseDialog: string
- UserDialog: string

## DigitsRigDescription
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/DigitsRigDescription

Properties:
- Index1: Instance
- Index1TposeAdjustment: CFrame
- Index2: Instance
- Index2TposeAdjustment: CFrame
- Index3: Instance
- Index3TposeAdjustment: CFrame
- IndexRange: Vector3
- IndexSize: float
- Middle1: Instance
- Middle1TposeAdjustment: CFrame
- Middle2: Instance
- Middle2TposeAdjustment: CFrame
- Middle3: Instance
- Middle3TposeAdjustment: CFrame
- MiddleRange: Vector3
- MiddleSize: float
- Pinky1: Instance
- Pinky1TposeAdjustment: CFrame
- Pinky2: Instance
- Pinky2TposeAdjustment: CFrame
- Pinky3: Instance
- Pinky3TposeAdjustment: CFrame
- PinkyRange: Vector3
- PinkySize: float
- Ring1: Instance
- Ring1TposeAdjustment: CFrame
- Ring2: Instance
- Ring2TposeAdjustment: CFrame
- Ring3: Instance
- Ring3TposeAdjustment: CFrame
- RingRange: Vector3
- RingSize: float
- Side: DigitsRigDescriptionSide
- Thumb1: Instance
- Thumb1TposeAdjustment: CFrame
- Thumb2: Instance
- Thumb2TposeAdjustment: CFrame
- Thumb3: Instance
- Thumb3TposeAdjustment: CFrame
- ThumbRange: Vector3
- ThumbSize: float

Methods:
- :GetFingerControl(fingerIndex: int) -> Vector3
- :GetFingerTip(fingerIndex: int) -> Vector3
- :SetFingerControl(fingerIndex: int, control: Vector3) -> ()
- :SetFingerTip(fingerIndex: int, point: Vector3) -> ()

## DistortionSoundEffect
Inherits SoundEffect. https://create.roblox.com/docs/reference/engine/classes/DistortionSoundEffect

Properties:
- Level: float

## DockWidgetPluginGui
Inherits PluginGui. not creatable. https://create.roblox.com/docs/reference/engine/classes/DockWidgetPluginGui

Properties:
- HostWidgetWasRestored: boolean  [read-only, not replicated]

## DoubleConstrainedValue
Inherits ValueBase. deprecated. https://create.roblox.com/docs/reference/engine/classes/DoubleConstrainedValue

Properties:
- ConstrainedValue: double  [hidden, not replicated]
- MaxValue: double
- MinValue: double
- Value: double  [not replicated]

Events:
- Changed(value: double)
- changed(value: double)  [deprecated]

## DraftsService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/DraftsService

## DragDetector
Inherits ClickDetector. https://create.roblox.com/docs/reference/engine/classes/DragDetector

Properties:
- ActivatedCursorIcon: ContentId
- ActivatedCursorIconContent: Content
- ApplyAtCenterOfMass: boolean
- Axis: Vector3  [not replicated]
- DragFrame: CFrame
- DragStyle: DragDetectorDragStyle
- Enabled: boolean
- GamepadModeSwitchKeyCode: KeyCode
- KeyboardModeSwitchKeyCode: KeyCode
- MaxDragAngle: float
- MaxDragTranslation: Vector3
- MaxForce: float
- MaxTorque: float
- MinDragAngle: float
- MinDragTranslation: Vector3
- Orientation: Vector3
- PermissionPolicy: DragDetectorPermissionPolicy
- ReferenceInstance: Instance
- ResponseStyle: DragDetectorResponseStyle
- Responsiveness: float
- RunLocally: boolean
- SecondaryAxis: Vector3  [not replicated]
- TrackballRadialPullFactor: float
- TrackballRollFactor: float
- VRSwitchKeyCode: KeyCode
- WorldAxis: Vector3  [not replicated]
- WorldSecondaryAxis: Vector3  [not replicated]

Methods:
- :AddConstraintFunction(priority: int, function: Function) -> RBXScriptConnection
- :GetReferenceFrame() -> CFrame
- :RestartDrag() -> ()
- :SetDragStyleFunction(function: Function) -> ()
- :SetPermissionPolicyFunction(function: Function) -> ()

Events:
- DragContinue(playerWhoDragged: Player, cursorRay: Ray, viewFrame: CFrame, vrInputFrame: OptionalCoordinateFrame, isModeSwitchKeyDown: boolean)
- DragEnd(playerWhoDragged: Player)
- DragStart(playerWhoDragged: Player, cursorRay: Ray, viewFrame: CFrame, hitFrame: CFrame, clickedPart: BasePart, vrInputFrame: OptionalCoordinateFrame, isModeSwitchKeyDown: boolean)

## Dragger
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Dragger

Methods:
- :AxisRotate(axis: Axis = X) -> ()
- :MouseDown(mousePart: Instance, pointOnMousePart: Vector3, parts: Instances) -> ()
- :MouseMove(mouseRay: Ray) -> ()
- :MouseUp() -> ()

## DraggerService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/DraggerService

Properties:
- AlignDraggedObjects: boolean  [not replicated]
- AngleSnapEnabled: boolean  [not replicated]
- AngleSnapIncrement: float  [not replicated]
- AnimateHover: boolean  [not replicated]
- CollisionsEnabled: boolean  [not replicated]
- DraggerCoordinateSpace: DraggerCoordinateSpace  [not replicated]
- DraggerMovementMode: DraggerMovementMode  [not replicated]
- GeometrySnapColor: Color3  [not replicated]
- HoverAnimateFrequency: float  [not replicated]
- HoverThickness: float  [not replicated]
- JointsEnabled: boolean  [not replicated]
- LinearSnapEnabled: boolean  [not replicated]
- LinearSnapIncrement: float  [not replicated]
- PartSnapEnabled: boolean  [not replicated, RobloxScript only]
- PivotSnapToGeometry: boolean  [not replicated, RobloxScript only]
- ShowHover: boolean  [not replicated]
- ShowPivotIndicator: boolean  [not replicated]
- UseBoundingBoxes: boolean  [not replicated, RobloxScript only]

## DynamicRotate
Inherits JointInstance. not creatable. https://create.roblox.com/docs/reference/engine/classes/DynamicRotate

Properties:
- BaseAngle: float

## EchoSoundEffect
Inherits SoundEffect. https://create.roblox.com/docs/reference/engine/classes/EchoSoundEffect

Properties:
- Delay: float
- DryLevel: float
- Feedback: float
- WetLevel: float

## EditableImage
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/EditableImage

Properties:
- Size: Vector2  [read-only, not replicated]

Methods:
- :Destroy() -> ()
- :DrawCircle(center: Vector2, radius: int, color: Color3, transparency: float = 0, combineType: ImageCombineType = Overwrite, antiAliasing: AntiAliasing = Enabled, alphaBlendType: ImageAlphaType = Default) -> ()
- :DrawImage(position: Vector2, image: EditableImage, combineType: ImageCombineType = AlphaBlend, alphaBlendType: ImageAlphaType = Default) -> ()
- :DrawImageProjected(projectionSource: EditableMesh | WrapTextureTransfer, projection: ProjectionParams, brushConfig: BrushConfig) -> ()
- :SampleImageProjected(projectionSource: EditableMesh | WrapTextureTransfer, sourceTexture: EditableImage, projectionConfig: ProjectionParams, brushConfig: SampleImageProjectedBrushConfig) -> ()
- :DrawImageTransformed(position: Vector2, scale: Vector2, rotation: float, image: EditableImage, options: Dictionary?) -> ()
- :DrawLine(p1: Vector2, p2: Vector2, color: Color3, transparency: float = 0, combineType: ImageCombineType = Overwrite, antiAliasing: AntiAliasing = Enabled, alphaBlendType: ImageAlphaType = Default) -> ()
- :DrawRectangle(position: Vector2, size: Vector2, color: Color3, transparency: float = 0, combineType: ImageCombineType = Overwrite, alphaBlendType: ImageAlphaType = Default) -> ()
- :ReadPixelsBuffer(position: Vector2, size: Vector2) -> buffer
- :WritePixelsBuffer(position: Vector2, size: Vector2, buffer: buffer) -> ()

## EditableMesh
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/EditableMesh

Properties:
- FixedSize: boolean  [read-only, not replicated, write: RobloxEngine only]

Methods:
- :AddBone(boneProperties: Dictionary) -> int64
- :AddColor(color: Color3, alpha: float) -> int64
- :AddFace(vertexIds: Tuple) -> int64
- :AddNormal(normal: Vector3?) -> int64
- :AddTriangle(vertexId0: int64, vertexId1: int64, vertexId2: int64) -> int64
- :AddUV(uv: Vector2) -> int64
- :AddVertex(p: Vector3) -> int64
- :BatchAdd(attr: MeshAttribute, data: Array) -> Array
- :BatchGetFaceAttributes(attr: MeshAttribute, faceIds: Array) -> Array
- :BatchGetValues(ids: Array) -> Tuple
- :BatchGetVertexAttributes(attr: MeshAttribute, vertexIds: Array) -> Array
- :BatchGetVertexFaceAttributes(attr: MeshAttribute, vertexIds: Array, faceIds: Array) -> Array
- :BatchRemove(faceIds: Array) -> ()
- :BatchSetFaceAttributes(faceIds: Array, attrIdArrays: Array) -> ()
- :BatchSetValues(ids: Array, values: Array) -> ()
- :BatchSetVertexFaceAttributes(vertexIds: Array, faceIds: Array, attrIds: Array) -> ()
- :Clear() -> ()
- :Destroy() -> ()
- :FindClosestPointOnSurface(point: Vector3) -> Tuple
- :FindClosestVertex(toThisPoint: Vector3) -> int64
- :FindVerticesWithinSphere(center: Vector3, radius: float) -> Array
- :GetAdjacentFaces(faceId: int64) -> Array
- :GetAdjacentVertices(vertexId: int64) -> Array
- :GetBoneByName(boneName: string) -> int64
- :GetBoneCFrame(boneId: int64) -> CFrame
- :GetBoneIsVirtual(boneId: int64) -> boolean
- :GetBoneName(boneId: int64) -> string
- :GetBoneParent(boneId: int64) -> int64
- :GetBones() -> Array
- :GetCenter() -> Vector3
- :GetColor(colorId: int64) -> Color3?
- :GetColorAlpha(colorId: int64) -> float?
- :GetColors() -> Array
- :GetFaceColors(faceId: int64) -> Array
- :GetFaceNormals(faceId: int64) -> Array
- :GetFaces() -> Array
- :GetFacesWithAttribute(id: int64) -> Array  [deprecated]
- :GetFacesWithColor(colorId: int64) -> Array
- :GetFacesWithNormal(normalId: int64) -> Array
- :GetFacesWithUV(uvId: int64) -> Array
- :GetFaceUVs(faceId: int64) -> Array
- :GetFaceVertices(faceId: int64) -> Array
- :GetFacsCorrectivePose(actions: Array) -> Tuple
- :GetFacsCorrectivePoses() -> Array
- :GetFacsPose(action: FacsActionUnit) -> Tuple
- :GetFacsPoses() -> Array
- :GetNormal(normalId: int64) -> Vector3?
- :GetNormals() -> Array
- :GetPosition(vertexId: int64) -> Vector3
- :GetSize() -> Vector3
- :GetUV(uvId: int64) -> Vector2?
- :GetUVs() -> Array
- :GetVertexBones(vertexId: int64) -> Array
- :GetVertexBoneWeights(vertexId: int64) -> Array
- :GetVertexColors(vertexId: int64) -> Array
- :GetVertexFaceColor(vertexId: int64, faceId: int64) -> int64
- :GetVertexFaceNormal(vertexId: int64, faceId: int64) -> int64
- :GetVertexFaces(vertexId: int64) -> Array
- :GetVertexFaceUV(vertexId: int64, faceId: int64) -> int64
- :GetVertexNormals(vertexId: int64) -> Array
- :GetVertexUVs(vertexId: int64) -> Array
- :GetVertices() -> Array
- :GetVerticesWithAttribute(id: int64) -> Array  [deprecated]
- :GetVerticesWithColor(colorId: int64) -> Array
- :GetVerticesWithNormal(normalId: int64) -> Array
- :GetVerticesWithUV(uvId: int64) -> Array
- :IdDebugString(id: int64) -> string
- :MergeVertices(mergeTolerance: float) -> Map
- :RaycastLocal(origin: Vector3, direction: Vector3) -> Tuple
- :RemoveBone(boneId: int64) -> ()
- :RemoveFace(faceId: int64) -> ()
- :RemoveUnused() -> Array
- :ResetNormal(normalId: int64) -> ()
- :SetBoneCFrame(boneId: int64, cframe: CFrame) -> ()
- :SetBoneIsVirtual(boneId: int64, virtual: boolean) -> ()
- :SetBoneName(boneId: int64, name: string) -> ()
- :SetBoneParent(boneId: int64, parentBoneId: int64) -> ()
- :SetColor(colorId: int64, color: Color3) -> ()
- :SetColorAlpha(colorId: int64, alpha: float) -> ()
- :SetFaceColors(faceId: int64, ids: Array) -> ()
- :SetFaceNormals(faceId: int64, ids: Array) -> ()
- :SetFaceUVs(faceId: int64, ids: Array) -> ()
- :SetFaceVertices(faceId: int64, ids: Array) -> ()
- :SetFacsBonePose(action: FacsActionUnit, boneId: int64, cframe: CFrame) -> ()
- :SetFacsCorrectivePose(actions: Array, boneIds: Array, cframes: Array) -> ()
- :SetFacsPose(action: FacsActionUnit, boneIds: Array, cframes: Array) -> ()
- :SetNormal(normalId: int64, normal: Vector3) -> ()
- :SetPosition(vertexId: int64, p: Vector3) -> ()
- :SetUV(uvId: int64, uv: Vector2) -> ()
- :SetVertexBones(vertexId: int64, boneIDs: Array) -> ()
- :SetVertexBoneWeights(vertexId: int64, boneWeights: Array) -> ()
- :SetVertexFaceColor(vertexId: int64, faceId: int64, colorId: int64) -> ()
- :SetVertexFaceNormal(vertexId: int64, faceId: int64, normalId: int64) -> ()
- :SetVertexFaceUV(vertexId: int64, faceId: int64, uvId: int64) -> ()
- :Triangulate() -> ()

## EncodingService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/EncodingService

Methods:
- :Base64Decode(input: buffer) -> buffer
- :Base64Encode(input: buffer) -> buffer
- :CompressBuffer(input: buffer, algorithm: CompressionAlgorithm, compressionLevel: int = 1) -> buffer
- :ComputeBufferHash(input: buffer, algorithm: HashAlgorithm) -> buffer
- :ComputeStringHash(input: string, algorithm: HashAlgorithm) -> string
- :DecompressBuffer(input: buffer, algorithm: CompressionAlgorithm) -> buffer
- :GetDecompressedBufferSize(input: buffer, algorithm: CompressionAlgorithm) -> int?

## EqualizerSoundEffect
Inherits SoundEffect. https://create.roblox.com/docs/reference/engine/classes/EqualizerSoundEffect

Properties:
- HighGain: float
- LowGain: float
- MidGain: float

## EulerRotationCurve
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/EulerRotationCurve

Properties:
- RotationOrder: RotationOrder

Methods:
- :GetAnglesAtTime(time: float) -> Array
- :GetRotationAtTime(time: float) -> CFrame
- :X() -> FloatCurve
- :Y() -> FloatCurve
- :Z() -> FloatCurve

## ExperienceInviteOptions
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ExperienceInviteOptions

Properties:
- InviteMessageId: string
- InviteUser: int64
- LaunchData: string
- PromptMessage: string

## ExperienceNotificationService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ExperienceNotificationService

Methods:
- :CanPromptOptInAsync() -> boolean  [yields]
- :PromptOptIn() -> ()

Events:
- OptInPromptClosed()

## Explosion
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Explosion

Properties:
- BlastPressure: float
- BlastRadius: float
- DestroyJointRadiusPercent: float
- ExplosionType: ExplosionType
- LocalTransparencyModifier: float  [hidden, not replicated]
- Position: Vector3
- TimeScale: float
- Visible: boolean

Events:
- Hit(part: BasePart, distance: float)

## FaceControls
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/FaceControls

Properties:
- ChinRaiser: float  [not replicated]
- ChinRaiserUpperLip: float  [not replicated]
- Corrugator: float  [not replicated]
- EyesLookDown: float  [not replicated]
- EyesLookLeft: float  [not replicated]
- EyesLookRight: float  [not replicated]
- EyesLookUp: float  [not replicated]
- FlatPucker: float  [not replicated]
- Funneler: float  [not replicated]
- JawDrop: float  [not replicated]
- JawLeft: float  [not replicated]
- JawRight: float  [not replicated]
- LeftBrowLowerer: float  [not replicated]
- LeftCheekPuff: float  [not replicated]
- LeftCheekRaiser: float  [not replicated]
- LeftDimpler: float  [not replicated]
- LeftEyeClosed: float  [not replicated]
- LeftEyeUpperLidRaiser: float  [not replicated]
- LeftInnerBrowRaiser: float  [not replicated]
- LeftLipCornerDown: float  [not replicated]
- LeftLipCornerPuller: float  [not replicated]
- LeftLipStretcher: float  [not replicated]
- LeftLowerLipDepressor: float  [not replicated]
- LeftNoseWrinkler: float  [not replicated]
- LeftOuterBrowRaiser: float  [not replicated]
- LeftUpperLipRaiser: float  [not replicated]
- LipPresser: float  [not replicated]
- LipsTogether: float  [not replicated]
- LowerLipSuck: float  [not replicated]
- MouthLeft: float  [not replicated]
- MouthRight: float  [not replicated]
- Pucker: float  [not replicated]
- RightBrowLowerer: float  [not replicated]
- RightCheekPuff: float  [not replicated]
- RightCheekRaiser: float  [not replicated]
- RightDimpler: float  [not replicated]
- RightEyeClosed: float  [not replicated]
- RightEyeUpperLidRaiser: float  [not replicated]
- RightInnerBrowRaiser: float  [not replicated]
- RightLipCornerDown: float  [not replicated]
- RightLipCornerPuller: float  [not replicated]
- RightLipStretcher: float  [not replicated]
- RightLowerLipDepressor: float  [not replicated]
- RightNoseWrinkler: float  [not replicated]
- RightOuterBrowRaiser: float  [not replicated]
- RightUpperLipRaiser: float  [not replicated]
- TongueDown: float  [not replicated]
- TongueOut: float  [not replicated]
- TongueUp: float  [not replicated]
- UpperLipSuck: float  [not replicated]

## FaceInstance
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/FaceInstance

Properties:
- Face: NormalId

## Feature
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/Feature

Properties:
- FaceId: NormalId
- InOut: InOut
- LeftRight: LeftRight
- TopBottom: TopBottom

## File
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/File

Properties:
- Size: int64  [hidden, read-only, not replicated, Plugin only]

Methods:
- :GetBinaryContents() -> string  [Plugin only]
- :GetTemporaryId() -> ContentId  [Plugin only]

## FileMesh
Inherits DataModelMesh. https://create.roblox.com/docs/reference/engine/classes/FileMesh

Properties:
- MeshContent: Content
- MeshId: ContentId
- TextureContent: Content
- TextureId: ContentId

## Fire
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Fire

Properties:
- Color: Color3
- Enabled: boolean
- Heat: float  [not replicated]
- LocalTransparencyModifier: float  [hidden, not replicated]
- SecondaryColor: Color3
- Size: float  [not replicated]
- size: float  [not replicated, deprecated]
- TimeScale: float

## Flag
Inherits Tool. deprecated. https://create.roblox.com/docs/reference/engine/classes/Flag

Properties:
- TeamColor: BrickColor

## FlagStand
Inherits Part. deprecated. https://create.roblox.com/docs/reference/engine/classes/FlagStand

Properties:
- TeamColor: BrickColor

Events:
- FlagCaptured(player: Instance)

## FlagStandService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/FlagStandService

## FlangeSoundEffect
Inherits SoundEffect. https://create.roblox.com/docs/reference/engine/classes/FlangeSoundEffect

Properties:
- Depth: float
- Mix: float
- Rate: float

## FloatCurve
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/FloatCurve

Properties:
- Length: int  [read-only, not replicated]

Methods:
- :GetKeyAtIndex(index: int) -> FloatCurveKey
- :GetKeyIndicesAtTime(time: float) -> Array
- :GetKeys() -> Array
- :GetValueAtTime(time: float) -> float?
- :InsertKey(key: FloatCurveKey) -> Array
- :RemoveKeyAtIndex(startingIndex: int, count: int = 1) -> int
- :SetKeys(keys: Array) -> int

## FloorWire
Inherits GuiBase3d. deprecated. https://create.roblox.com/docs/reference/engine/classes/FloorWire

Properties:
- CycleOffset: float
- From: BasePart
- StudsBetweenTextures: float
- Texture: ContentId
- TextureSize: Vector2
- To: BasePart
- Velocity: float
- WireRadius: float

## FluidForceSensor
Inherits SensorBase. https://create.roblox.com/docs/reference/engine/classes/FluidForceSensor

Properties:
- CenterOfPressure: Vector3  [read-only, not replicated]
- Force: Vector3  [read-only, not replicated]
- Torque: Vector3  [read-only, not replicated]

Methods:
- :EvaluateAsync(linearVelocity: Vector3, angularVelocity: Vector3, cframe: CFrame) -> Tuple  [yields]

## Folder
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Folder

## ForceField
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ForceField

Properties:
- Visible: boolean

## FormFactorPart
Inherits BasePart. not creatable. https://create.roblox.com/docs/reference/engine/classes/FormFactorPart

Properties:
- FormFactor: FormFactor  [not replicated, deprecated]
- formFactor: FormFactor  [hidden, not replicated, deprecated]

## Frame
Inherits GuiObject. https://create.roblox.com/docs/reference/engine/classes/Frame

Properties:
- Style: FrameStyle

## FriendPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/FriendPages

## FriendService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/FriendService

## FunctionalTest
Inherits Instance. deprecated. https://create.roblox.com/docs/reference/engine/classes/FunctionalTest

Properties:
- Description: string

Methods:
- :Error(message: string) -> ()
- :Failed(message: string) -> ()
- :Pass(message: string) -> ()
- :Passed(message: string) -> ()
- :Warn(message: string) -> ()

## GamepadService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/GamepadService

Properties:
- GamepadCursorEnabled: boolean  [write: RobloxScript only]

Methods:
- :DisableGamepadCursor() -> ()
- :EnableGamepadCursor(guiObject: GuiObject? = nil) -> ()

## GamePassService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/GamePassService

Methods:
- :PlayerHasPass(player: Player, gamePassId: int64) -> boolean  [yields, deprecated]

## GameSettings
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/GameSettings

Properties:
- VideoCaptureEnabled: boolean  [deprecated, Plugin only]

## GeneratedFolder
Inherits Folder. https://create.roblox.com/docs/reference/engine/classes/GeneratedFolder

Methods:
- :SetPrimaryPart(part: BasePart) -> ()

## GenerationService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/GenerationService

Methods:
- :GenerateMeshAsync(inputs: Dictionary, player: Player, options: Dictionary, intermediateResultCallback: Function?) -> Tuple  [yields]
- :GenerateModelAsync(inputs: GenerateModelInputs, schema: GenerateModelSchema, options: Dictionary?) -> Tuple  [yields]
- :GetGenerationBalanceAsync() -> string  [yields]
- :GetGenerationDetailsAsync(modelIds: Array, input: Dictionary) -> string  [yields]
- :GetGenerationModelSchemaAsync(modelId: string) -> string  [yields]
- :GetModelGenerationStatus(jobIdOrKey: string) -> Dictionary
- :ListGenerationModelsAsync(query: Dictionary) -> string  [yields]
- :LoadGeneratedMeshAsync(generationId: string) -> MeshPart  [yields]
- :LoadModelGenerationResultAsync(jobIdOrKey: string) -> Instance  [yields]
- :SegmentMeshAsync(meshPart: MeshPart, schema: GenerateModelSchema, options: Dictionary?) -> Tuple  [yields]
- :StartModelGenerationAsync(request: Dictionary) -> string  [yields]

## GenericSettings
Inherits ServiceProvider. not creatable. https://create.roblox.com/docs/reference/engine/classes/GenericSettings

## Geometry
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/Geometry

## GeometryService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/GeometryService

Methods:
- :CalculateConstraintsToPreserve(source: Instance, destination: Array, options: Dictionary = nil) -> Array
- :FragmentAsync(part: BasePart, sites: Array, options: Dictionary = nil) -> Array  [yields]
- :GenerateFragmentSites(part: BasePart, options: Dictionary = nil) -> Array
- :IntersectAsync(part: Instance, parts: Array, options: Dictionary = nil) -> Array  [yields]
- :SubtractAsync(part: Instance, parts: Array, options: Dictionary = nil) -> Array  [yields]
- :SplitApartAsync(parts: Array, options: Dictionary = nil) -> Array  [yields]
- :SweepPartAsync(part: BasePart, cframes: Array, options: Dictionary = nil) -> MeshPart  [yields]
- :UnionAsync(part: Instance, parts: Array, options: Dictionary = nil) -> Array  [yields]

## GetTextBoundsParams
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/GetTextBoundsParams

Properties:
- Font: Datatype.Font
- RichText: boolean
- Size: float
- Text: string
- Width: float

## GlobalDataStore
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore

Methods:
- :BatchGetAsync(keys: Array, options: BatchDataStoreGetOptions? = nil) -> Dictionary  [yields]
- :GetAsync(key: string, options: DataStoreGetOptions = nil) -> Tuple  [yields]
- :IncrementAsync(key: string, delta: int = 1, userIds: Array = {}, options: DataStoreIncrementOptions = nil) -> Variant  [yields]
- :OnUpdate(key: string, callback: Function) -> RBXScriptConnection  [deprecated]
- :RemoveAsync(key: string) -> Tuple  [yields]
- :SetAsync(key: string, value: Variant, userIds: Array = {}, options: DataStoreSetOptions = nil) -> Variant  [yields]
- :UpdateAsync(key: string, transformFunction: Function) -> Tuple  [yields]

## GlobalSettings
Inherits GenericSettings. not creatable. https://create.roblox.com/docs/reference/engine/classes/GlobalSettings

Methods:
- :GetFFlag(name: string) -> boolean
- :GetFVariable(name: string) -> string

## Glue
Inherits JointInstance. deprecated. https://create.roblox.com/docs/reference/engine/classes/Glue

Properties:
- F0: Vector3
- F1: Vector3
- F2: Vector3
- F3: Vector3

## GroundController
Inherits ControllerBase. https://create.roblox.com/docs/reference/engine/classes/GroundController

Properties:
- AccelerationTime: float
- BalanceMaxTorque: float
- BalanceSpeed: float
- DecelerationTime: float
- Friction: float
- FrictionWeight: float
- GroundOffset: float
- TurnSpeedFactor: float

## GroupService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/GroupService

Methods:
- :GetAlliesAsync(groupId: int64) -> StandardPages  [yields]
- :GetEnemiesAsync(groupId: int64) -> StandardPages  [yields]
- :GetGroupInfoAsync(groupId: int64) -> Variant  [yields]
- :GetGroupsAsync(userId: User) -> Array  [yields]
- :GetRolesInGroupAsync(userId: User, groupId: int64) -> Variant  [yields]
- :PromptJoinAsync(groupId: int64) -> GroupMembershipStatus  [yields]

## GuiBase
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/GuiBase

## GuiBase2d
Inherits GuiBase. not creatable. https://create.roblox.com/docs/reference/engine/classes/GuiBase2d

Properties:
- AbsolutePosition: Vector2  [read-only, not replicated]
- AbsoluteRotation: float  [read-only, not replicated]
- AbsoluteSize: Vector2  [read-only, not replicated]
- AutoLocalize: boolean
- Localize: boolean  [hidden, not replicated, deprecated]
- RootLocalizationTable: LocalizationTable
- SelectionBehaviorDown: SelectionBehavior
- SelectionBehaviorLeft: SelectionBehavior
- SelectionBehaviorRight: SelectionBehavior
- SelectionBehaviorUp: SelectionBehavior
- SelectionGroup: boolean

Events:
- SelectionChanged(amISelected: boolean, previousSelection: GuiObject, newSelection: GuiObject)

## GuiBase3d
Inherits GuiBase. not creatable. https://create.roblox.com/docs/reference/engine/classes/GuiBase3d

Properties:
- Color: BrickColor  [hidden, not replicated, deprecated]
- Color3: Color3
- Transparency: float
- Visible: boolean

## GuiButton
Inherits GuiObject. not creatable. https://create.roblox.com/docs/reference/engine/classes/GuiButton

Properties:
- AutoButtonColor: boolean
- HoverHapticEffect: HapticEffect
- Modal: boolean
- PressHapticEffect: HapticEffect
- Selected: boolean
- Style: ButtonStyle

Events:
- Activated(inputObject: InputObject, clickCount: int)
- MouseButton1Click()
- MouseButton1Down(x: int, y: int)
- MouseButton1Up(x: int, y: int)
- MouseButton2Click()
- MouseButton2Down(x: int, y: int)
- MouseButton2Up(x: int, y: int)
- SecondaryActivated(inputObject: InputObject)

## GuidRegistryService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/GuidRegistryService

## GuiLabel
Inherits GuiObject. not creatable. https://create.roblox.com/docs/reference/engine/classes/GuiLabel

## GuiMain
Inherits ScreenGui. deprecated. https://create.roblox.com/docs/reference/engine/classes/GuiMain

## GuiObject
Inherits GuiBase2d. not creatable. https://create.roblox.com/docs/reference/engine/classes/GuiObject

Properties:
- Active: boolean
- AnchorPoint: Vector2
- AutomaticSize: AutomaticSize
- BackgroundColor: BrickColor  [hidden, not replicated, deprecated]
- BackgroundColor3: Color3
- BackgroundTransparency: float
- BorderColor: BrickColor  [hidden, not replicated, deprecated]
- BorderColor3: Color3
- BorderMode: BorderMode
- BorderSizePixel: int
- ClipsDescendants: boolean
- Draggable: boolean  [deprecated]
- GuiState: GuiState  [read-only, not replicated]
- InputSink: InputSink  [not replicated]
- Interactable: boolean
- LayoutOrder: int
- NextSelectionDown: GuiObject
- NextSelectionLeft: GuiObject
- NextSelectionRight: GuiObject
- NextSelectionUp: GuiObject
- Position: UDim2
- Rotation: float
- Selectable: boolean
- SelectionImageObject: GuiObject
- SelectionOrder: int
- Size: UDim2
- SizeConstraint: SizeConstraint
- Transparency: float  [hidden, not replicated, deprecated]
- Visible: boolean
- ZIndex: int

Methods:
- :TweenPosition(endPosition: UDim2, easingDirection: EasingDirection = Out, easingStyle: EasingStyle = Quad, time: float = 1, override: boolean = false, callback: Function = nil) -> boolean  [deprecated]
- :TweenSize(endSize: UDim2, easingDirection: EasingDirection = Out, easingStyle: EasingStyle = Quad, time: float = 1, override: boolean = false, callback: Function = nil) -> boolean  [deprecated]
- :TweenSizeAndPosition(endSize: UDim2, endPosition: UDim2, easingDirection: EasingDirection = Out, easingStyle: EasingStyle = Quad, time: float = 1, override: boolean = false, callback: Function = nil) -> boolean  [deprecated]

Events:
- DragBegin(initialPosition: UDim2)  [deprecated]
- DragStopped(x: int, y: int)  [deprecated]
- InputBegan(input: InputObject)
- InputChanged(input: InputObject)
- InputEnded(input: InputObject)
- MouseEnter(x: int, y: int)
- MouseLeave(x: int, y: int)
- MouseMoved(x: int, y: int)
- MouseWheelBackward(x: int, y: int)
- MouseWheelForward(x: int, y: int)
- SelectionGained(inputDirection: GuiNavigationDirection)
- SelectionLost(inputDirection: GuiNavigationDirection)
- TouchLongPress(touchPositions: Array, state: UserInputState)
- TouchPan(touchPositions: Array, totalTranslation: Vector2, velocity: Vector2, state: UserInputState)
- TouchPinch(touchPositions: Array, scale: float, velocity: float, state: UserInputState)
- TouchRotate(touchPositions: Array, rotation: float, velocity: float, state: UserInputState)
- TouchSwipe(swipeDirection: SwipeDirection, numberOfTouches: int)
- TouchTap(touchPositions: Array)

## GuiService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/GuiService

Properties:
- AutoSelectGuiEnabled: boolean
- CoreGuiNavigationEnabled: boolean  [hidden, not replicated]
- GuiNavigationEnabled: boolean
- IsModalDialog: boolean  [read-only, not replicated, deprecated]
- IsWindows: boolean  [read-only, not replicated, deprecated]
- MenuIsOpen: boolean  [read-only, not replicated]
- PreferredTextSize: PreferredTextSize  [read-only, not replicated]
- PreferredTransparency: float  [hidden, read-only, not replicated]
- ReducedMotionEnabled: boolean  [hidden, read-only, not replicated]
- SelectedObject: GuiObject
- TopbarInset: Rect  [read-only, not replicated]
- TouchControlsEnabled: boolean
- ViewportDisplaySize: DisplaySize  [read-only, not replicated]

Methods:
- :AddSelectionParent(selectionName: string, selectionParent: Instance) -> ()  [deprecated]
- :AddSelectionTuple(selectionName: string, selections: Tuple) -> ()  [deprecated]
- :CloseInspectMenu() -> ()
- :DismissNotification(notificationId: string) -> boolean
- :GetEmotesMenuOpen() -> boolean
- :GetGameplayPausedNotificationEnabled() -> boolean
- :GetGuiInset() -> Tuple
- :GetInsetArea(screenInsets: ScreenInsets) -> Rect
- :GetInspectMenuEnabled() -> boolean
- :InspectPlayerFromHumanoidDescription(humanoidDescription: Instance, name: string) -> ()
- :InspectPlayerFromUserId(userId: User) -> ()
- :IsTenFootInterface() -> boolean
- :RemoveSelectionGroup(selectionName: string) -> ()  [deprecated]
- :Select(selectionParent: Instance) -> ()
- :SendNotification(notificationInfo: NotificationInfo) -> string
- :SetEmotesMenuOpen(isOpen: boolean) -> ()
- :SetGameplayPausedNotificationEnabled(enabled: boolean) -> ()
- :SetInspectMenuEnabled(enabled: boolean) -> ()

Events:
- MenuClosed()
- MenuOpened()

## HandleAdornment
Inherits PVAdornment. not creatable. https://create.roblox.com/docs/reference/engine/classes/HandleAdornment

Properties:
- AdornCullingMode: AdornCullingMode
- AlwaysOnTop: boolean
- CFrame: CFrame
- SizeRelativeOffset: Vector3
- ZIndex: int

Events:
- MouseButton1Down()
- MouseButton1Up()
- MouseEnter()
- MouseLeave()

## Handles
Inherits HandlesBase. https://create.roblox.com/docs/reference/engine/classes/Handles

Properties:
- Faces: Faces
- Style: HandlesStyle

Events:
- MouseButton1Down(face: NormalId)
- MouseButton1Up(face: NormalId)
- MouseDrag(face: NormalId, distance: float)
- MouseEnter(face: NormalId)
- MouseLeave(face: NormalId)

## HandlesBase
Inherits PartAdornment. not creatable. https://create.roblox.com/docs/reference/engine/classes/HandlesBase

## HapticEffect
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/HapticEffect

Properties:
- Looped: boolean
- Position: Vector3
- Radius: float
- Type: HapticEffectType

Methods:
- :Play() -> ()
- :GetWaveformKeys() -> Array
- :SetWaveformKeys(keys: Array) -> ()
- :Stop() -> ()

Events:
- Ended()

## HapticService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/HapticService

Methods:
- :GetMotor(inputType: UserInputType, vibrationMotor: VibrationMotor) -> Tuple
- :IsMotorSupported(inputType: UserInputType, vibrationMotor: VibrationMotor) -> boolean
- :IsVibrationSupported(inputType: UserInputType) -> boolean
- :SetMotor(inputType: UserInputType, vibrationMotor: VibrationMotor, vibrationValues: Tuple) -> ()

## Hat
Inherits Accoutrement. deprecated. https://create.roblox.com/docs/reference/engine/classes/Hat

## HeapProfilerService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/HeapProfilerService

Methods:
- :ClientRequestDataAsync(player: Player) -> string  [yields, Plugin only]
- :ServerRequestDataAsync() -> string  [yields, Plugin only]

Events:
- OnNewData(player: Player, jsonString: buffer, id: int, compressedLength: int, uncompressedLength: int)  [Plugin only]

## HeightmapImporterService
Inherits Instance. service. https://create.roblox.com/docs/reference/engine/classes/HeightmapImporterService

## HiddenSurfaceRemovalAsset
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/HiddenSurfaceRemovalAsset

## Highlight
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Highlight

Properties:
- Adornee: Instance
- DepthMode: HighlightDepthMode
- Enabled: boolean
- FillColor: Color3
- FillTransparency: float
- OutlineColor: Color3
- OutlineTransparency: float
