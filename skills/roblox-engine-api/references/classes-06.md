# Classes: ValueCurve to WrapTextureTransfer

Generated from Roblox creator-docs (CC BY 4.0), Studio 0.751.0.7511598. Names, signatures and tags only.

## ValueCurve
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ValueCurve

Properties:
- Length: int  [read-only, not replicated]
- ValueType: string  [read-only, not replicated]

Methods:
- :GetKeyAtIndex(index: int) -> ValueCurveKey
- :GetKeyIndicesAtTime(time: float) -> Array
- :GetKeys() -> Array
- :GetValueAtTime(time: float) -> Variant?
- :InsertKey(key: ValueCurveKey) -> Array
- :InsertKeyValue(time: float, value: Variant, Interpolation: KeyInterpolationMode) -> Array
- :RemoveKeyAtIndex(startingIndex: int, count: int = 1) -> int
- :SetKeys(keys: Array) -> int

## Vector3Curve
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Vector3Curve

Methods:
- :GetValueAtTime(time: float) -> Array
- :X() -> FloatCurve
- :Y() -> FloatCurve
- :Z() -> FloatCurve

## Vector3Value
Inherits ValueBase. https://create.roblox.com/docs/reference/engine/classes/Vector3Value

Properties:
- Value: Vector3

Events:
- Changed(value: Vector3)
- changed(value: Vector3)  [deprecated]

## VectorForce
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/VectorForce

Properties:
- ApplyAtCenterOfMass: boolean
- Force: Vector3
- RelativeTo: ActuatorRelativeTo

## VehicleController
Inherits Controller. https://create.roblox.com/docs/reference/engine/classes/VehicleController

## VehicleSeat
Inherits BasePart. https://create.roblox.com/docs/reference/engine/classes/VehicleSeat

Properties:
- AreHingesDetected: int  [read-only, not replicated]
- Disabled: boolean
- HeadsUpDisplay: boolean
- MaxSpeed: float
- Occupant: Humanoid  [read-only, not replicated]
- Steer: int  [not replicated]
- SteerFloat: float
- Throttle: int  [not replicated]
- ThrottleFloat: float
- Torque: float
- TurnSpeed: float

Methods:
- :Sit(humanoid: Instance) -> ()

## VelocityMotor
Inherits JointInstance. https://create.roblox.com/docs/reference/engine/classes/VelocityMotor

Properties:
- CurrentAngle: float
- DesiredAngle: float
- Hole: Hole
- MaxVelocity: float

## VideoCapture
Inherits Capture. not creatable. https://create.roblox.com/docs/reference/engine/classes/VideoCapture

Properties:
- FilePath: string  [read-only, not replicated, RobloxScript only]
- TimeLength: double  [read-only, not replicated]

## VideoCaptureService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/VideoCaptureService

## VideoDisplay
Inherits GuiObject. https://create.roblox.com/docs/reference/engine/classes/VideoDisplay

Properties:
- ResampleMode: ResamplerMode
- ScaleType: ScaleType
- TileSize: UDim2
- VideoColor3: Color3
- VideoRectOffset: Vector2
- VideoRectSize: Vector2
- VideoTransparency: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>

Events:
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## VideoFrame
Inherits GuiObject. https://create.roblox.com/docs/reference/engine/classes/VideoFrame

Properties:
- IsLoaded: boolean  [read-only, not replicated]
- Looped: boolean
- MaximumResolution: VideoSampleSize  [hidden]
- Playing: boolean  [not replicated]
- Resolution: Vector2  [read-only, not replicated]
- RollOffMaxDistance: float
- RollOffMinDistance: float
- RollOffMode: RollOffMode
- TimeLength: double  [read-only, not replicated]
- TimePosition: double  [not replicated]
- Video: ContentId
- VideoContent: Content
- Volume: float

Methods:
- :Pause() -> ()
- :Play() -> ()

Events:
- DidLoop(video: string)
- Ended(video: string)
- Loaded(video: string)
- Paused(video: string)
- Played(video: string)

## VideoPlayer
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/VideoPlayer

Properties:
- AutoLoadInStudio: boolean  [not replicated, not scriptable, write: RobloxScript only]
- AutoPlayInStudio: boolean  [not replicated, not scriptable, write: RobloxScript only]
- IsLoaded: boolean  [read-only, not replicated]
- IsPlaying: boolean  [read-only, not replicated]
- Looping: boolean
- MaximumResolution: VideoSampleSize  [hidden]
- PlaybackSpeed: float
- Resolution: Vector2  [read-only, not replicated]
- TimeLength: double  [read-only, not replicated]
- TimePosition: double
- VideoContent: Content
- Volume: float

