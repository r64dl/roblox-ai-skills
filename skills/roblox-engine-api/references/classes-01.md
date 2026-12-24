# Classes: Accessory to ChangeHistoryService

Generated from Roblox creator-docs (CC BY 4.0), Studio 0.751.0.7511598. Names, signatures and tags only.

## Accessory
Inherits Accoutrement. https://create.roblox.com/docs/reference/engine/classes/Accessory

Properties:
- AccessoryType: AccessoryType

## AccessoryDescription
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AccessoryDescription

Properties:
- AccessoryType: AccessoryType
- AssetId: int64
- Instance: Instance
- IsLayered: boolean
- Order: int
- Position: Vector3
- Puffiness: float  [deprecated]
- Rotation: Vector3
- Scale: Vector3

Methods:
- :GetAppliedInstance() -> Instance

## Accoutrement
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Accoutrement

Properties:
- AttachmentForward: Vector3  [hidden, not replicated]
- AttachmentPoint: CFrame
- AttachmentPos: Vector3  [hidden, not replicated]
- AttachmentRight: Vector3  [hidden, not replicated]
- AttachmentUp: Vector3  [hidden, not replicated]

## Actor
Inherits Model. https://create.roblox.com/docs/reference/engine/classes/Actor

Methods:
- :BindToMessage(topic: string, function: Function) -> RBXScriptConnection
- :BindToMessageParallel(topic: string, function: Function) -> RBXScriptConnection
- :SendMessage(topic: string, message: Tuple) -> ()

## AdGui
Inherits SurfaceGuiBase. https://create.roblox.com/docs/reference/engine/classes/AdGui

Properties:
- AdShape: AdShape
- EnableVideoAds: boolean
- FallbackImage: ContentId
- FallbackImageContent: Content
- Status: AdUnitStatus  [read-only, not replicated]

Callbacks:
- OnAdEvent(eventInfo: Dictionary) -> boolean  [deprecated]

## AdPortal
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AdPortal

Properties:
- PortalInvalidReason: string  [read-only, not replicated, not scriptable]
- Status: AdUnitStatus  [read-only, not replicated]

## AdService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/AdService

Methods:
- :CreateAdRewardFromDevProductId(devProductId: int64) -> AdReward
- :GetAdAvailabilityNowAsync(adFormat: AdFormat) -> GetAdAvailabilityNowResult  [yields]
- :GetCampaignEligibilityAsync(campaignId: string, player: Player? = nil) -> GetCampaignEligibilityResult  [yields]
- :RegisterAdOpportunityAsync(instance: Instance, placementId: int64?) -> ()  [yields]
- :RegisterDisclosureButton(disclosureButton: GuiButton, adIntegrationPlacementId: string) -> ()
- :RegisterImpressionSource(instance: Instance, adIntegrationPlacementId: string) -> ()
- :ShowRewardedVideoAdAsync(player: Player, reward: AdReward, placementId: int64?) -> ShowAdResult  [yields]
- :ShowVideoAd() -> ()  [deprecated]
- :UnregisterAdOpportunity(instance: Instance) -> ()

Events:
- VideoAdClosed(adShown: boolean)  [deprecated]

## AdvancedDragger
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AdvancedDragger

## AirController
Inherits ControllerBase. https://create.roblox.com/docs/reference/engine/classes/AirController

Properties:
- BalanceMaxTorque: float
- BalanceSpeed: float
- MaintainAngularMomentum: boolean
- MaintainLinearMomentum: boolean
- MoveMaxForce: float
- TurnMaxTorque: float
- TurnSpeedFactor: float

## AlignOrientation
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/AlignOrientation

Properties:
- AlignType: AlignType
- CFrame: CFrame
- LookAtPosition: Vector3  [not replicated]
- MaxAngularVelocity: float
- MaxTorque: float
- Mode: OrientationAlignmentMode
- PrimaryAxis: Vector3  [not replicated]
- PrimaryAxisOnly: boolean
- ReactionTorqueEnabled: boolean
- Responsiveness: float
- RigidityEnabled: boolean
- SecondaryAxis: Vector3  [not replicated]

## AlignPosition
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/AlignPosition

Properties:
- ApplyAtCenterOfMass: boolean
- ForceLimitMode: ForceLimitMode
- ForceRelativeTo: ActuatorRelativeTo
- MaxAxesForce: Vector3
- MaxForce: float
- MaxVelocity: float
- Mode: PositionAlignmentMode
- Position: Vector3
- ReactionForceEnabled: boolean
- Responsiveness: float
- RigidityEnabled: boolean

## AnalyticsService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/AnalyticsService

Properties:
- ApiKey: string  [deprecated, LocalUser only]

Methods:
- :FireCustomEvent(player: Instance, eventCategory: string, customData: Variant) -> ()  [deprecated]
- :FireEvent(category: string, value: Variant) -> ()  [deprecated]
- :FireInGameEconomyEvent(player: Instance, itemName: string, economyAction: AnalyticsEconomyAction, itemCategory: string, amount: int, currency: string, location: Variant, customData: Variant) -> ()  [deprecated]
- :FireLogEvent(player: Instance, logLevel: AnalyticsLogLevel, message: string, debugInfo: Variant, customData: Variant) -> ()  [deprecated]
- :FirePlayerProgressionEvent(player: Instance, category: string, progressionStatus: AnalyticsProgressionStatus, location: Variant, statistics: Variant, customData: Variant) -> ()  [deprecated]
- :GetPlayerSegmentsAsync(player: Player) -> Dictionary  [yields]
- :LogCustomEvent(player: Player, eventName: string, value: double = 1, customFields: Dictionary = nil) -> ()
- :LogEconomyEvent(player: Player, flowType: AnalyticsEconomyFlowType, currencyType: string, amount: float, endingBalance: float, transactionType: string, itemSku: string, customFields: Dictionary = nil) -> ()
- :LogFunnelStepEvent(player: Player, funnelName: string, funnelSessionId: string, step: int = 1, stepName: string, customFields: Dictionary = nil) -> ()
- :LogJourneyEvent(player: Player, journeyName: string, nodeName: string, journeySessionId: string, customFields: Dictionary = nil) -> ()
- :LogOnboardingFunnelStepEvent(player: Player, step: int, stepName: string, customFields: Dictionary = nil) -> ()
- :LogProgressionCompleteEvent(player: Player, progressionPathName: string, level: int, levelName: string, customFields: Dictionary = nil) -> ()
- :LogProgressionEvent(player: Player, progressionPathName: string, status: AnalyticsProgressionType, level: int, levelName: string, customFields: Dictionary = nil) -> ()
- :LogProgressionFailEvent(player: Player, progressionPathName: string, level: int, levelName: string, customFields: Dictionary = nil) -> ()
- :LogProgressionStartEvent(player: Player, progressionPathName: string, level: int, levelName: string, customFields: Dictionary = nil) -> ()

## AngularVelocity
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/AngularVelocity

Properties:
- AngularVelocity: Vector3
- MaxTorque: float
- ReactionTorqueEnabled: boolean
- RelativeTo: ActuatorRelativeTo

## Animation
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Animation

Properties:
- AnimationContent: Content
- AnimationId: ContentId

## AnimationClip
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/AnimationClip