Methods:
- :GetConnectedWires(pin: string) -> List<Wire>
- :GetInputPins() -> List<string>
- :GetOutputPins() -> List<string>
- :LoadAsync() -> AssetFetchStatus  [yields]
- :Pause() -> ()
- :Play() -> ()
- :Unload() -> ()

Events:
- DidEnd()
- DidLoop()
- PlayFailed(error: AssetFetchStatus)
- WiringChanged(connected: boolean, pin: string, wire: Wire, instance: Instance)

## VideoSampler
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/VideoSampler

Properties:
- TimeLength: double  [read-only, not replicated]
- VideoContent: Content  [read-only, not replicated]

Methods:
- :GetSamplesAtTimesAsync(times: List<number>) -> List<VideoSample>  [yields]

## VideoService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/VideoService

Methods:
- :CreateVideoSamplerAsync(content: Content, options: VideoSamplerOptions) -> VideoSampler  [yields]

## ViewportCamera
Inherits Camera. https://create.roblox.com/docs/reference/engine/classes/ViewportCamera

## ViewportFrame
Inherits GuiObject. https://create.roblox.com/docs/reference/engine/classes/ViewportFrame

Properties:
- Ambient: Color3
- CurrentCamera: Camera  [not replicated]
- ImageColor3: Color3
- ImageTransparency: float
- LightColor: Color3
- LightDirection: Vector3

## VirtualInput
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/VirtualInput

Properties:
- ScreenInsets: ScreenInsets

Methods:
- :SendKey(isPressed: boolean, keyCode: KeyCode, isRepeatedKey: boolean = false) -> ()
- :SendMouseButton(position: Vector2, button: UserInputType, isDown: boolean, repeatCount: int = 0) -> ()
- :SendMouseDelta(positionDelta: Vector2) -> ()
- :SendMousePosition(position: Vector2) -> ()
- :SendPointerAction(position: Vector2, pointerAction: VirtualInputPointerAction) -> ()
- :SendTextInput(text: string) -> ()
- :SendTouch(touchId: int, state: UserInputState, position: Vector2) -> ()

## VirtualInputManager
Inherits Instance. service. https://create.roblox.com/docs/reference/engine/classes/VirtualInputManager

## VirtualUser
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/VirtualUser

## VisibilityCheckDispatcher
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/VisibilityCheckDispatcher

## Visit
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/Visit

## VoiceChatService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/VoiceChatService

Properties:
- DefaultDistanceAttenuation: VoiceChatDistanceAttenuationType
- EnableDefaultVoice: boolean
- EnableVoiceVolumeControls: RolloutState  [RobloxScript only]
- UseAudioApi: AudioApiRollout

Methods:
- :GetChatGroupsAsync(players: Instances) -> Array  [yields]
- :IsVoiceEnabledForUserIdAsync(userId: User) -> boolean  [yields]

## VRService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/VRService

Properties:
- AutomaticScaling: VRScaling
- AvatarGestures: boolean
- ControllerModels: VRControllerModelMode
- FadeOutViewOnCollision: boolean
- GuiInputUserCFrame: UserCFrame  [not replicated]
- LaserPointer: VRLaserPointerMode
- ThirdPersonFollowCamEnabled: boolean  [read-only, not replicated]
- VREnabled: boolean  [read-only, not replicated]

Methods:
- :GetTouchpadMode(pad: VRTouchpad) -> VRTouchpadMode
- :GetUserCFrame(type: UserCFrame) -> CFrame
- :GetUserCFrameEnabled(type: UserCFrame) -> boolean
- :RecenterUserHeadCFrame() -> ()
- :RequestNavigation(cframe: CFrame, inputUserCFrame: UserCFrame) -> ()
- :SetTouchpadMode(pad: VRTouchpad, mode: VRTouchpadMode) -> ()

Events:
- NavigationRequested(cframe: CFrame, inputUserCFrame: UserCFrame)
- TouchpadModeChanged(pad: VRTouchpad, mode: VRTouchpadMode)
- UserCFrameChanged(type: UserCFrame, value: CFrame)
- UserCFrameEnabled(type: UserCFrame, enabled: boolean)

## WebStreamClient
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/WebStreamClient

Properties:
- ConnectionState: WebStreamClientState  [read-only, not replicated]

Methods:
- :Close() -> ()
- :Send(data: string) -> ()

Events:
- Closed()
- Error(responseStatusCode: int, errorMessage: string)
- MessageReceived(message: string)
- Opened(responseStatusCode: int, headers: string)

## WedgePart
Inherits FormFactorPart. https://create.roblox.com/docs/reference/engine/classes/WedgePart

## Weld
Inherits JointInstance. https://create.roblox.com/docs/reference/engine/classes/Weld

## WeldConstraint
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/WeldConstraint

Properties:
- Active: boolean  [read-only, not replicated]
- Enabled: boolean  [not replicated]
- Part0: BasePart  [not replicated]
- Part1: BasePart  [not replicated]

## Wire
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Wire

Properties:
- Connected: boolean  [read-only, not replicated]
- SourceInstance: Instance
- SourceName: string
- TargetInstance: Instance
- TargetName: string

## WireframeHandleAdornment
Inherits HandleAdornment. https://create.roblox.com/docs/reference/engine/classes/WireframeHandleAdornment

Properties:
- Scale: Vector3
- Thickness: float

Methods:
- :AddLine(from: Vector3, to: Vector3) -> ()
- :AddLines(points: Array) -> ()
- :AddPath(points: Array, loop: boolean) -> ()
- :AddText(point: Vector3, text: string, size: int = 12) -> ()
- :Clear() -> ()

## Workspace
Inherits WorldRoot. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/Workspace

Properties:
- AirDensity: float
- AirTurbulenceIntensity: float
- AllowThirdPartySales: boolean  [not replicated]
- AuthorityMode: AuthorityMode
- ClientAnimatorThrottling: ClientAnimatorThrottlingMode
- CurrentCamera: Camera  [not replicated]
- DistributedGameTime: double  [not replicated]
- EnableSLIMAvatars: RolloutState  [not scriptable]
- FallenPartsDestroyHeight: float
- FallHeightEnabled: boolean
- FilteringEnabled: boolean  [hidden, not replicated, deprecated, write: Plugin only]
- FluidForces: FluidForces  [not scriptable]
- GlobalWind: Vector3
- Gravity: float
- IKControlConstraintSupport: IKControlConstraintSupport  [not scriptable]
- ImprovedPhysicsReplication: RolloutState  [not scriptable]
- InsertPoint: Vector3  [not replicated]
- InterpolationThrottling: InterpolationThrottlingMode  [hidden, not replicated, deprecated, write: Plugin only]
- LayeredClothingCacheOptimizations: RolloutState  [not scriptable]
- LuauTypeCheckMode: LuauTypeCheckMode
- MeshPartHeadsAndAccessories: MeshPartHeadsAndAccessories  [not scriptable]
- MeshStreamingAndImprovedLods: RolloutState  [not scriptable]
- ModelStreamingBehavior: ModelStreamingBehavior  [not scriptable]
- NextGenerationReplication: RolloutState  [not scriptable]
- NextGenerationReplicationAlias: RolloutState  [not replicated, not scriptable, RobloxEngine only]
- PathfindingUseImprovedSearch: PathfindingUseImprovedSearch  [not scriptable]
- PhysicsSteppingMethod: PhysicsSteppingMethod  [not scriptable]
- PlayerCharacterDestroyBehavior: PlayerCharacterDestroyBehavior  [not scriptable]
- PlayerScriptsUseInputActionSystem: RolloutState  [RobloxScript only]
- PlayerScriptsUseInputActionSystemAlias: RolloutState  [not replicated, not scriptable, RobloxEngine only]
- PredictiveStreamingMode: PredictiveStreamingMode
- NextGenerationPhysicsSolver: RolloutState
- RejectCharacterDeletions: RejectCharacterDeletions  [not scriptable]
- RenderingCacheOptimizations: RenderingCacheOptimizationMode  [not scriptable]
- ReplicationFrequency: ReplicationMode
- ReplicationThroughput: ReplicationMode
- Retargeting: AnimatorRetargetingMode
- SandboxedInstanceMode: SandboxedInstanceMode  [not scriptable]
- SignalBehavior: SignalBehavior  [not scriptable]
- SignalBehaviorAlias: SignalBehavior  [not replicated, not scriptable, RobloxEngine only]
- StreamingEnabled: boolean
- StreamingEnabledAlias: boolean  [not replicated, not scriptable, RobloxEngine only]
- StreamingIntegrityMode: StreamingIntegrityMode
- StreamingMinRadius: int
- StreamingTargetRadius: int
- StreamOutBehavior: StreamOutBehavior
- Terrain: Terrain  [read-only, not replicated]
- TouchesUseCollisionGroups: boolean  [not scriptable]
- UseFixedSimulation: RolloutState  [not scriptable]
- UseFixedSimulationAlias: RolloutState  [not replicated, not scriptable, RobloxEngine only]
- UseNewLuauTypeSolver: RolloutState  [not scriptable]