Properties:
- Length: float  [read-only, not replicated]
- Loop: boolean
- Priority: AnimationPriority

## AnimationClipProvider
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/AnimationClipProvider

Methods:
- :AddAnimatedImageClipAsync(content: Content, clipName: string, frames: { { FrameName: string, Duration: number } }) -> ()  [yields]
- :GetAnimatedImageClipFramesAsync(content: Content, clipName: string) -> { { FrameName: string, Duration: number } }  [yields]
- :GetAnimatedImageClipsAsync(content: Content) -> List<string>  [yields]
- :GetAnimatedImageClipsChangedSignal(content: Content) -> RBXScriptSignal
- :GetAnimatedImageFrameIndexAtTimeAsync(content: Content, clipName: string, timePosition: double) -> int  [yields]
- :GetAnimationClip(assetId: ContentId) -> AnimationClip  [deprecated, Plugin only]
- :GetAnimationClipAsync(assetId: ContentId) -> AnimationClip  [yields]
- :GetAnimationClipById(assetId: int64, useCache: boolean) -> AnimationClip  [deprecated, Plugin only]
- :GetAnimations(userId: User) -> Instance  [yields, deprecated]
- :GetAnimationsAsync(userId: User) -> Instance  [yields]
- :GetClipEvaluatorAsync(assetId: ContentId) -> ClipEvaluator  [yields]
- :RegisterActiveAnimationClip(animationClip: AnimationClip) -> ContentId
- :RegisterAnimationClip(animationClip: AnimationClip) -> ContentId

## AnimationConstraint
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint

Properties:
- AngularDamping: float
- AngularStrength: float
- IsKinematic: boolean
- LinearDamping: float
- LinearStrength: float
- MaxForce: float
- MaxTorque: float
- Transform: CFrame

## AnimationController
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AnimationController

Methods:
- :GetPlayingAnimationTracks() -> Array  [deprecated]
- :LoadAnimation(animation: Animation) -> AnimationTrack  [deprecated]

Events:
- AnimationPlayed(animationTrack: AnimationTrack)  [deprecated]

## AnimationNodeDefinition
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AnimationNodeDefinition

Properties:
- NodeId: string
- NodeType: AnimationNodeType

Methods:
- :AddInputPin(pin: string) -> ()
- :GetOrderedInputPinNames() -> Array
- :RemoveInputPin(pin: string) -> ()
- :SetOrderedInputPinNames(pins: Array) -> ()

Events:
- InputPinsChanged()

## AnimationPlayer
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AnimationPlayer

Properties:
- AnimationContent: Content
- AutoPlay: boolean
- Enabled: boolean
- IsPlaying: boolean  [read-only, not replicated]
- Loop: boolean
- Speed: float
- TimePosition: double  [not replicated]

Methods:
- :GetParameter(name: string) -> Variant
- :Pause() -> ()
- :Play() -> ()
- :SetParameter(name: string, value: Variant) -> ()
- :Stop() -> ()

Events:
- Ended()
- Stopped()

## AnimationRigData
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AnimationRigData

## AnimationTrack
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/AnimationTrack

Properties:
- Animation: Animation  [read-only, not replicated]
- IsPlaying: boolean  [read-only, not replicated]
- Length: float  [read-only, not replicated]
- Looped: boolean
- Priority: AnimationPriority
- Speed: float  [read-only, not replicated]
- TimePosition: float  [not replicated]
- WeightCurrent: float  [read-only, not replicated]
- WeightTarget: float  [read-only, not replicated]

Methods:
- :AdjustSpeed(speed: float = 1) -> ()
- :AdjustWeight(weight: float = 1, fadeTime: float = 0.100000001) -> ()
- :GetMarkerReachedSignal(name: string) -> RBXScriptSignal
- :GetParameter(key: string) -> Variant
- :GetParameterDefaults() -> Dictionary
- :GetTimeOfKeyframe(keyframeName: string) -> double
- :Play(fadeTime: float = 0.100000001, weight: float = 1, speed: float = 1) -> ()
- :SetParameter(key: string, value: Variant) -> ()
- :Stop(fadeTime: float = 0.100000001) -> ()

Events:
- DidLoop()
- Ended()
- KeyframeReached(keyframeName: string)
- Stopped()

## AnimationValueNodeDefinition
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AnimationValueNodeDefinition

Properties:
- NodeId: string
- NodeType: AnimationValueNodeType

## AnimationValueOutputDefinition
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AnimationValueOutputDefinition

## Animator
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Animator

Properties:
- EvaluationThrottled: boolean  [read-only, not replicated]
- PreferLodEnabled: boolean

Methods:
- :ApplyJointVelocities(motors: Variant) -> ()
- :GetPlayingAnimationTracks() -> Array
- :GetTrackByAnimationId(animationId: ContentId) -> AnimationTrack?
- :LoadAnimation(animation: Animation) -> AnimationTrack
- :StepAnimations(deltaTime: float) -> ()

Events:
- AnimationPlayed(animationTrack: AnimationTrack)

## ArcHandles
Inherits HandlesBase. https://create.roblox.com/docs/reference/engine/classes/ArcHandles

Properties:
- Axes: Axes

Events:
- MouseButton1Down(axis: Axis)
- MouseButton1Up(axis: Axis)
- MouseDrag(axis: Axis, relativeAngle: float, deltaRadius: float)
- MouseEnter(axis: Axis)
- MouseLeave(axis: Axis)

## AssetDeliveryProxy
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/AssetDeliveryProxy

Properties:
- Interface: string
- Port: int
- StartServer: boolean

## AssetPatchSettings
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/AssetPatchSettings

Properties:
- ContentId: string
- OutputPath: string
- PatchId: string

## AssetService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/AssetService

Properties:
- AllowInsertFreeAssets: boolean  [RobloxScript only]

Methods:
- :ComposeDecalAsync(decal: Decal, layers: Array) -> ()  [yields]
- :CreateAssetAsync(object: Object, assetType: AssetType, requestParameters: Dictionary = nil) -> Tuple  [yields]
- :CreateAssetVersionAsync(object: Object, assetType: AssetType, assetId: int64, requestParameters: Dictionary = nil) -> Tuple  [yields]
- :CreateDataModelContentAsync(content: Content, options: Dictionary?) -> Tuple  [yields]
- :CreateDecalAsync(content: Dictionary) -> Decal  [yields]
- :CreateEditableImage(editableImageOptions: Dictionary?) -> EditableImage
- :CreateEditableImageAsync(content: Content, editableImageOptions: Dictionary?) -> EditableImage  [yields]
- :CreateEditableMesh(editableMeshOptions: Dictionary?) -> EditableMesh
- :CreateEditableMeshAsync(content: Content, editableMeshOptions: Dictionary?) -> EditableMesh  [yields]
- :CreateMeshPartAsync(meshContent: Content, options: Dictionary = nil) -> MeshPart  [yields]
- :CreatePlaceAsync(placeName: string, templatePlaceID: int64, description: string) -> int64  [yields]
- :CreatePlaceInPlayerInventoryAsync(player: Instance, placeName: string, templatePlaceID: int64, description: string) -> int64  [yields]
- :CreatePlatformContentAsync(object: Object, assetType: AssetType, options: Dictionary?) -> Content  [yields]
- :CreateSurfaceAppearanceAsync(content: Dictionary) -> SurfaceAppearance  [yields]
- :GetAssetIdsForPackage(packageAssetId: int64) -> Array  [yields, deprecated]
- :GetAssetIdsForPackageAsync(packageAssetId: int64) -> Array  [yields]
- :GetAudioMetadataAsync(idList: Array) -> Array  [yields]
- :GetBundleDetailsAsync(bundleId: int64) -> Dictionary  [yields]
- :GetComposedDecalLayers(decal: Decal) -> { { [string]: Content | Vector2 } }
- :GetCreatorAssetID(creationID: int64) -> int64  [yields, deprecated]
- :GetGamePlacesAsync() -> Instance  [yields]
- :LoadAssetAsync(assetId: int64) -> Instance  [yields]
- :PromptCreatePlatformContentAsync(player: Player, object: Object, assetType: AssetType) -> Tuple  [yields]
- :PromptImportAnimationClipFromVideoAsync(player: Player, progressCallback: Function) -> Tuple  [yields]
- :SavePlaceAsync(requestParameters: Dictionary?) -> ()  [yields]
- :SearchAudio(searchParameters: AudioSearchParams) -> AudioPages  [yields, deprecated]
- :SearchAudioAsync(searchParameters: AudioSearchParams) -> AudioPages  [yields]

## Atmosphere
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Atmosphere

Properties:
- Color: Color3
- Decay: Color3
- Density: float
- Glare: float
- Haze: float
- Offset: float
- StartDistance: float

## AtmosphereSensor
Inherits SensorBase. https://create.roblox.com/docs/reference/engine/classes/AtmosphereSensor

Properties:
- AirDensity: float  [read-only, not replicated]
- RelativeWindVelocity: Vector3  [read-only, not replicated]

## Attachment
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Attachment

Properties:
- Axis: Vector3  [not replicated]
- CFrame: CFrame
- Orientation: Vector3  [hidden, not replicated]
- Position: Vector3  [hidden, not replicated]
- Rotation: Vector3  [hidden, not replicated, deprecated]
- SecondaryAxis: Vector3  [not replicated]
- Visible: boolean
- WorldAxis: Vector3  [not replicated]
- WorldCFrame: CFrame  [not replicated]
- WorldOrientation: Vector3  [hidden, not replicated]
- WorldPosition: Vector3  [hidden, not replicated]
- WorldRotation: Vector3  [hidden, read-only, not replicated, deprecated]
- WorldSecondaryAxis: Vector3  [not replicated]

Methods:
- :GetAxis() -> Vector3  [deprecated]
- :GetConstraints() -> List<Constraint>
- :GetSecondaryAxis() -> Vector3  [deprecated]
- :SetAxis(axis: Vector3) -> ()  [deprecated]
- :SetSecondaryAxis(axis: Vector3) -> ()  [deprecated]

## AudioAnalyzer
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioAnalyzer

Properties:
- PeakLevel: float  [read-only, not replicated]
- RmsLevel: float  [read-only, not replicated]
- SpectrumEnabled: boolean
- WindowSize: AudioWindowSize

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>
- :GetSpectrum() -> List<number>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioChannelMixer
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioChannelMixer

Properties:
- Layout: AudioChannelLayout

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioChannelSplitter
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioChannelSplitter

Properties:
- Layout: AudioChannelLayout

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioChorus
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioChorus

Properties:
- Bypass: boolean
- Depth: float
- Mix: float
- Rate: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioCompressor
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioCompressor

Properties:
- Attack: float
- Bypass: boolean
- MakeupGain: float
- Ratio: float
- Release: float
- Threshold: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioDeviceInput
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioDeviceInput

Properties:
- AccessType: AccessModifierType
- Active: boolean  [write: RobloxScript only]
- IsReady: boolean  [read-only, not replicated, RobloxScript only]
- Muted: boolean
- Player: Player
- Volume: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>
- :GetUserIdAccessList() -> List<number>
- :SetUserIdAccessList(userIds: List<number>) -> ()

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioDeviceOutput
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioDeviceOutput

Properties:
- Player: Player

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioDistortion
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioDistortion

Properties:
- Bypass: boolean
- Level: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioEcho
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioEcho

Properties:
- Bypass: boolean
- DelayTime: float
- DryLevel: float
- Feedback: float
- RampTime: float
- WetLevel: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioEmitter
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioEmitter

Properties:
- AcousticSimulationEnabled: boolean
- AngleAttenuation: BinaryString  [RobloxEngine only]
- AudioInteractionGroup: string
- DistanceAttenuation: BinaryString  [RobloxEngine only]
- DistanceAttenuationBounds: NumberRange
- DistanceAttenuationMode: DistanceAttenuationMode
- PositionInstance: Instance
- PositionType: EmitterPositionType
- SimulationFidelity: AudioSimulationFidelity  [deprecated]

Methods:
- :GetAngleAttenuation() -> Dictionary
- :GetAudibilityFor(listener: AudioListener) -> float
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetDistanceAttenuation() -> Dictionary
- :GetInputPins() -> List<string>
- :GetInteractingListeners() -> List<AudioListener>
- :GetOutputPins() -> List<string>
- :SetAngleAttenuation(curve: Dictionary) -> ()
- :SetDistanceAttenuation(curve: Dictionary) -> ()

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioEqualizer
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioEqualizer

Properties:
- Bypass: boolean
- HighGain: float
- LowGain: float
- MidGain: float
- MidRange: NumberRange

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioFader
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioFader

Properties:
- Bypass: boolean
- Volume: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioFilter
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioFilter

Properties:
- Bypass: boolean
- FilterType: AudioFilterType
- Frequency: float
- Gain: float
- Q: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetGainAt(frequency: float) -> float
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioFlanger
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioFlanger

Properties:
- Bypass: boolean
- Depth: float
- Mix: float
- Rate: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioGate
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioGate

Properties:
- Attack: float
- Bypass: boolean
- Release: float
- Threshold: NumberRange

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioLimiter
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioLimiter

Properties:
- Bypass: boolean
- MaxLevel: float
- Release: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioListener
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioListener

Properties:
- AcousticSimulationEnabled: boolean
- AngleAttenuation: BinaryString  [RobloxEngine only]
- AudioInteractionGroup: string
- DistanceAttenuation: BinaryString  [RobloxEngine only]
- PositionInstance: Instance
- PositionType: ListenerPositionType
- SimulationFidelity: AudioSimulationFidelity  [deprecated]

Methods:
- :GetAngleAttenuation() -> Dictionary
- :GetAudibilityFor(emitter: AudioEmitter) -> float
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetDistanceAttenuation() -> Dictionary
- :GetInputPins() -> List<string>
- :GetInteractingEmitters() -> List<AudioEmitter>
- :GetOutputPins() -> List<string>
- :SetAngleAttenuation(curve: Dictionary) -> ()
- :SetDistanceAttenuation(curve: Dictionary) -> ()

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/AudioPages

## AudioPitchShifter
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioPitchShifter

Properties:
- Bypass: boolean
- Pitch: float
- WindowSize: AudioWindowSize

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioPlayer
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioPlayer

Properties:
- Asset: ContentId
- AssetId: string  [hidden, not replicated, deprecated]
- AudioContent: Content
- AutoLoad: boolean
- AutoPlay: boolean
- IsPlaying: boolean  [write: RobloxEngine only]
- IsReady: boolean  [read-only, not replicated]
- Looping: boolean
- LoopRegion: NumberRange
- PlaybackRegion: NumberRange
- PlaybackSpeed: double
- TimeLength: double  [read-only, not replicated]
- TimePosition: double
- Volume: float

Methods:
- :Cancel(actionId: int64?) -> boolean
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>
- :GetWaveformAsync(timeRange: NumberRange, samples: int) -> List<number>  [yields]
- :Play(atTime: double?) -> int64?
- :Stop(atTime: double?) -> int64?

Events:
- Ended()
- Looped()
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioRecorder
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioRecorder

Properties:
- IsRecording: boolean  [write: RobloxEngine only]
- Layout: AudioChannelLayout
- TimeLength: double  [read-only, not replicated]

Methods:
- :CanRecordAsync() -> boolean  [yields]
- :Clear() -> ()
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>
- :GetTemporaryContent() -> Content
- :GetUnrecordableInstancesAsync() -> List<Instance>  [yields]
- :RecordAsync() -> ()  [yields]
- :Stop() -> ()

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioReverb
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioReverb

Properties:
- Bypass: boolean
- DecayRatio: float
- DecayTime: float
- Density: float
- Diffusion: float
- DryLevel: float
- EarlyDelayTime: float
- HighCutFrequency: float
- LateDelayTime: float
- LowShelfFrequency: float
- LowShelfGain: float
- ReferenceFrequency: float
- WetLevel: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioSearchParams
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioSearchParams

Properties:
- Album: string
- Artist: string
- AudioSubType: AudioSubType
- AudioSubtype: AudioSubType  [not replicated, deprecated]
- MaxDuration: int
- MaxPageSize: int
- MinDuration: int
- SearchKeyword: string
- SortType: AudioSortType
- Tag: string
- Title: string

## AudioSpeechToText
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioSpeechToText

Properties:
- Enabled: boolean
- Text: string
- VoiceDetected: boolean  [read-only, not replicated]

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioStreamReader
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioStreamReader

Properties:
- Layout: AudioChannelLayout
- SampleFormat: AudioSampleFormat  [read-only, not replicated]
- SampleRate: int  [read-only, not replicated]
- WindowSize: AudioWindowSize

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>
- :Peek(into: List<buffer>) -> int
- :Read(into: List<buffer>) -> int

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioStreamWriter
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioStreamWriter

Properties:
- Layout: AudioChannelLayout
- SampleFormat: AudioSampleFormat  [read-only, not replicated]
- SampleRate: int  [read-only, not replicated]
- WindowSize: AudioWindowSize

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>
- :Space() -> int
- :Write(audioBuffer: List<buffer>) -> int

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioTextToSpeech
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioTextToSpeech

Properties:
- AutoLocalize: boolean
- IsLoaded: boolean  [read-only, not replicated]
- IsPlaying: boolean  [write: RobloxEngine only]
- Looping: boolean
- Pitch: float
- PlaybackSpeed: float
- Speed: float
- Text: string
- TimeLength: double  [read-only, not replicated]
- TimePosition: double
- VoiceId: string
- Volume: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>
- :GetWaveformAsync(timeRange: NumberRange, samples: int) -> List<number>  [yields]
- :LoadAsync() -> AssetFetchStatus  [yields]
- :Pause() -> ()
- :Play() -> ()
- :Unload() -> ()

Events:
- Ended()
- Looped()
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AudioTremolo
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AudioTremolo

Properties:
- Bypass: boolean
- Depth: float
- Duty: float
- Frequency: float
- Shape: float
- Skew: float
- Square: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## AvatarAccessoryRules
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AvatarAccessoryRules

Properties:
- AccessoryMode: AvatarSettingsAccessoryMode
- BackAccessoryOverride: int64  [not replicated]
- EnableEmissives: boolean
- EnableSound: boolean
- EnableSpawnEffects: boolean
- EnableVFX: boolean
- FaceAccessoryOverride: int64  [not replicated]
- FrontAccessoryOverride: int64  [not replicated]
- HairAccessoryOverride: int64  [not replicated]
- HeadAccessoryOverride: int64  [not replicated]
- LimitBounds: Vector3
- LimitMethod: AvatarSettingsAccessoryLimitMethod
- NeckAccessoryOverride: int64  [not replicated]
- ShoulderAccessoryOverride: int64  [not replicated]
- WaistAccessoryOverride: int64  [not replicated]

## AvatarAnimationRules
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AvatarAnimationRules

Properties:
- AnimationPacksMode: AvatarSettingsAnimationPacksMode
- ClimbAnimationOverride: int64  [not replicated]
- FallAnimationOverride: int64  [not replicated]
- IdleAltAnimationOverride: int64  [not replicated]
- IdleAnimationOverride: int64  [not replicated]
- JumpAnimationOverride: int64  [not replicated]
- MoodAnimationOverride: int64  [not replicated]
- RunAnimationOverride: int64  [not replicated]
- SwimAnimationOverride: int64  [not replicated]
- SwimIdleAnimationOverride: int64  [not replicated]
- WalkAnimationOverride: int64  [not replicated]

## AvatarBodyRules
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AvatarBodyRules

Properties:
- AvatarType: GameAvatarType
- BuildMode: AvatarSettingsBuildMode
- CustomBuildBodyType: NumberRange
- CustomBuildHead: NumberRange
- CustomBuildHeight: NumberRange
- CustomBuildProportions: NumberRange
- CustomBuildWidth: NumberRange
- CustomWorldHeight: NumberRange
- HeadOverride: int64  [not replicated]
- LeftArmOverride: int64  [not replicated]
- LeftLegOverride: int64  [not replicated]
- RightArmOverride: int64  [not replicated]
- RightLegOverride: int64  [not replicated]
- ScaleMode: AvatarSettingsScaleMode
- TorsoOverride: int64  [not replicated]

## AvatarClothingRules
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AvatarClothingRules

Properties:
- ClassicPantsOverride: int64  [not replicated]
- ClassicShirtOverride: int64  [not replicated]
- ClassicTShirtOverride: int64  [not replicated]
- ClothingMode: AvatarSettingsClothingMode
- DressSkirtAccessoryOverride: int64  [not replicated]
- JacketAccessoryOverride: int64  [not replicated]
- LeftShoeAccessoryOverride: int64  [not replicated]
- LimitBounds: Vector3
- PantsAccessoryOverride: int64  [not replicated]
- RightShoeAccessoryOverride: int64  [not replicated]
- ShirtAccessoryOverride: int64  [not replicated]
- ShortsAccessoryOverride: int64  [not replicated]
- SweaterAccessoryOverride: int64  [not replicated]
- TShirtAccessoryOverride: int64  [not replicated]

## AvatarCollisionRules
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AvatarCollisionRules

Properties:
- BodyPartsCollidableOnDeath: boolean
- CollisionMode: AvatarSettingsCollisionMode
- HitboxSize: Vector3
- SingleColliderSize: Vector3
- TouchAndQueryDetectionMode: AvatarSettingsTouchAndQueryDetectionMode

## AvatarCreationService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/AvatarCreationService