Methods:
- :ApplyRecommendedStreamingSettings() -> boolean  [Plugin only]
- :BreakJoints(objects: Instances) -> ()  [deprecated, Plugin only]
- :GetNumAwakeParts() -> int
- :GetPhysicsThrottling() -> int
- :GetRealPhysicsFPS() -> double
- :GetServerTimeNow() -> double
- :JoinToOutsiders(objects: Instances, jointType: JointCreationMode) -> ()
- :MakeJoints(objects: Instances) -> ()  [deprecated, Plugin only]
- :PGSIsEnabled() -> boolean
- :UnjoinFromOutsiders(objects: Instances) -> ()
- :ZoomToExtents() -> ()  [Plugin only]

Events:
- PersistentLoaded(player: Player)

## WorldModel
Inherits WorldRoot. https://create.roblox.com/docs/reference/engine/classes/WorldModel

Properties:
- UseWorkspaceCollisionGroups: boolean

## WorldRoot
Inherits Model. not creatable. https://create.roblox.com/docs/reference/engine/classes/WorldRoot

Methods:
- :ArePartsTouchingOthers(partList: Instances, overlapIgnored: float = 0.000199999995) -> boolean
- :Blockcast(cframe: CFrame, size: Vector3, direction: Vector3, params: RaycastParams = RaycastParams{IgnoreWater=false, Margin=0, SizeGradient=0, BruteForceAllSlow=false, RespectCanCollide=false, CollisionGroup=Default, FilterDescendantsInstances={}}) -> RaycastResult?
- :BulkMoveTo(partList: Instances, cframeList: Array, eventMode: BulkMoveMode = FireAllEvents) -> ()
- :CollisionGroupsAreCollidable(name1: string, name2: string) -> boolean
- :CollisionGroupSetCollidable(name1: string, name2: string, collidable: boolean) -> ()
- :FindPartOnRay(ray: Ray, ignoreDescendantsInstance: Instance = nil, terrainCellsAreCubes: boolean = false, ignoreWater: boolean = false) -> Tuple  [deprecated]
- :findPartOnRay(ray: Ray, ignoreDescendantsInstance: Instance = nil, terrainCellsAreCubes: boolean = false, ignoreWater: boolean = false) -> Tuple  [deprecated]
- :FindPartOnRayWithIgnoreList(ray: Ray, ignoreDescendantsTable: Instances, terrainCellsAreCubes: boolean = false, ignoreWater: boolean = false) -> Tuple  [deprecated]
- :FindPartOnRayWithWhitelist(ray: Ray, whitelistDescendantsTable: Instances, ignoreWater: boolean = false) -> Tuple  [deprecated]
- :FindPartsInRegion3(region: Region3, ignoreDescendantsInstance: Instance = nil, maxParts: int = 20) -> List<BasePart>  [deprecated]
- :findPartsInRegion3(region: Region3, ignoreDescendantsInstance: Instance = nil, maxParts: int = 20) -> List<BasePart>  [deprecated]
- :FindPartsInRegion3WithIgnoreList(region: Region3, ignoreDescendantsTable: Instances, maxParts: int = 20) -> List<BasePart>  [deprecated]
- :FindPartsInRegion3WithWhiteList(region: Region3, whitelistDescendantsTable: Instances, maxParts: int = 20) -> List<BasePart>  [deprecated]
- :GetMaxCollisionGroups() -> int
- :GetPartBoundsInBox(cframe: CFrame, size: Vector3, overlapParams: OverlapParams = OverlapParams{MaxParts=0, Tolerance=0, BruteForceAllSlow=false, RespectCanCollide=false, CollisionGroup=Default, FilterDescendantsInstances={}}) -> List<BasePart>
- :GetPartBoundsInRadius(position: Vector3, radius: float, overlapParams: OverlapParams = OverlapParams{MaxParts=0, Tolerance=0, BruteForceAllSlow=false, RespectCanCollide=false, CollisionGroup=Default, FilterDescendantsInstances={}}) -> List<BasePart>
- :GetPartsInPart(part: BasePart, overlapParams: OverlapParams = OverlapParams{MaxParts=0, Tolerance=0, BruteForceAllSlow=false, RespectCanCollide=false, CollisionGroup=Default, FilterDescendantsInstances={}}) -> List<BasePart>
- :GetRegisteredCollisionGroups() -> Array
- :IKMoveTo(part: BasePart, target: CFrame, translateStiffness: float = 0.5, rotateStiffness: float = 0.5, collisionsMode: IKCollisionsMode = OtherMechanismsAnchored) -> ()  [Plugin only]
- :IsCollisionGroupRegistered(name: string) -> boolean
- :IsRegion3Empty(region: Region3, ignoreDescendentsInstance: Instance = nil) -> boolean  [deprecated]
- :IsRegion3EmptyWithIgnoreList(region: Region3, ignoreDescendentsTable: Instances) -> boolean  [deprecated]
- :Raycast(origin: Vector3, direction: Vector3, raycastParams: RaycastParams = RaycastParams{IgnoreWater=false, Margin=0, SizeGradient=0, BruteForceAllSlow=false, RespectCanCollide=false, CollisionGroup=Default, FilterDescendantsInstances={}}) -> RaycastResult?
- :RegisterCollisionGroup(name: string) -> ()
- :RenameCollisionGroup(from: string, to: string) -> ()
- :Shapecast(part: BasePart, direction: Vector3, params: RaycastParams = RaycastParams{IgnoreWater=false, Margin=0, SizeGradient=0, BruteForceAllSlow=false, RespectCanCollide=false, CollisionGroup=Default, FilterDescendantsInstances={}}, cframeOverride: CFrame? = nil, sizeOverride: Vector3? = nil) -> RaycastResult?
- :Spherecast(position: Vector3, radius: float, direction: Vector3, params: RaycastParams = RaycastParams{IgnoreWater=false, Margin=0, SizeGradient=0, BruteForceAllSlow=false, RespectCanCollide=false, CollisionGroup=Default, FilterDescendantsInstances={}}) -> RaycastResult?
- :StepPhysics(dt: float, parts: Instances = {}) -> ()  [Plugin only]
- :UnregisterCollisionGroup(name: string) -> ()