Methods:
- :AutoSetupAvatarAsync(player: Player, autoSetupParams: AutoSetupParams, progressCallback: Function?) -> string  [yields]
- :GenerateAvatar2DPreviewAsync(avatarGeneration2dPreviewParams: Dictionary, progressCallback: Function?) -> string  [yields]
- :GenerateAvatarAsync(avatarGenerationParams: Dictionary, progressCallback: Function?) -> string  [yields]
- :GetBatchTokenDetailsAsync(tokenIds: Array) -> Array  [yields]
- :GetValidationRules() -> Dictionary
- :LoadAvatar2DPreviewAsync(previewId: string) -> EditableImage  [yields]
- :LoadGeneratedAvatarAsync(generationId: string) -> HumanoidDescription  [yields]
- :PrepareAvatarForPreviewAsync(humanoidModel: Model) -> ()  [yields]
- :PromptCreateAvatarAssetAsync(tokenId: string, player: Player, assetInstance: Instance, assetType: AvatarAssetType) -> Tuple  [yields]
- :PromptCreateAvatarAsync(tokenId: string, player: Player, humanoidDescription: HumanoidDescription) -> Tuple  [yields]
- :PromptCreateMakeupAsync(player: Player, makeupAssetEntries: Array, thumbnailHeadColor: Color3? = nil) -> Tuple  [yields]
- :PromptSelectAvatarGenerationImageAsync(player: Player) -> string  [yields]
- :RequestAvatarGenerationSessionAsync(player: Player, callback: Function) -> Tuple  [yields]
- :ValidateUGCAccessoryAsync(player: Player? = nil, accessory: Instance = nil, accessoryType: AccessoryType = Unknown) -> Tuple  [yields]
- :ValidateUGCBodyPartAsync(player: Player? = nil, instance: Instance = nil, bodyPart: BodyPart = Head) -> Tuple  [yields]
- :ValidateUGCFullBodyAsync(player: Player? = nil, humanoidDescription: HumanoidDescription = nil) -> Tuple  [yields]

Events:
- AvatarAssetModerationCompleted(assetId: int64, moderationStatus: ModerationStatus)
- AvatarModerationCompleted(outfitId: int64, moderationStatus: ModerationStatus)
- AvatarOutfitModerationCompleted(outfitId: int64, moderationStatus: ModerationStatus, outfitType: OutfitType)

## AvatarEditorService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/AvatarEditorService

Methods:
- :CheckApplyDefaultClothing(humanoidDescription: HumanoidDescription) -> HumanoidDescription  [yields, deprecated]
- :CheckApplyDefaultClothingAsync(humanoidDescription: HumanoidDescription) -> HumanoidDescription  [yields]
- :ConformToAvatarRules(humanoidDescription: HumanoidDescription) -> HumanoidDescription  [yields, deprecated]
- :ConformToAvatarRulesAsync(humanoidDescription: HumanoidDescription) -> HumanoidDescription  [yields]
- :GetAccessoryType(avatarAssetType: AvatarAssetType) -> AccessoryType
- :GetAvatarRules() -> Dictionary  [yields, deprecated]
- :GetAvatarRulesAsync() -> Dictionary  [yields]
- :GetBatchItemDetails(itemIds: Array, itemType: AvatarItemType) -> Array  [yields, deprecated]
- :GetBatchItemDetailsAsync(itemIds: Array, itemType: AvatarItemType) -> Array  [yields]
- :GetBundlesByAssetIdAsync(assetId: int64, limit: int64 = 10) -> CatalogPages  [yields]
- :GetFavorite(itemId: int64, itemType: AvatarItemType) -> boolean  [yields, deprecated]
- :GetFavoriteAsync(itemId: int64, itemType: AvatarItemType) -> boolean  [yields]
- :GetHeadShapesAsync() -> Array  [yields]
- :GetInventory(assetTypes: Array) -> InventoryPages  [yields, deprecated]
- :GetInventoryAsync(assetTypes: Array) -> InventoryPages  [yields]
- :GetItemDetails(itemId: int64, itemType: AvatarItemType) -> Dictionary  [yields, deprecated]
- :GetItemDetailsAsync(itemId: int64, itemType: AvatarItemType) -> Dictionary  [yields]
- :GetOutfitDetails(outfitId: int64) -> Dictionary  [yields, deprecated]
- :GetOutfitDetailsAsync(outfitId: int64) -> Dictionary  [yields]
- :GetOutfits(outfitSource: OutfitSource = All, outfitType: OutfitType = All) -> OutfitPages  [yields, deprecated]
- :GetOutfitsAsync(outfitSource: OutfitSource = All, outfitType: OutfitType = All) -> OutfitPages  [yields]
- :GetRecommendedAssets(assetType: AvatarAssetType, contextAssetId: int64 = 0) -> Array  [yields, deprecated]
- :GetRecommendedAssetsAsync(assetType: AvatarAssetType, contextAssetId: int64 = 0) -> Array  [yields]
- :GetRecommendedBundles(bundleId: int64) -> Array  [yields, deprecated]
- :GetRecommendedBundlesAsync(bundleId: int64) -> Array  [yields]
- :PromptAllowInventoryReadAccess() -> ()
- :PromptCreateOutfit(outfit: HumanoidDescription, rigType: HumanoidRigType, outfitOptions: Dictionary = nil, outfitType: Enum.OutfitType?) -> ()
- :PromptDeleteOutfit(outfitId: int64) -> ()
- :PromptRenameOutfit(outfitId: int64) -> ()
- :PromptSaveAvatar(humanoidDescription: HumanoidDescription, rigType: HumanoidRigType) -> ()
- :PromptSetFavorite(itemId: int64, itemType: AvatarItemType, shouldFavorite: boolean) -> ()
- :PromptUpdateOutfit(outfitId: int64, updatedOutfit: HumanoidDescription, rigType: HumanoidRigType) -> ()
- :SearchCatalog(searchParameters: CatalogSearchParams) -> CatalogPages  [yields, deprecated]
- :SearchCatalogAsync(searchParameters: CatalogSearchParams) -> CatalogPages  [yields]

Events:
- PromptAllowInventoryReadAccessCompleted(result: AvatarPromptResult)
- PromptCreateOutfitCompleted(result: AvatarPromptResult, failureType: Variant)
- PromptDeleteOutfitCompleted(result: AvatarPromptResult)
- PromptRenameOutfitCompleted(result: AvatarPromptResult)
- PromptSaveAvatarCompleted(result: AvatarPromptResult, humanoidDescription: HumanoidDescription)
- PromptSetFavoriteCompleted(result: AvatarPromptResult)
- PromptUpdateOutfitCompleted(result: AvatarPromptResult)

## AvatarRules
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/AvatarRules

## Backpack
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Backpack

## BackpackItem
Inherits Model. not creatable. https://create.roblox.com/docs/reference/engine/classes/BackpackItem

Properties:
- TextureContent: Content
- TextureId: ContentId

## BadgeService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/BadgeService

Methods:
- :AwardBadge(userId: User, badgeId: int64) -> boolean  [yields, deprecated]
- :AwardBadgeAsync(userId: User, badgeId: int64) -> boolean  [yields]
- :CheckUserBadgesAsync(userId: User, badgeIds: Array) -> Array  [yields, deprecated]
- :GetBadgeInfoAsync(badgeId: int64) -> Dictionary  [yields]
- :GetUserBadgesAsync(userId: User, badgeIds: Array) -> Array  [yields]
- :IsDisabled(badgeId: int64) -> boolean  [yields, deprecated]
- :IsLegal(badgeId: int64) -> boolean  [yields, deprecated]
- :UserHasBadge(userId: User, badgeId: int64) -> boolean  [yields, deprecated]
- :UserHasBadgeAsync(userId: User, badgeId: int64) -> boolean  [yields]

## BallSocketConstraint
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/BallSocketConstraint

Properties:
- LimitsEnabled: boolean
- MaxFrictionTorque: float
- Radius: float
- Restitution: float
- TwistLimitsEnabled: boolean
- TwistLowerAngle: float
- TwistUpperAngle: float
- UpperAngle: float

## BanHistoryPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/BanHistoryPages

## BaseCoreGuiConfiguration
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/BaseCoreGuiConfiguration

Properties:
- Enabled: boolean

## BasePart
Inherits PVInstance. not creatable. https://create.roblox.com/docs/reference/engine/classes/BasePart

Properties:
- Anchored: boolean
- AssemblyAngularVelocity: Vector3  [not replicated]
- AssemblyCenterOfMass: Vector3  [read-only, not replicated]
- AssemblyLinearVelocity: Vector3  [not replicated]
- AssemblyMass: float  [read-only, not replicated]
- AssemblyRootPart: BasePart  [read-only, not replicated]
- AudioCanCollide: boolean
- BackParamA: float  [hidden, deprecated]
- BackParamB: float  [hidden, deprecated]
- BackSurface: SurfaceType
- BackSurfaceInput: InputType  [hidden, deprecated]
- BottomParamA: float  [hidden, deprecated]
- BottomParamB: float  [hidden, deprecated]
- BottomSurface: SurfaceType
- BottomSurfaceInput: InputType  [hidden, deprecated]
- BrickColor: BrickColor  [not replicated]
- brickColor: BrickColor  [not replicated, deprecated]
- CanCollide: boolean
- CanQuery: boolean
- CanTouch: boolean
- CastShadow: boolean
- CenterOfMass: Vector3  [read-only, not replicated]
- CFrame: CFrame
- CollisionGroup: string  [not replicated]
- CollisionGroupId: int  [not replicated, deprecated]
- Color: Color3  [not replicated]
- CurrentPhysicalProperties: PhysicalProperties  [read-only, not replicated]
- CustomPhysicalProperties: PhysicalProperties
- Elasticity: float  [hidden, not replicated, deprecated]
- EnableFluidForces: boolean
- ExtentsCFrame: CFrame  [read-only, not replicated]
- ExtentsSize: Vector3  [read-only, not replicated]
- Friction: float  [hidden, not replicated, deprecated]
- FrontParamA: float  [hidden, deprecated]
- FrontParamB: float  [hidden, deprecated]
- FrontSurface: SurfaceType
- FrontSurfaceInput: InputType  [hidden, deprecated]
- LeftParamA: float  [hidden, deprecated]
- LeftParamB: float  [hidden, deprecated]
- LeftSurface: SurfaceType
- LeftSurfaceInput: InputType  [hidden, deprecated]
- LocalTransparencyModifier: float  [hidden, not replicated]
- Locked: boolean
- Mass: float  [read-only, not replicated]
- Massless: boolean
- Material: Material
- MaterialVariant: string  [not replicated]
- Orientation: Vector3  [hidden, not replicated]
- PivotOffset: CFrame
- Position: Vector3  [hidden, not replicated]
- ReceiveAge: float  [hidden, read-only, not replicated]
- Reflectance: float
- ResizeableFaces: Faces  [read-only, not replicated]
- ResizeIncrement: int  [read-only, not replicated]
- RightParamA: float  [hidden, deprecated]
- RightParamB: float  [hidden, deprecated]
- RightSurface: SurfaceType
- RightSurfaceInput: InputType  [hidden, deprecated]
- RootPriority: int
- Rotation: Vector3  [not replicated]
- RotVelocity: Vector3  [hidden, deprecated]
- Size: Vector3  [not replicated]
- SpecificGravity: float  [read-only, not replicated, deprecated]
- TopParamA: float  [hidden, deprecated]
- TopParamB: float  [hidden, deprecated]
- TopSurface: SurfaceType
- TopSurfaceInput: InputType  [hidden, deprecated]
- Transparency: float
- Velocity: Vector3  [hidden, deprecated]

Methods:
- :AngularAccelerationToTorque(angAcceleration: Vector3, angVelocity: Vector3 = 0, 0, 0) -> Vector3
- :ApplyAngularImpulse(impulse: Vector3) -> ()
- :ApplyImpulse(impulse: Vector3) -> ()
- :ApplyImpulseAtPosition(impulse: Vector3, position: Vector3) -> ()
- :BindToCollisionSummaries(callback: Function) -> RBXScriptConnection
- :BreakJoints() -> ()  [deprecated]
- :breakJoints() -> ()  [deprecated]
- :CanCollideWith(part: BasePart) -> boolean
- :CanSetNetworkOwnership() -> Tuple
- :GetClosestPointOnSurface(position: Vector3) -> Vector3
- :GetConnectedParts(recursive: boolean = false) -> List<BasePart>
- :GetJoints() -> Instances
- :GetMass() -> float
- :getMass() -> float  [deprecated]
- :GetNetworkOwner() -> Instance
- :GetNetworkOwnershipAuto() -> boolean
- :GetNoCollisionConstraints() -> Instances
- :GetRenderCFrame() -> CFrame  [deprecated]
- :GetRootPart() -> Instance  [deprecated]
- :GetTouchingParts() -> Instances
- :GetVelocityAtPosition(position: Vector3) -> Vector3
- :IntersectAsync(parts: Instances, collisionfidelity: CollisionFidelity = Default, renderFidelity: RenderFidelity = Automatic) -> Instance  [yields]
- :IsGrounded() -> boolean
- :MakeJoints() -> ()  [deprecated]
- :makeJoints() -> ()  [deprecated]
- :Resize(normalId: NormalId, deltaAmount: int) -> boolean
- :resize(normalId: NormalId, deltaAmount: int) -> boolean  [deprecated]
- :SetNetworkOwner(playerInstance: Player = nil) -> ()
- :SetNetworkOwnershipAuto() -> ()
- :SubtractAsync(parts: Instances, collisionfidelity: CollisionFidelity = Default, renderFidelity: RenderFidelity = Automatic) -> Instance  [yields]
- :TorqueToAngularAcceleration(torque: Vector3, angVelocity: Vector3 = 0, 0, 0) -> Vector3
- :UnionAsync(parts: Instances, collisionfidelity: CollisionFidelity = Default, renderFidelity: RenderFidelity = Automatic) -> Instance  [yields]

Events:
- LocalSimulationTouched(part: BasePart)  [deprecated]
- OutfitChanged()  [deprecated]
- StoppedTouching(otherPart: BasePart)  [deprecated]
- Touched(otherPart: BasePart)
- TouchEnded(otherPart: BasePart)

## BasePlayerGui
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/BasePlayerGui

Methods:
- :GetGuiObjectsAtPosition(x: int, y: int) -> Instances