## WrapDeformer
Inherits BaseWrap. https://create.roblox.com/docs/reference/engine/classes/WrapDeformer

Methods:
- :CreateEditableMeshAsync() -> EditableMesh  [yields]
- :GetDeformedCFrameAsync(originalCFrame: CFrame) -> CFrame  [yields]
- :SetCageMeshContent(content: Content, cageOrigin: CFrame?) -> ()

## WrapLayer
Inherits BaseWrap. https://create.roblox.com/docs/reference/engine/classes/WrapLayer

Properties:
- AutoSkin: WrapLayerAutoSkin
- BindOffset: CFrame
- Color: Color3  [not replicated, not scriptable]
- DebugMode: WrapLayerDebugMode  [not replicated, not scriptable]
- Enabled: boolean
- NonUniformScaleContent: Content
- Order: int
- Puffiness: float  [deprecated]
- ReferenceMeshContent: Content
- ReferenceMeshId: ContentId
- ReferenceOrigin: CFrame
- ReferenceOriginWorld: CFrame  [read-only, not replicated]
- RotateUniformScaleContent: Content
- ShrinkFactor: float  [deprecated, write: Plugin only]
- TargetShaping: float
- UniformScaleContent: Content

## WrapTarget
Inherits BaseWrap. https://create.roblox.com/docs/reference/engine/classes/WrapTarget

Properties:
- Color: Color3  [not replicated, not scriptable]
- DebugMode: WrapTargetDebugMode  [not replicated, not scriptable]
- Stiffness: float  [deprecated]

Methods:
- :CreateTextureInCageSpaceAsync(texture: EditableImage, options: Dictionary?) -> EditableImage  [yields]
- :CreateTextureInTargetSpaceAsync(texture: EditableImage, wrapTextureTransfer: WrapTextureTransfer) -> EditableImage  [yields]

## WrapTextureTransfer
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/WrapTextureTransfer

Properties:
- ReferenceCageMeshContent: Content
- UVMaxBound: Vector2
- UVMinBound: Vector2

Methods:
- :PrepareProjectionMeshDataAsync() -> ()  [yields]