## BaseRemoteEvent
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/BaseRemoteEvent

## BaseScript
Inherits LuaSourceContainer. not creatable. https://create.roblox.com/docs/reference/engine/classes/BaseScript

Properties:
- Disabled: boolean
- Enabled: boolean  [not replicated]
- LinkedSource: ContentId  [deprecated]
- RunContext: RunContext

## BaseWrap
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/BaseWrap

Properties:
- CageMeshContent: Content
- CageMeshId: ContentId
- CageOrigin: CFrame
- CageOriginWorld: CFrame  [read-only, not replicated]
- HSRAssetId: ContentId  [RobloxScript only]
- HSRContent: Content  [RobloxScript only]
- ImportOrigin: CFrame
- ImportOriginWorld: CFrame  [read-only, not replicated]

## Beam
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Beam

Properties:
- Attachment0: Attachment
- Attachment1: Attachment
- Brightness: float
- Color: ColorSequence
- CurveSize0: float
- CurveSize1: float
- Enabled: boolean
- FaceCamera: boolean
- LightEmission: float
- LightInfluence: float
- LocalTransparencyModifier: float  [hidden, not replicated]
- Segments: int
- Texture: ContentId
- TextureContent: Content
- TextureLength: float
- TextureMode: TextureMode
- TextureSpeed: float
- Transparency: NumberSequence
- Width0: float
- Width1: float
- ZOffset: float

Methods:
- :SetTextureOffset(offset: float = 0) -> ()

## BevelMesh
Inherits DataModelMesh. not creatable, deprecated. https://create.roblox.com/docs/reference/engine/classes/BevelMesh

## BillboardGui
Inherits LayerCollector. https://create.roblox.com/docs/reference/engine/classes/BillboardGui

Properties:
- Active: boolean
- Adornee: Instance
- AlwaysOnTop: boolean
- Brightness: float
- ClipsDescendants: boolean
- CurrentDistance: float  [read-only, not replicated]
- DistanceLowerLimit: float  [deprecated]
- DistanceStep: float  [not replicated]
- DistanceUpperLimit: float  [deprecated]
- ExtentsOffset: Vector3
- ExtentsOffsetWorldSpace: Vector3
- LightInfluence: float
- MaxDistance: float
- PlayerToHideFrom: Instance
- Size: UDim2
- SizeOffset: Vector2
- StudsOffset: Vector3
- StudsOffsetWorldSpace: Vector3

## BinaryStringValue
Inherits ValueBase. https://create.roblox.com/docs/reference/engine/classes/BinaryStringValue

Events:
- Changed(value: BinaryString)

## BindableEvent
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/BindableEvent

Methods:
- :Fire(arguments: Tuple) -> ()

Events:
- Event(arguments: Tuple)

## BindableFunction
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/BindableFunction

Methods:
- :Invoke(arguments: Tuple) -> Tuple  [yields]

Callbacks:
- OnInvoke(arguments: Tuple) -> Tuple

## BlockMesh
Inherits BevelMesh. https://create.roblox.com/docs/reference/engine/classes/BlockMesh

## BloomEffect
Inherits PostEffect. https://create.roblox.com/docs/reference/engine/classes/BloomEffect

Properties:
- Intensity: float
- Size: float
- Threshold: float

## BlurEffect
Inherits PostEffect. https://create.roblox.com/docs/reference/engine/classes/BlurEffect

Properties:
- Size: float

## BodyAngularVelocity
Inherits BodyMover. deprecated. https://create.roblox.com/docs/reference/engine/classes/BodyAngularVelocity

Properties:
- AngularVelocity: Vector3
- angularvelocity: Vector3  [not replicated, deprecated]
- MaxTorque: Vector3
- maxTorque: Vector3  [not replicated, deprecated]
- P: float

## BodyColors
Inherits CharacterAppearance. https://create.roblox.com/docs/reference/engine/classes/BodyColors

Properties:
- HeadColor: BrickColor
- HeadColor3: Color3
- LeftArmColor: BrickColor
- LeftArmColor3: Color3
- LeftLegColor: BrickColor
- LeftLegColor3: Color3
- RightArmColor: BrickColor
- RightArmColor3: Color3
- RightLegColor: BrickColor
- RightLegColor3: Color3
- TorsoColor: BrickColor
- TorsoColor3: Color3

## BodyForce
Inherits BodyMover. deprecated. https://create.roblox.com/docs/reference/engine/classes/BodyForce

Properties:
- Force: Vector3
- force: Vector3  [not replicated, deprecated]

## BodyGyro
Inherits BodyMover. deprecated. https://create.roblox.com/docs/reference/engine/classes/BodyGyro

Properties:
- CFrame: CFrame
- cframe: CFrame  [not replicated, deprecated]
- D: float
- MaxTorque: Vector3
- maxTorque: Vector3  [not replicated, deprecated]
- P: float

## BodyMover
Inherits Instance. not creatable, deprecated. https://create.roblox.com/docs/reference/engine/classes/BodyMover

## BodyPartDescription
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/BodyPartDescription

Properties:
- AssetId: int64
- BodyPart: BodyPart
- Color: Color3
- HeadShape: string
- Instance: Instance

## BodyPosition
Inherits BodyMover. deprecated. https://create.roblox.com/docs/reference/engine/classes/BodyPosition

Properties:
- D: float
- MaxForce: Vector3
- maxForce: Vector3  [not replicated, deprecated]
- P: float
- Position: Vector3
- position: Vector3  [not replicated, deprecated]

Methods:
- :GetLastForce() -> Vector3
- :lastForce() -> Vector3  [deprecated]

Events:
- ReachedTarget()

## BodyThrust
Inherits BodyMover. deprecated. https://create.roblox.com/docs/reference/engine/classes/BodyThrust

Properties:
- Force: Vector3
- force: Vector3  [not replicated, deprecated]
- Location: Vector3
- location: Vector3  [not replicated, deprecated]

## BodyVelocity
Inherits BodyMover. deprecated. https://create.roblox.com/docs/reference/engine/classes/BodyVelocity

Properties:
- MaxForce: Vector3
- maxForce: Vector3  [not replicated, deprecated]
- P: float
- Velocity: Vector3
- velocity: Vector3  [not replicated, deprecated]

Methods:
- :GetLastForce() -> Vector3
- :lastForce() -> Vector3

## Bone
Inherits Attachment. https://create.roblox.com/docs/reference/engine/classes/Bone

Properties:
- Transform: CFrame  [not replicated]
- TransformedCFrame: CFrame  [hidden, read-only, not replicated]
- TransformedWorldCFrame: CFrame  [read-only, not replicated]

## BoolValue
Inherits ValueBase. https://create.roblox.com/docs/reference/engine/classes/BoolValue

Properties:
- Value: boolean

Events:
- Changed(value: boolean)
- changed(value: boolean)  [deprecated]

## BoxHandleAdornment
Inherits HandleAdornment. https://create.roblox.com/docs/reference/engine/classes/BoxHandleAdornment

Properties:
- DoubleSided: boolean
- Shading: AdornShading
- Size: Vector3

## BrickColorValue
Inherits ValueBase. https://create.roblox.com/docs/reference/engine/classes/BrickColorValue

Properties:
- Value: BrickColor

Events:
- Changed(value: BrickColor)
- changed(value: BrickColor)  [deprecated]

## BrowserService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/BrowserService

## BubbleChatConfiguration
Inherits TextChatConfigurations. not creatable. https://create.roblox.com/docs/reference/engine/classes/BubbleChatConfiguration

Properties:
- AdorneeName: string
- BackgroundColor3: Color3
- BackgroundTransparency: double
- BubbleDuration: float
- BubblesSpacing: float
- Enabled: boolean
- Font: Enum.Font  [hidden]
- FontFace: Datatype.Font
- LocalPlayerStudsOffset: Vector3
- MaxBubbles: float
- MaxDistance: float
- MinimizeDistance: float
- TailVisible: boolean
- TextColor3: Color3
- TextSize: int64
- VerticalStudsOffset: float

## BubbleChatMessageProperties
Inherits TextChatMessageProperties. https://create.roblox.com/docs/reference/engine/classes/BubbleChatMessageProperties

Properties:
- BackgroundColor3: Color3
- BackgroundTransparency: double
- FontFace: Datatype.Font
- TailVisible: boolean
- TextColor3: Color3
- TextSize: int64

## BuoyancySensor
Inherits SensorBase. https://create.roblox.com/docs/reference/engine/classes/BuoyancySensor

Properties:
- FullySubmerged: boolean
- TouchingSurface: boolean

## CacheableContentProvider
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/CacheableContentProvider

## Camera
Inherits PVInstance. https://create.roblox.com/docs/reference/engine/classes/Camera

Properties:
- CameraSubject: Instance
- CameraType: CameraType
- CFrame: CFrame
- CoordinateFrame: CFrame  [hidden, not replicated, deprecated]
- DiagonalFieldOfView: float  [not replicated]
- FieldOfView: float
- FieldOfViewMode: FieldOfViewMode
- Focus: CFrame
- focus: CFrame  [not replicated, deprecated]
- HeadLocked: boolean
- HeadScale: float
- MaxAxisFieldOfView: float  [not replicated]
- NearPlaneZ: float  [read-only, not replicated]
- OrthographicMode: OrthographicMode
- OrthographicSize: float
- ProjectionType: ProjectionType
- ViewportSize: Vector2  [read-only, not replicated]
- ViewStretch: float
- VRTiltAndRollEnabled: boolean

Methods:
- :GetLargestCutoffDistance(ignoreList: Instances) -> float  [deprecated]
- :GetPanSpeed() -> float  [deprecated]
- :GetPartsObscuringTarget(castPoints: Array, ignoreList: Instances) -> Instances
- :GetRenderCFrame() -> CFrame
- :GetRoll() -> float
- :GetTiltSpeed() -> float  [deprecated]
- :Interpolate(endPos: CFrame, endFocus: CFrame, duration: float) -> ()  [deprecated]
- :PanUnits(units: int) -> ()  [deprecated]
- :ScreenPointToRay(x: float, y: float, depth: float = 0) -> Ray
- :SetCameraPanMode(mode: CameraPanMode = Classic) -> ()  [deprecated]
- :SetRoll(rollAngle: float) -> ()
- :TiltUnits(units: int) -> boolean  [deprecated]
- :ViewportPointToRay(x: float, y: float, depth: float = 0) -> Ray
- :WorldToScreenPoint(worldPoint: Vector3) -> Tuple
- :WorldToViewportPoint(worldPoint: Vector3) -> Tuple
- :ZoomToExtents(boundingBoxCFrame: CFrame, boundingBoxSize: Vector3) -> ()

Events:
- InterpolationFinished()

## CanvasGroup
Inherits GuiObject. https://create.roblox.com/docs/reference/engine/classes/CanvasGroup

Properties:
- GroupColor3: Color3
- GroupTransparency: float

## Capture
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/Capture

Properties:
- CaptureTime: DateTime  [read-only, not replicated]
- CaptureType: CaptureType  [read-only, not replicated]
- FilePathString: string  [read-only, not replicated, RobloxScript only]
- LocalId: string  [read-only, not replicated]
- SourcePlaceId: int64  [read-only, not replicated]
- SourceUniverseId: int64  [read-only, not replicated]

## CaptureService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/CaptureService

Methods:
- :CaptureScreenshot(onCaptureReady: Function) -> ()
- :CheckUploadCaptureStatusAsync(token: string) -> Tuple  [yields]
- :PromptCaptureGalleryPermissionAsync(captureGalleryPermission: CaptureGalleryPermission) -> boolean  [yields]
- :PromptSaveCapturesToGallery(captures: Array, resultCallback: Function) -> ()
- :PromptShareCapture(captureContent: Content, launchData: string, onAcceptedCallback: Function, onDeniedCallback: Function) -> ()
- :ReadCapturesFromGalleryAsync(captureTypeFilters: Array = {}, readFromAllEligibleExperiences: boolean = false) -> Tuple  [yields]
- :StartUploadCaptureAsync(capture: Capture) -> Tuple  [yields]
- :StartVideoCaptureAsync(onCaptureReady: Function, captureParams: Dictionary = nil) -> VideoCaptureStartedResult  [yields]
- :StopVideoCapture() -> ()
- :TakeScreenshotCaptureAsync(onCaptureReady: Function, captureParams: CaptureParams = nil) -> ()
- :UploadCaptureAsync(capture: Capture) -> Tuple  [yields]

Events:
- CaptureBegan(captureType: CaptureType)
- CaptureEnded(captureType: CaptureType)
- CaptureSaved(captureInfo: Dictionary)  [deprecated]
- UserCaptureSaved(captureContentId: ContentId)

## CapturesPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/CapturesPages

## CapturesViewConfiguration
Inherits BaseCoreGuiConfiguration. not creatable. https://create.roblox.com/docs/reference/engine/classes/CapturesViewConfiguration

Properties:
- Open: boolean

## CatalogPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/CatalogPages

## CFrameValue
Inherits ValueBase. https://create.roblox.com/docs/reference/engine/classes/CFrameValue

Properties:
- Value: CFrame

Events:
- Changed(value: CFrame)
- changed(value: CFrame)  [deprecated]

## ChangeHistoryService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ChangeHistoryService

Methods:
- :FinishRecording(identifier: string, operation: FinishRecordingOperation, finalOptions: Dictionary?) -> ()  [Plugin only]
- :GetCanRedo() -> Tuple  [Plugin only]
- :GetCanUndo() -> Tuple  [Plugin only]
- :IsRecordingInProgress(identifier: string?) -> boolean  [Plugin only]
- :Redo() -> ()  [Plugin only]
- :ResetWaypoints() -> ()  [Plugin only]
- :SetEnabled(state: boolean) -> ()  [Plugin only]
- :SetWaypoint(name: string) -> ()  [Plugin only]
- :TryBeginRecording(name: string, displayName: string?) -> string?  [Plugin only]
- :Undo() -> ()  [Plugin only]

Events:
- OnRecordingFinished(name: string, displayName: string?, identifier: string?, operation: FinishRecordingOperation, finalOptions: Dictionary?)  [Plugin only]
- OnRecordingStarted(name: string, displayName: string?)  [Plugin only]
- OnRedo(waypoint: string)  [Plugin only]
- OnUndo(waypoint: string)  [Plugin only]
