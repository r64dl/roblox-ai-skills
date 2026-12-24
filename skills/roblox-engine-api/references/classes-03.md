# Classes: HingeConstraint to PhysicsService

Generated from Roblox creator-docs (CC BY 4.0), Studio 0.751.0.7511598. Names, signatures and tags only.

## HingeConstraint
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/HingeConstraint

Properties:
- ActuatorType: ActuatorType
- AngularResponsiveness: float
- AngularSpeed: float
- AngularVelocity: float
- CurrentAngle: float  [read-only, not replicated]
- LimitsEnabled: boolean
- LowerAngle: float
- MotorMaxAcceleration: float
- MotorMaxTorque: float
- Radius: float
- Restitution: float
- ServoMaxTorque: float
- SoftlockServoUponReachingTarget: boolean  [deprecated]
- TargetAngle: float
- UpperAngle: float

## Hint
Inherits Message. deprecated. https://create.roblox.com/docs/reference/engine/classes/Hint

## Hole
Inherits Feature. deprecated. https://create.roblox.com/docs/reference/engine/classes/Hole

## Hopper
Inherits Instance. not creatable, service, deprecated. https://create.roblox.com/docs/reference/engine/classes/Hopper

## HopperBin
Inherits BackpackItem. deprecated. https://create.roblox.com/docs/reference/engine/classes/HopperBin

Properties:
- Active: boolean
- BinType: BinType

Events:
- Deselected()
- Selected(mouse: Instance)

## HSRDataContentProvider
Inherits CacheableContentProvider. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/HSRDataContentProvider

## HttpService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/HttpService

Properties:
- HttpEnabled: boolean  [write: LocalUser only]

Methods:
- :CreateWebStreamClient(streamClientType: WebStreamClientType, requestOptions: Dictionary) -> WebStreamClient
- :GenerateGUID(wrapInCurlyBraces: boolean = true) -> string
- :GetAsync(url: Variant, nocache: boolean = false, headers: Variant) -> string  [yields]
- :GetSecret(key: string) -> Secret
- :JSONDecode(input: string) -> Variant
- :JSONEncode(input: Variant) -> string
- :PostAsync(url: Variant, data: string, content_type: HttpContentType = ApplicationJson, compress: boolean = false, headers: Variant) -> string  [yields]
- :RequestAsync(requestOptions: Dictionary) -> Dictionary  [yields]
- :UrlEncode(input: string) -> string

## Humanoid
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Humanoid

Properties:
- AutoJumpEnabled: boolean
- AutomaticScalingEnabled: boolean
- AutoRotate: boolean
- BreakJointsOnDeath: boolean
- CameraOffset: Vector3
- CollisionType: HumanoidCollisionType  [deprecated, write: Plugin only]
- DisplayDistanceType: HumanoidDisplayDistanceType
- DisplayName: string
- EvaluateStateMachine: boolean
- FloorMaterial: Material  [read-only, not replicated]
- Health: float  [not replicated]
- HealthDisplayDistance: float
- HealthDisplayType: HumanoidHealthDisplayType
- HipHeight: float
- Jump: boolean  [not replicated]
- JumpHeight: float
- JumpPower: float
- LeftLeg: BasePart  [hidden, not replicated, deprecated]
- MaxHealth: float
- maxHealth: float  [not replicated, deprecated]
- MaxSlopeAngle: float
- MoveDirection: Vector3  [read-only, not replicated]
- NameDisplayDistance: float
- NameOcclusion: NameOcclusion
- PlatformStand: boolean
- RequiresNeck: boolean
- RightLeg: BasePart  [hidden, not replicated, deprecated]
- RigType: HumanoidRigType
- RootPart: BasePart  [read-only, not replicated]
- SeatPart: BasePart  [read-only, not replicated]
- Sit: boolean
- TargetPoint: Vector3
- Torso: BasePart  [hidden, not replicated, deprecated]
- UseJumpPower: boolean
- UsesAvatarCollider: boolean  [hidden, write: NotAccessible only]
- WalkSpeed: float
- WalkToPart: BasePart
- WalkToPoint: Vector3

Methods:
- :AddAccessory(accessory: Instance) -> ()
- :AddCustomStatus(status: string) -> boolean  [deprecated]
- :AddStatus(status: Status = Poison) -> boolean  [deprecated]
- :ApplyAvatarRulesAsync(avatarRules: (AvatarRules | { [string]: any })?) -> ()  [yields]
- :ApplyDescription(humanoidDescription: HumanoidDescription, assetTypeVerification: AssetTypeVerification = Default) -> ()  [yields, deprecated]
- :ApplyDescriptionAsync(humanoidDescription: HumanoidDescription, assetTypeVerification: AssetTypeVerification = Default) -> ()  [yields]
- :ApplyDescriptionReset(humanoidDescription: HumanoidDescription, assetTypeVerification: AssetTypeVerification = Default) -> ()  [yields, deprecated]
- :ApplyDescriptionResetAsync(humanoidDescription: HumanoidDescription, assetTypeVerification: AssetTypeVerification = Default) -> ()  [yields]
- :BuildRigFromAttachments() -> ()
- :ChangeState(state: HumanoidStateType = None) -> ()
- :EquipTool(tool: Instance) -> ()
- :GetAccessories() -> Array
- :GetAppliedDescription() -> HumanoidDescription
- :GetBodyPartR15(part: Instance) -> BodyPartR15
- :GetCanCollideOnDeath(part: BasePart, fallback: boolean) -> boolean
- :GetLimb(part: Instance) -> Limb
- :GetMoveVelocity() -> Vector3
- :GetPlayingAnimationTracks() -> Array  [deprecated]
- :GetRelativeVelocityAtFloor() -> Vector3
- :GetState() -> HumanoidStateType
- :GetStateEnabled(state: HumanoidStateType) -> boolean
- :GetStatuses() -> Array  [deprecated]
- :HasCustomStatus(status: string) -> boolean  [deprecated]
- :HasStatus(status: Status = Poison) -> boolean  [deprecated]
- :LoadAnimation(animation: Animation) -> AnimationTrack  [deprecated]
- :loadAnimation(animation: Animation) -> AnimationTrack  [deprecated]
- :Move(moveDirection: Vector3, relativeToCamera: boolean = false) -> ()
- :MoveTo(location: Vector3, part: Instance = nil) -> ()
- :PlayEmote(emoteName: string) -> boolean  [yields, deprecated]
- :PlayEmoteAsync(emoteName: string) -> boolean  [yields]
- :RemoveAccessories() -> ()
- :RemoveCustomStatus(status: string) -> boolean  [deprecated]
- :RemoveStatus(status: Status = Poison) -> boolean  [deprecated]
- :ReplaceBodyPartR15(bodyPart: BodyPartR15, part: BasePart) -> boolean
- :SetStateEnabled(state: HumanoidStateType, enabled: boolean) -> ()
- :TakeDamage(amount: float) -> ()
- :takeDamage(amount: float) -> ()  [deprecated]
- :UnequipTools() -> ()

Events:
- AnimationPlayed(animationTrack: AnimationTrack)  [deprecated]
- ApplyDescriptionFinished(description: HumanoidDescription)
- Climbing(speed: float)
- CustomStatusAdded(status: string)  [deprecated]
- CustomStatusRemoved(status: string)  [deprecated]
- Died()
- FallingDown(active: boolean)
- FreeFalling(active: boolean)
- GettingUp(active: boolean)
- HealthChanged(health: float)
- Jumping(active: boolean)
- MoveToFinished(reached: boolean)
- PlatformStanding(active: boolean)
- Ragdoll(active: boolean)
- Running(speed: float)
- Seated(active: boolean, currentSeatPart: BasePart)
- StateChanged(old: HumanoidStateType, new: HumanoidStateType)
- StateEnabledChanged(state: HumanoidStateType, isEnabled: boolean)
- StatusAdded(status: Status)  [deprecated]
- StatusRemoved(status: Status)  [deprecated]
- Strafing(active: boolean)
- Swimming(speed: float)
- Touched(touchingPart: BasePart, humanoidPart: BasePart)

## HumanoidController
Inherits Controller. https://create.roblox.com/docs/reference/engine/classes/HumanoidController

## HumanoidDescription
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/HumanoidDescription

Properties:
- AccessoryBlob: string  [not replicated, not scriptable]
- BackAccessory: string  [not replicated]
- BodyTypeScale: float
- ClimbAnimation: int64
- DepthScale: float
- Face: int64
- FaceAccessory: string  [not replicated]
- FallAnimation: int64
- FrontAccessory: string  [not replicated]
- GraphicTShirt: int64
- HairAccessory: string  [not replicated]
- HatAccessory: string  [not replicated]
- Head: int64  [not replicated]
- HeadColor: Color3  [not replicated]
- HeadScale: float
- HeightScale: float
- IdleAnimation: int64
- JumpAnimation: int64
- LeftArm: int64  [not replicated]
- LeftArmColor: Color3  [not replicated]
- LeftLeg: int64  [not replicated]
- LeftLegColor: Color3  [not replicated]
- MoodAnimation: int64
- NeckAccessory: string  [not replicated]
- Pants: int64
- ProportionScale: float
- RightArm: int64  [not replicated]
- RightArmColor: Color3  [not replicated]
- RightLeg: int64  [not replicated]
- RightLegColor: Color3  [not replicated]
- RunAnimation: int64
- Shirt: int64
- ShouldersAccessory: string  [not replicated]
- StaticFacialAnimation: boolean
- SwimAnimation: int64
- Torso: int64  [not replicated]
- TorsoColor: Color3  [not replicated]
- UseAvatarSettings: boolean
- WaistAccessory: string  [not replicated]
- WalkAnimation: int64
- WidthScale: float

Methods:
- :AddEmote(name: string, assetId: int64) -> ()
- :GetAccessories(includeRigidAccessories: boolean) -> List<AccessoriesInfo>
- :GetEmotes() -> Dictionary
- :GetEquippedEmotes() -> Array
- :RemoveEmote(name: string) -> ()
- :SetAccessories(accessories: List<AccessoriesInfo>, includeRigidAccessories: boolean) -> ()
- :SetEmotes(emotes: Dictionary) -> ()
- :SetEquippedEmotes(equippedEmotes: Array) -> ()

Events:
- EmotesChanged(newEmotes: Dictionary)
- EquippedEmotesChanged(newEquippedEmotes: Array)

## HumanoidRigDescription
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/HumanoidRigDescription

Properties:
- Chest: Instance
- ChestRangeMax: Vector3
- ChestRangeMin: Vector3
- ChestSize: float
- ChestTposeAdjustment: CFrame
- HeadBase: Instance
- HeadBaseRangeMax: Vector3
- HeadBaseRangeMin: Vector3
- HeadBaseSize: float
- HeadBaseTposeAdjustment: CFrame
- LeftAnkle: Instance
- LeftAnkleRangeMax: Vector3
- LeftAnkleRangeMin: Vector3
- LeftAnkleSize: float
- LeftAnkleTposeAdjustment: CFrame
- LeftClavicle: Instance
- LeftClavicleRangeMax: Vector3
- LeftClavicleRangeMin: Vector3
- LeftClavicleSize: float
- LeftClavicleTposeAdjustment: CFrame
- LeftElbow: Instance
- LeftElbowRangeMax: Vector3
- LeftElbowRangeMin: Vector3
- LeftElbowSize: float
- LeftElbowTposeAdjustment: CFrame
- LeftHip: Instance
- LeftHipRangeMax: Vector3
- LeftHipRangeMin: Vector3
- LeftHipSize: float
- LeftHipTposeAdjustment: CFrame
- LeftKnee: Instance
- LeftKneeRangeMax: Vector3
- LeftKneeRangeMin: Vector3
- LeftKneeSize: float
- LeftKneeTposeAdjustment: CFrame
- LeftShoulder: Instance
- LeftShoulderRangeMax: Vector3
- LeftShoulderRangeMin: Vector3
- LeftShoulderSize: float
- LeftShoulderTposeAdjustment: CFrame
- LeftToeBase: Instance
- LeftToeBaseRangeMax: Vector3
- LeftToeBaseRangeMin: Vector3
- LeftToeBaseSize: float
- LeftToeBaseTposeAdjustment: CFrame
- LeftWrist: Instance
- LeftWristRangeMax: Vector3
- LeftWristRangeMin: Vector3
- LeftWristSize: float
- LeftWristTposeAdjustment: CFrame
- Neck: Instance
- NeckRangeMax: Vector3
- NeckRangeMin: Vector3
- NeckSize: float
- NeckTposeAdjustment: CFrame
- OriginOffset: CFrame
- RightAnkle: Instance
- RightAnkleRangeMax: Vector3
- RightAnkleRangeMin: Vector3
- RightAnkleSize: float
- RightAnkleTposeAdjustment: CFrame
- RightClavicle: Instance
- RightClavicleRangeMax: Vector3
- RightClavicleRangeMin: Vector3
- RightClavicleSize: float
- RightClavicleTposeAdjustment: CFrame
- RightElbow: Instance
- RightElbowRangeMax: Vector3
- RightElbowRangeMin: Vector3
- RightElbowSize: float
- RightElbowTposeAdjustment: CFrame
- RightHip: Instance
- RightHipRangeMax: Vector3
- RightHipRangeMin: Vector3
- RightHipSize: float
- RightHipTposeAdjustment: CFrame
- RightKnee: Instance
- RightKneeRangeMax: Vector3
- RightKneeRangeMin: Vector3
- RightKneeSize: float
- RightKneeTposeAdjustment: CFrame
- RightShoulder: Instance
- RightShoulderRangeMax: Vector3
- RightShoulderRangeMin: Vector3
- RightShoulderSize: float
- RightShoulderTposeAdjustment: CFrame
- RightToeBase: Instance
- RightToeBaseRangeMax: Vector3
- RightToeBaseRangeMin: Vector3
- RightToeBaseSize: float
- RightToeBaseTposeAdjustment: CFrame
- RightWrist: Instance
- RightWristRangeMax: Vector3
- RightWristRangeMin: Vector3
- RightWristSize: float
- RightWristTposeAdjustment: CFrame
- Root: Instance
- RootRangeMax: Vector3
- RootRangeMin: Vector3
- RootSize: float
- RootTposeAdjustment: CFrame
- Spine: Instance
- SpineRangeMax: Vector3
- SpineRangeMin: Vector3
- SpineSize: float
- SpineTposeAdjustment: CFrame
- Waist: Instance
- WaistRangeMax: Vector3
- WaistRangeMin: Vector3
- WaistSize: float
- WaistTposeAdjustment: CFrame

Methods:
- :GetJointFromName(name: string) -> Instance
- :GetJointNames() -> Array
- :GetR15JointNames() -> Array
- :GetR6JointNames() -> Array

## IKControl
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/IKControl

Properties:
- ChainRoot: Instance
- Enabled: boolean
- EndEffector: Instance
- EndEffectorOffset: CFrame
- Offset: CFrame
- Pole: Instance
- Priority: int
- SmoothTime: float
- Target: Instance
- Type: IKControlType
- Weight: float

Methods:
- :GetChainCount() -> int
- :GetChainLength() -> float
- :GetNodeLocalCFrame(index: int) -> CFrame
- :GetNodeWorldCFrame(index: int) -> CFrame
- :GetRawFinalTarget() -> CFrame
- :GetSmoothedFinalTarget() -> CFrame

## ILegacyStudioBridge
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ILegacyStudioBridge

## ImageButton
Inherits GuiButton. https://create.roblox.com/docs/reference/engine/classes/ImageButton

Properties:
- HoverImage: ContentId
- HoverImageContent: Content
- Image: ContentId
- ImageColor3: Color3
- ImageContent: Content
- ImageRectOffset: Vector2
- ImageRectSize: Vector2
- ImageTransparency: float
- IsLoaded: boolean  [read-only, not replicated]
- PressedImage: ContentId
- PressedImageContent: Content
- ResampleMode: ResamplerMode
- ScaleType: ScaleType
- SliceCenter: Rect
- SliceScale: float
- TileSize: UDim2

## ImageHandleAdornment
Inherits HandleAdornment. https://create.roblox.com/docs/reference/engine/classes/ImageHandleAdornment

Properties:
- DoubleSided: boolean
- Image: ContentId
- ImageContent: Content
- Size: Vector2

## ImageLabel
Inherits GuiLabel. https://create.roblox.com/docs/reference/engine/classes/ImageLabel

Properties:
- Image: ContentId
- ImageColor3: Color3
- ImageContent: Content
- ImageRectOffset: Vector2
- ImageRectSize: Vector2
- ImageTransparency: float
- IsLoaded: boolean  [read-only, not replicated]
- ResampleMode: ResamplerMode
- ScaleType: ScaleType
- SliceCenter: Rect
- SliceScale: float
- TileSize: UDim2

## IncrementalPatchBuilder
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/IncrementalPatchBuilder

Properties:
- AddPathsToBundle: boolean
- BuildDebouncePeriod: double
- HighCompression: boolean
- SerializePatch: boolean
- UseFileLevelCompressionInsteadOfChunk: boolean
- ZstdCompression: boolean

## InputAction
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/InputAction

Properties:
- BoolState: boolean  [read-only, not replicated, not scriptable, RobloxScript only]
- Direction1DState: float  [read-only, not replicated, not scriptable, RobloxScript only]
- Direction2DState: Vector2  [read-only, not replicated, not scriptable, RobloxScript only]
- Direction3DState: Vector3  [read-only, not replicated, not scriptable, RobloxScript only]
- DisplayName: string
- Enabled: boolean
- PreferredBinding: InputBinding  [read-only, not replicated]
- Type: InputActionType
- ViewportPositionState: Vector2  [read-only, not replicated, not scriptable, RobloxScript only]

Methods:
- :Fire(state: Variant) -> ()  [deprecated]
- :GetState() -> Variant

Events:
- Pressed()
- Released()
- StateChanged(value: Variant)

## InputActionLabel
Inherits GuiObject. https://create.roblox.com/docs/reference/engine/classes/InputActionLabel

Properties:
- FontFace: Datatype.Font
- ImageColor3: Color3
- ImageTransparency: float
- InputAction: InputAction
- ResolvedImageContent: Content  [read-only, not replicated]
- ResolvedText: string  [read-only, not replicated]
- TextColor3: Color3
- TextSize: float
- TextTransparency: float
- TextWrapped: boolean
- TextXAlignment: TextXAlignment
- TextYAlignment: TextYAlignment

## InputBinding
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/InputBinding

Properties:
- Backward: KeyCode
- ClampMagnitudeToOne: boolean
- DisplayImage: Content
- DisplayName: string
- Down: KeyCode
- Forward: KeyCode
- KeyCode: KeyCode
- Left: KeyCode
- PointerIndex: int
- PressedThreshold: float
- PrimaryModifier: KeyCode
- ReleasedThreshold: float
- ResponseCurve: float
- Right: KeyCode
- Scale: float
- SecondaryModifier: KeyCode
- Type: InputBindingType
- UIButton: GuiButton
- UIModifier: GuiButton
- Up: KeyCode
- Vector2Scale: Vector2
- Vector3Scale: Vector3

Methods:
- :Fire(state: Variant) -> ()

## InputContext
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/InputContext

Properties:
- Enabled: boolean
- Priority: int
- Sink: boolean

## InputObject
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/InputObject

Properties:
- Delta: Vector3
- KeyCode: KeyCode
- Position: Vector3
- UserInputState: UserInputState
- UserInputType: UserInputType

Methods:
- :IsModifierKeyDown(modifierKey: ModifierKey) -> boolean

## InsertService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/InsertService

Properties:
- AllowInsertFreeModels: boolean  [not replicated, deprecated]

Methods:
- :ApproveAssetId(assetId: int64) -> ()  [deprecated]
- :ApproveAssetVersionId(assetVersionId: int64) -> ()  [deprecated]
- :CreateMeshPartAsync(meshId: ContentId, collisionFidelity: CollisionFidelity, renderFidelity: RenderFidelity) -> MeshPart  [yields]
- :GetBaseCategories() -> Array  [yields, deprecated]
- :GetBaseSets() -> Array  [yields, deprecated]
- :GetCollection(categoryId: int64) -> Array  [yields, deprecated]
- :GetFreeDecals(searchText: string, pageNum: int) -> Array  [yields, deprecated]
- :GetFreeDecalsAsync(searchText: string, pageNum: int) -> Array  [yields]
- :GetFreeModels(searchText: string, pageNum: int) -> Array  [yields, deprecated]
- :GetFreeModelsAsync(searchText: string, pageNum: int) -> Array  [yields]
- :GetLatestAssetVersionAsync(assetId: int64) -> int64  [yields]
- :GetUserCategories(userId: User) -> Array  [yields, deprecated]
- :GetUserSets(userId: User) -> Array  [yields, deprecated]
- :Insert(instance: Instance) -> ()  [deprecated]
- :LoadAsset(assetId: int64) -> Instance  [yields]
- :loadAsset(assetId: int64) -> Instance  [yields, deprecated]
- :LoadAssetVersion(assetVersionId: int64) -> Instance  [yields]

## Instance
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/Instance

Properties:
- Archivable: boolean
- archivable: boolean  [hidden, not replicated, deprecated]
- Capabilities: SecurityCapabilities
- IsInSandbox: boolean  [read-only, not replicated, not scriptable]
- Name: string
- Parent: Instance  [not replicated]
- PredictionMode: PredictionMode  [read-only, not replicated, not scriptable]
- RobloxLocked: boolean  [hidden, Plugin only]
- Sandboxed: boolean  [not replicated]
- UniqueId: UniqueId  [not replicated, RobloxScript only]

Methods:
- :AddTag(tag: string) -> ()
- :children() -> Instances  [deprecated]
- :ClearAllChildren() -> ()
- :Clone() -> Instance
- :clone() -> Instance  [deprecated]
- :Destroy() -> ()
- :destroy() -> ()  [deprecated]
- :FindFirstAncestor(name: string) -> Instance?
- :FindFirstAncestorOfClass(className: string) -> Instance?
- :FindFirstAncestorWhichIsA(className: string) -> Instance?
- :FindFirstChild(name: string, recursive: boolean = false) -> Instance?
- :findFirstChild(name: string, recursive: boolean = false) -> Instance  [deprecated]
- :FindFirstChildOfClass(className: string) -> Instance?
- :FindFirstChildWhichIsA(className: string, recursive: boolean = false) -> Instance?
- :FindFirstDescendant(name: string) -> Instance?
- :GetActor() -> Actor?
- :GetAttribute(attribute: string) -> Variant
- :GetAttributeChangedSignal(attribute: string) -> RBXScriptSignal
- :GetAttributes() -> Dictionary
- :GetChildren() -> Instances
- :getChildren() -> Instances  [deprecated]
- :GetDebugId(scopeLength: int = 4) -> string  [Plugin only]
- :GetDescendants() -> Instances
- :GetFullName() -> string
- :GetStyled(name: string, selector: string?) -> Variant
- :GetStyledPropertyChangedSignal(property: string) -> RBXScriptSignal
- :GetTags() -> Array
- :HasTag(tag: string) -> boolean
- :IsAncestorOf(descendant: Instance) -> boolean
- :IsDescendantOf(ancestor: Instance) -> boolean
- :isDescendantOf(ancestor: Instance) -> boolean  [deprecated]
- :IsPropertyModified(property: string) -> boolean
- :QueryDescendants(selector: string) -> Instances
- :Remove() -> ()  [deprecated]
- :remove() -> ()  [deprecated]
- :RemoveTag(tag: string) -> ()
- :ResetPropertyToDefault(property: string) -> ()
- :SetAttribute(attribute: string, value: Variant) -> ()
- :WaitForChild(childName: string, timeOut: double) -> Instance  [can yield]

Events:
- AncestryChanged(child: Instance, parent: Instance)
- AttributeChanged(attribute: string)
- ChildAdded(child: Instance)
- childAdded(child: Instance)  [deprecated]
- ChildRemoved(child: Instance)
- DescendantAdded(descendant: Instance)
- DescendantRemoving(descendant: Instance)
- Destroying()
- StyledPropertiesChanged()

## InstanceAdornment
Inherits GuiBase3d. not creatable. https://create.roblox.com/docs/reference/engine/classes/InstanceAdornment

Properties:
- Adornee: Instance

## InstanceFileSyncService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/InstanceFileSyncService

Methods:
- :GetAllInstances() -> Instances  [Plugin only]
- :GetStatus(instance: Instance) -> InstanceFileSyncStatus  [Plugin only]
- :GetSyncedInstance(filePath: string) -> Instance?  [Plugin only]

Events:
- StatusChanged(instance: Instance, status: InstanceFileSyncStatus)  [Plugin only]

## IntConstrainedValue
Inherits ValueBase. deprecated. https://create.roblox.com/docs/reference/engine/classes/IntConstrainedValue

Properties:
- ConstrainedValue: int64  [hidden, not replicated]
- MaxValue: int64
- MinValue: int64
- Value: int64  [not replicated]

Events:
- Changed(value: int64)
- changed(value: int64)  [deprecated]

## IntegrityService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/IntegrityService

Callbacks:
- EvaluatePlayerDeviceTrust(player: Player, measures: PlayerDeviceTrustMeasures) -> PlayerDeviceTrustResult?

## IntersectOperation
Inherits PartOperation. https://create.roblox.com/docs/reference/engine/classes/IntersectOperation

## IntValue
Inherits ValueBase. https://create.roblox.com/docs/reference/engine/classes/IntValue

Properties:
- Value: int64

Events:
- Changed(value: int64)
- changed(value: int64)  [deprecated]

## InventoryPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/InventoryPages

## JointInstance
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/JointInstance

Properties:
- Active: boolean  [read-only, not replicated]
- C0: CFrame
- C1: CFrame
- Enabled: boolean
- Part0: BasePart
- Part1: BasePart
- part1: BasePart  [hidden, not replicated, deprecated]

## JointsService
Inherits Instance. not creatable, service, deprecated. https://create.roblox.com/docs/reference/engine/classes/JointsService

Methods:
- :ClearJoinAfterMoveJoints() -> ()
- :CreateJoinAfterMoveJoints() -> ()
- :SetJoinAfterMoveInstance(joinInstance: Instance) -> ()
- :SetJoinAfterMoveTarget(joinTarget: Instance) -> ()
- :ShowPermissibleJoints() -> ()

## KeyboardService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/KeyboardService

## Keyframe
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/Keyframe

Properties:
- Time: float

Methods:
- :AddMarker(marker: Instance) -> ()
- :AddPose(pose: Instance) -> ()
- :GetMarkers() -> List<KeyframeMarker>
- :GetPoses() -> List<Pose>
- :RemoveMarker(marker: Instance) -> ()
- :RemovePose(pose: Instance) -> ()

## KeyframeMarker
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/KeyframeMarker

Properties:
- Value: string

## KeyframeSequence
Inherits AnimationClip. https://create.roblox.com/docs/reference/engine/classes/KeyframeSequence

Properties:
- AuthoredHipHeight: float  [hidden, Plugin only]

Methods:
- :AddKeyframe(keyframe: Instance) -> ()
- :GetKeyframes() -> List<Keyframe>
- :RemoveKeyframe(keyframe: Instance) -> ()

## KeyframeSequenceProvider
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/KeyframeSequenceProvider

Methods:
- :GetAnimations(userId: User) -> Instance  [yields, deprecated]
- :GetAnimationsAsync(userId: User) -> Instance  [yields]
- :GetKeyframeSequence(assetId: ContentId) -> Instance  [deprecated, Plugin only]
- :GetKeyframeSequenceAsync(assetId: ContentId) -> Instance  [yields]
- :GetKeyframeSequenceById(assetId: int64, useCache: boolean) -> Instance  [deprecated, Plugin only]
- :RegisterActiveKeyframeSequence(keyframeSequence: Instance) -> ContentId
- :RegisterKeyframeSequence(keyframeSequence: Instance) -> ContentId

## LayerCollector
Inherits GuiBase2d. not creatable. https://create.roblox.com/docs/reference/engine/classes/LayerCollector

Properties:
- Enabled: boolean
- ResetOnSpawn: boolean
- ZIndexBehavior: ZIndexBehavior

Methods:
- :GetLayoutNodeTree() -> Dictionary  [deprecated]

## Light
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/Light

Properties:
- Brightness: float
- Color: Color3
- Enabled: boolean
- Shadows: boolean

## Lighting
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/Lighting

Properties:
- Ambient: Color3
- Brightness: float
- ClockTime: float  [not replicated]
- ColorShift_Bottom: Color3
- ColorShift_Top: Color3
- EnvironmentDiffuseScale: float
- EnvironmentSpecularScale: float
- ExposureCompensation: float
- ExtendLightRangeTo120: RolloutState  [not scriptable]
- FogColor: Color3
- FogEnd: float
- FogStart: float
- GeographicLatitude: float
- GlobalShadows: boolean
- LightingStyle: LightingStyle
- OutdoorAmbient: Color3
- Outlines: boolean  [deprecated]
- PrioritizeLightingQuality: boolean
- ShadowColor: Color3  [not replicated, deprecated]
- ShadowSoftness: float
- Technology: Technology  [deprecated, RobloxScript only]
- TimeOfDay: string

Methods:
- :GetMinutesAfterMidnight() -> double
- :getMinutesAfterMidnight() -> double  [deprecated]
- :GetMoonDirection() -> Vector3
- :GetMoonPhase() -> float
- :GetSunDirection() -> Vector3
- :SetMinutesAfterMidnight(minutes: double) -> ()
- :setMinutesAfterMidnight(minutes: double) -> ()  [deprecated]

Events:
- LightingChanged(skyChanged: boolean)

## LinearVelocity
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/LinearVelocity

Properties:
- ForceLimitMode: ForceLimitMode
- ForceLimitsEnabled: boolean
- LineDirection: Vector3
- LineVelocity: float
- MaxAxesForce: Vector3
- MaxForce: float
- MaxPlanarAxesForce: Vector2
- PlaneVelocity: Vector2
- PrimaryTangentAxis: Vector3
- ReactionForceEnabled: boolean
- RelativeTo: ActuatorRelativeTo
- SecondaryTangentAxis: Vector3
- VectorVelocity: Vector3
- VelocityConstraintMode: VelocityConstraintMode

## LineForce
Inherits Constraint. https://create.roblox.com/docs/reference/engine/classes/LineForce

Properties:
- ApplyAtCenterOfMass: boolean
- InverseSquareLaw: boolean
- Magnitude: float
- MaxForce: float
- ReactionForceEnabled: boolean

## LineHandleAdornment
Inherits HandleAdornment. https://create.roblox.com/docs/reference/engine/classes/LineHandleAdornment

Properties:
- Length: float
- Thickness: float

## LocalizationService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/LocalizationService

Properties:
- RobloxLocaleId: string  [read-only, not replicated]
- SystemLocaleId: string  [read-only, not replicated]

Methods:
- :GetCorescriptLocalizations() -> Instances
- :GetCountryRegionForPlayerAsync(player: Instance) -> string  [yields]
- :GetTableEntries(instance: Instance = nil) -> Array
- :GetTranslatorForLocaleAsync(locale: string) -> Instance  [yields]
- :GetTranslatorForPlayer(player: Instance) -> Instance  [deprecated]
- :GetTranslatorForPlayerAsync(player: Instance) -> Instance  [yields]

## LocalizationTable
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/LocalizationTable

Properties:
- DevelopmentLanguage: string  [hidden, not replicated, deprecated]
- Root: Instance  [hidden, not replicated, deprecated]
- SourceLocaleId: string

Methods:
- :GetContents() -> string  [deprecated]
- :GetEntries() -> Array
- :GetString(targetLocaleId: string, key: string) -> string  [deprecated]
- :GetTranslator(localeId: string) -> Instance
- :RemoveEntry(key: string, source: string, context: string) -> ()
- :RemoveEntryValue(key: string, source: string, context: string, localeId: string) -> ()
- :RemoveKey(key: string) -> ()  [deprecated]
- :RemoveTargetLocale(localeId: string) -> ()
- :SetContents(contents: string) -> ()  [deprecated]
- :SetEntries(entries: Variant) -> ()
- :SetEntry(key: string, targetLocaleId: string, text: string) -> ()  [deprecated]
- :SetEntryContext(key: string, source: string, context: string, newContext: string) -> ()
- :SetEntryExample(key: string, source: string, context: string, example: string) -> ()
- :SetEntryKey(key: string, source: string, context: string, newKey: string) -> ()
- :SetEntrySource(key: string, source: string, context: string, newSource: string) -> ()
- :SetEntryValue(key: string, source: string, context: string, localeId: string, text: string) -> ()

## LocalScript
Inherits Script. https://create.roblox.com/docs/reference/engine/classes/LocalScript

## Logger
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/Logger

Properties:
- Name: string  [read-only, not replicated]
- FullPath: string  [read-only, not replicated]

Methods:
- :GetLogger(name: string) -> Logger
- :Output(message: string, context: Dictionary = nil) -> ()
- :Info(message: string, context: Dictionary = nil) -> ()
- :Warn(message: string, context: Dictionary = nil) -> ()
- :Error(message: string, context: Dictionary = nil) -> ()
- :Log(messageType: MessageType, message: string, context: Dictionary = nil) -> ()

Events:
- MessageOut(message: string, messageType: MessageType, context: Dictionary)

## LoginService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/LoginService

## LogService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/LogService

Methods:
- :ClearOutput() -> ()
- :Error(message: string, context: Dictionary = nil) -> ()
- :GetLogHistory() -> Array
- :GetLogHistoryAsync(user: User) -> Array  [yields]
- :GetLogger(name: string) -> Logger
- :Info(message: string, context: Dictionary = nil) -> ()
- :Log(messageType: MessageType, message: string, context: Dictionary = nil) -> ()
- :Output(message: string, context: Dictionary = nil) -> ()
- :Warn(message: string, context: Dictionary = nil) -> ()

Events:
- MessageOut(message: string, messageType: MessageType, context: Dictionary)

## LuaSettings
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/LuaSettings

## LuaSourceContainer
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/LuaSourceContainer

## LuaWebService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/LuaWebService

## MakeupDescription
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/MakeupDescription

Properties:
- AssetId: int64
- Instance: Instance
- MakeupType: MakeupType
- Order: int

Methods:
- :GetAppliedInstance() -> Instance

## ManualGlue
Inherits ManualSurfaceJointInstance. deprecated. https://create.roblox.com/docs/reference/engine/classes/ManualGlue

## ManualSurfaceJointInstance
Inherits JointInstance. not creatable, deprecated. https://create.roblox.com/docs/reference/engine/classes/ManualSurfaceJointInstance

## ManualWeld
Inherits ManualSurfaceJointInstance. deprecated. https://create.roblox.com/docs/reference/engine/classes/ManualWeld

## MarkerCurve
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/MarkerCurve

Properties:
- Length: int  [read-only, not replicated]

Methods:
- :GetMarkerAtIndex(index: int) -> Dictionary
- :GetMarkers() -> Array
- :InsertMarkerAtTime(time: float, marker: string) -> Array
- :RemoveMarkerAtIndex(startingIndex: int, count: int = 1) -> int

## MarketplaceService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/MarketplaceService

Methods:
- :BindReceiptHandler(transactionType: ReceiptType, handler: Function, filter: Array?) -> RBXScriptConnection
- :GetDeveloperProductsAsync() -> Instance  [yields]
- :GetProductInfo(assetId: int64, infoType: InfoType = Asset) -> Dictionary  [yields, deprecated]
- :GetProductInfoAsync(assetId: int64, infoType: InfoType = Asset) -> Dictionary  [yields]
- :GetRobloxSubscriptionDetailsAsync(user: Player) -> Dictionary  [yields]
- :GetSubscriptionProductInfoAsync(subscriptionId: string) -> Dictionary  [yields]
- :GetUsersPriceLevelsAsync(userIds: List<number>) -> List<PriceLevelInfo>  [yields]
- :GetUserSubscriptionDetailsAsync(user: Player, subscriptionId: string) -> Dictionary  [yields]
- :GetUserSubscriptionPaymentHistoryAsync(user: Player, subscriptionId: string) -> Array  [yields]
- :GetUserSubscriptionStatusAsync(user: Player, subscriptionId: string) -> Dictionary  [yields]
- :OpenShop(player: Player) -> ()
- :PlayerOwnsAsset(player: Instance, assetId: int64) -> boolean  [yields, deprecated]
- :PlayerOwnsAssetAsync(player: Instance, assetId: int64) -> boolean  [yields]
- :PlayerOwnsBundle(player: Player, bundleId: int64) -> boolean  [yields, deprecated]
- :PlayerOwnsBundleAsync(player: Player, bundleId: int64) -> boolean  [yields]
- :PromptBulkPurchase(player: Player, lineItems: Array, options: Dictionary) -> ()
- :PromptBundlePurchase(player: Instance, bundleId: int64) -> ()
- :PromptCancelSubscription(user: Player, subscriptionId: string) -> ()
- :PromptGamePassPurchase(player: Instance, gamePassId: int64) -> ()
- :PromptPremiumPurchase(player: Instance) -> ()  [deprecated]
- :PromptProductPurchase(player: Instance, productId: int64, equipIfPurchased: boolean = true, currencyType: CurrencyType = Default) -> ()
- :PromptPurchase(player: Instance, assetId: int64, equipIfPurchased: boolean = true, currencyType: CurrencyType = Default) -> ()
- :PromptRobloxSubscriptionPurchase(user: Player) -> ()
- :PromptRobuxTransferAsync(sender: Player, receiverUserId: int64, amount: int64) -> string  [yields]
- :PromptSubscriptionPurchase(user: Player, subscriptionId: string) -> ()
- :PromptVIPServerPurchase(player: Player) -> ()
- :RankProductsAsync(productIdentifiers: List<ProductIdentifier>) -> List<RankedItem>  [yields]
- :RecommendTopProductsAsync(infoTypes: List<Enum.InfoType>) -> List<RankedItem>  [yields]
- :UserOwnsGamePassAsync(userId: User, gamePassId: int64) -> boolean  [yields]

Events:
- PromptBulkPurchaseFinished(player: Instance, status: MarketplaceBulkPurchasePromptStatus, results: Dictionary)
- PromptBundlePurchaseFinished(player: Instance, bundleId: int64, wasPurchased: boolean)
- PromptGamePassPurchaseFinished(player: Instance, gamePassId: int64, wasPurchased: boolean)
- PromptPremiumPurchaseFinished()
- PromptProductPurchaseFinished(userId: int64, productId: int64, isPurchased: boolean)
- PromptPurchaseFinished(player: Instance, assetId: int64, isPurchased: boolean)
- PromptRobloxSubscriptionPurchaseFinished(user: Player, didTryPurchasing: boolean)
- PromptSubscriptionPurchaseFinished(user: Player, subscriptionId: string, didTryPurchasing: boolean)

Callbacks:
- ProcessReceipt(receiptInfo: Dictionary) -> ProductPurchaseDecision

## MatchmakingService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/MatchmakingService

Methods:
- :GetServerAttribute(name: string) -> Tuple
- :InitializeServerAttributesForStudio(serverAttributes: Dictionary) -> Tuple
- :SetServerAttribute(name: string, value: Variant) -> Tuple

## MaterialService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/MaterialService

Properties:
- AsphaltName: string  [not scriptable, RobloxEngine only]
- BasaltName: string  [not scriptable, RobloxEngine only]
- BrickName: string  [not scriptable, RobloxEngine only]
- CardboardName: string  [not scriptable, RobloxEngine only]
- CarpetName: string  [not scriptable, RobloxEngine only]
- CeramicTilesName: string  [not scriptable, RobloxEngine only]
- ClayRoofTilesName: string  [not scriptable, RobloxEngine only]
- CobblestoneName: string  [not scriptable, RobloxEngine only]
- ConcreteName: string  [not scriptable, RobloxEngine only]
- CorrodedMetalName: string  [not scriptable, RobloxEngine only]
- CrackedLavaName: string  [not scriptable, RobloxEngine only]
- DiamondPlateName: string  [not scriptable, RobloxEngine only]
- FabricName: string  [not scriptable, RobloxEngine only]
- FoilName: string  [not scriptable, RobloxEngine only]
- GlacierName: string  [not scriptable, RobloxEngine only]
- GraniteName: string  [not scriptable, RobloxEngine only]
- GrassName: string  [not scriptable, RobloxEngine only]
- GroundName: string  [not scriptable, RobloxEngine only]
- IceName: string  [not scriptable, RobloxEngine only]
- LeafyGrassName: string  [not scriptable, RobloxEngine only]
- LeatherName: string  [not scriptable, RobloxEngine only]
- LimestoneName: string  [not scriptable, RobloxEngine only]
- MarbleName: string  [not scriptable, RobloxEngine only]
- MetalName: string  [not scriptable, RobloxEngine only]
- MudName: string  [not scriptable, RobloxEngine only]
- PavementName: string  [not scriptable, RobloxEngine only]
- PebbleName: string  [not scriptable, RobloxEngine only]
- PlasterName: string  [not scriptable, RobloxEngine only]
- PlasticName: string  [not scriptable, RobloxEngine only]
- RockName: string  [not scriptable, RobloxEngine only]
- RoofShinglesName: string  [not scriptable, RobloxEngine only]
- RubberName: string  [not scriptable, RobloxEngine only]
- SaltName: string  [not scriptable, RobloxEngine only]
- SandName: string  [not scriptable, RobloxEngine only]
- SandstoneName: string  [not scriptable, RobloxEngine only]
- SlateName: string  [not scriptable, RobloxEngine only]
- SmoothPlasticName: string  [not scriptable, RobloxEngine only]
- SnowName: string  [not scriptable, RobloxEngine only]
- Use2022Materials: boolean  [not replicated, RobloxScript only]
- WoodName: string  [not scriptable, RobloxEngine only]
- WoodPlanksName: string  [not scriptable, RobloxEngine only]

Methods:
- :GetBaseMaterialOverride(material: Material) -> string
- :GetMaterialVariant(material: Material, name: string) -> MaterialVariant
- :SetBaseMaterialOverride(material: Material, name: string) -> ()

## MaterialVariant
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/MaterialVariant

Properties:
- AlphaMode: AlphaMode
- BaseMaterial: Material  [write: Plugin only]
- ColorMap: ContentId  [Plugin only]
- ColorMapContent: Content  [Plugin only]
- CustomPhysicalProperties: PhysicalProperties
- EmissiveMaskContent: Content  [Plugin only]
- EmissiveStrength: float
- EmissiveTint: Color3
- MaterialPattern: MaterialPattern
- MetalnessMap: ContentId  [Plugin only]
- MetalnessMapContent: Content  [Plugin only]
- NormalMap: ContentId  [Plugin only]
- NormalMapContent: Content  [Plugin only]
- RoughnessMap: ContentId  [Plugin only]
- RoughnessMapContent: Content  [Plugin only]
- StudsPerTile: float

## MemoryStoreHashMap
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/MemoryStoreHashMap

Methods:
- :GetAsync(key: string) -> Variant  [yields]
- :ListItemsAsync(count: int) -> MemoryStoreHashMapPages  [yields]
- :RemoveAsync(key: string) -> ()  [yields]
- :SetAsync(key: string, value: Variant, expiration: int64) -> boolean  [yields]
- :UpdateAsync(key: string, transformFunction: Function, expiration: int64) -> Variant  [yields]

## MemoryStoreHashMapPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/MemoryStoreHashMapPages

## MemoryStoreQueue
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/MemoryStoreQueue

Methods:
- :AddAsync(value: Variant, expiration: int64, priority: double = 0) -> ()  [yields]
- :GetSizeAsync(excludeInvisible: boolean = false) -> int  [yields]
- :ReadAsync(count: int, allOrNothing: boolean = false, waitTimeout: double = -1) -> Tuple  [yields]
- :RemoveAsync(id: string) -> ()  [yields]

## MemoryStoreService
Inherits Instance. service. https://create.roblox.com/docs/reference/engine/classes/MemoryStoreService

Methods:
- :GetHashMap(name: string) -> MemoryStoreHashMap
- :GetQueue(name: string, invisibilityTimeout: int = 30) -> MemoryStoreQueue
- :GetSortedMap(name: string) -> MemoryStoreSortedMap

## MemoryStoreSortedMap
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/MemoryStoreSortedMap

Methods:
- :GetAsync(key: string) -> Tuple  [yields]
- :GetRangeAsync(direction: SortDirection, count: int, exclusiveLowerBound: Variant, exclusiveUpperBound: Variant) -> Array  [yields]
- :GetSizeAsync() -> int  [yields]
- :RemoveAsync(key: string) -> ()  [yields]
- :SetAsync(key: string, value: Variant, expiration: int64, sortKey: Variant) -> boolean  [yields]
- :UpdateAsync(key: string, transformFunction: Function, expiration: int64) -> Tuple  [yields]

## MemStorageConnection
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/MemStorageConnection

Methods:
- :Disconnect() -> ()  [Plugin only]

## MeshContentProvider
Inherits CacheableContentProvider. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/MeshContentProvider

## MeshPart
Inherits TriangleMeshPart. https://create.roblox.com/docs/reference/engine/classes/MeshPart

Properties:
- DoubleSided: boolean
- HasJointOffset: boolean  [hidden, deprecated, write: NotAccessible only]
- HasSkinnedMesh: boolean  [hidden, write: NotAccessible only]
- JointOffset: Vector3  [hidden, deprecated, write: NotAccessible only]
- MeshContent: Content  [write: NotAccessible only]
- MeshId: ContentId  [write: NotAccessible only]
- RenderFidelity: RenderFidelity  [not replicated]
- TextureContent: Content
- TextureID: ContentId

Methods:
- :ApplyMesh(meshPart: Instance) -> ()

## Message
Inherits Instance. deprecated. https://create.roblox.com/docs/reference/engine/classes/Message

Properties:
- Text: string

## MessagingService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/MessagingService

Methods:
- :PublishAsync(topic: string, message: Variant) -> ()  [yields]
- :SubscribeAsync(topic: string, callback: Function) -> RBXScriptConnection  [yields]

## MLService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/MLService

Methods:
- :CreateSessionAsync(assetId: string) -> MLSession  [yields]

## MLSession
Inherits Object. not creatable. https://create.roblox.com/docs/reference/engine/classes/MLSession

Methods:
- :ForwardAsync(data: Dictionary) -> Dictionary  [yields]

## Model
Inherits PVInstance. https://create.roblox.com/docs/reference/engine/classes/Model

Properties:
- LevelOfDetail: ModelLevelOfDetail
- ModelStreamingMode: ModelStreamingMode
- PrimaryPart: BasePart
- Scale: float  [not replicated, not scriptable]
- WorldPivot: CFrame  [not replicated]

Methods:
- :AddPersistentPlayer(playerInstance: Player = nil) -> ()
- :BreakJoints() -> ()  [deprecated]
- :breakJoints() -> ()  [deprecated]
- :GetBoundingBox() -> Tuple
- :GetExtentsSize() -> Vector3
- :GetModelCFrame() -> CFrame  [deprecated]
- :GetModelSize() -> Vector3  [deprecated]
- :GetPersistentPlayers() -> List<Player>
- :GetPrimaryPartCFrame() -> CFrame  [deprecated]
- :GetScale() -> float
- :MakeJoints() -> ()  [deprecated]
- :makeJoints() -> ()  [deprecated]
- :move(location: Vector3) -> ()  [deprecated]
- :MoveTo(position: Vector3) -> ()
- :moveTo(location: Vector3) -> ()  [deprecated]
- :RemovePersistentPlayer(playerInstance: Player = nil) -> ()
- :ResetOrientationToIdentity() -> ()  [deprecated]
- :ScaleTo(newScaleFactor: float) -> ()
- :SetIdentityOrientation() -> ()  [deprecated]
- :SetPrimaryPartCFrame(cframe: CFrame) -> ()  [deprecated]
- :TranslateBy(delta: Vector3) -> ()

## ModerationService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/ModerationService

Methods:
- :BindReviewableContentEventProcessor(priority: int, callback: Function) -> RBXScriptConnection
- :CreateReviewableContentAsync(config: CreateReviewableContentParams) -> string  [yields]
- :CreateReviewableContentKey(content: Content) -> string

## ModuleScript
Inherits LuaSourceContainer. https://create.roblox.com/docs/reference/engine/classes/ModuleScript

Properties:
- LinkedSource: ContentId  [deprecated]
- Source: ProtectedString

## Motor
Inherits JointInstance. https://create.roblox.com/docs/reference/engine/classes/Motor

Properties:
- CurrentAngle: float  [not replicated]
- DesiredAngle: float
- MaxVelocity: float

Methods:
- :SetDesiredAngle(value: float) -> ()

## Motor6D
Inherits Motor. https://create.roblox.com/docs/reference/engine/classes/Motor6D

Properties:
- ChildName: string  [read-only, not replicated, not scriptable]
- ParentName: string  [read-only, not replicated, not scriptable]
- Transform: CFrame  [hidden, not replicated]

## MotorFeature
Inherits Feature. deprecated. https://create.roblox.com/docs/reference/engine/classes/MotorFeature

## Mouse
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/Mouse

Properties:
- Hit: CFrame  [read-only, not replicated]
- hit: CFrame  [hidden, read-only, not replicated, deprecated]
- Icon: ContentId
- IconContent: Content
- Origin: CFrame  [read-only, not replicated]
- Target: BasePart  [read-only, not replicated]
- target: BasePart  [read-only, not replicated, deprecated]
- TargetFilter: Instance
- TargetSurface: NormalId  [read-only, not replicated]
- UnitRay: Ray  [read-only, not replicated]
- ViewSizeX: int  [read-only, not replicated]
- ViewSizeY: int  [read-only, not replicated]
- X: int  [read-only, not replicated]
- Y: int  [read-only, not replicated]

Events:
- Button1Down()
- Button1Up()
- Button2Down()
- Button2Up()
- Idle()
- KeyDown(key: string)  [deprecated]
- keyDown(key: string)  [deprecated]
- KeyUp(key: string)  [deprecated]
- Move()
- WheelBackward()
- WheelForward()

## MouseService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/MouseService

## NegateOperation
Inherits PartOperation. https://create.roblox.com/docs/reference/engine/classes/NegateOperation

## NetworkClient
Inherits NetworkPeer. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/NetworkClient

Events:
- ConnectionAccepted(peer: string, replicator: Instance)
- ConnectionFailed(peer: string, code: int)

## NetworkMarker
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/NetworkMarker

Events:
- Received()

## NetworkPeer
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/NetworkPeer

Methods:
- :SetOutgoingKBPSLimit(limit: int) -> ()  [Plugin only]

## NetworkReplicator
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/NetworkReplicator

Methods:
- :GetPlayer() -> Instance

## NetworkServer
Inherits NetworkPeer. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/NetworkServer

Methods:
- :EncryptStringForPlayerId(toEncrypt: string, playerId: int64) -> string

## NetworkSettings
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/NetworkSettings

Properties:
- EmulatedTotalMemoryInMB: int  [hidden, not replicated, Plugin only]
- FreeMemoryMBytes: float  [hidden, read-only, not replicated, Plugin only]
- HttpProxyEnabled: boolean  [write: RobloxScript only]
- HttpProxyURL: string  [write: RobloxScript only]
- InboundNetworkJitterMs: float  [not replicated, Plugin only]
- InboundNetworkLossPercent: float  [not replicated, Plugin only]
- InboundNetworkMinDelayMs: float  [not replicated, Plugin only]
- IncomingReplicationLag: double
- OutboundNetworkJitterMs: float  [not replicated, Plugin only]
- OutboundNetworkLossPercent: float  [not replicated, Plugin only]
- OutboundNetworkMinDelayMs: float  [not replicated, Plugin only]
- PrintJoinSizeBreakdown: boolean
- PrintPhysicsErrors: boolean
- PrintStreamInstanceQuota: boolean
- RandomizeJoinInstanceOrder: boolean
- RenderStreamedRegions: boolean
- ShowActiveAnimationAsset: boolean

## NoCollisionConstraint
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/NoCollisionConstraint

Properties:
- Enabled: boolean
- Part0: BasePart
- Part1: BasePart

## NumberPose
Inherits PoseBase. https://create.roblox.com/docs/reference/engine/classes/NumberPose

Properties:
- Value: double

## NumberValue
Inherits ValueBase. https://create.roblox.com/docs/reference/engine/classes/NumberValue

Properties:
- Value: double

Events:
- Changed(value: double)
- changed(value: double)  [deprecated]

## Object
not creatable. https://create.roblox.com/docs/reference/engine/classes/Object

Properties:
- ClassName: string  [read-only, not replicated]
- className: string  [read-only, not replicated, deprecated]

Methods:
- :GetPropertyChangedSignal(property: string) -> RBXScriptSignal
- :IsA(className: string) -> boolean
- :isA(className: string) -> boolean  [deprecated]

Events:
- Changed(property: string)

## ObjectValue
Inherits ValueBase. https://create.roblox.com/docs/reference/engine/classes/ObjectValue

Properties:
- Value: Instance

Events:
- Changed(value: Instance)
- changed(value: Instance)  [deprecated]

## OpenCloudApiV1
Inherits Instance. not creatable, deprecated. https://create.roblox.com/docs/reference/engine/classes/OpenCloudApiV1

Methods:
- :CreateModel(name: string) -> OpenCloudModel  [deprecated]
- :CreateUserNotificationAsync(user: string, userNotification: OpenCloudModel) -> OpenCloudModel  [yields, deprecated]

## OpenCloudService
Inherits Instance. not creatable, service, deprecated. https://create.roblox.com/docs/reference/engine/classes/OpenCloudService

Methods:
- :GetApiV1() -> OpenCloudApiV1  [deprecated]
- :InvokeAsync(version: string, methodName: string, arguments: Dictionary, headers: Dictionary = nil) -> Dictionary  [yields, deprecated]

## OrderedDataStore
Inherits GlobalDataStore. not creatable. https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore

Methods:
- :GetSortedAsync(ascending: boolean, pagesize: int, minValue: Variant, maxValue: Variant) -> DataStorePages  [yields]

## OutfitPages
Inherits Pages. not creatable. https://create.roblox.com/docs/reference/engine/classes/OutfitPages

## PackageLink
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/PackageLink

Properties:
- AutoUpdate: boolean  [RobloxScript only]
- Creator: string  [read-only, not replicated, not scriptable]
- DefaultName: string  [write: NotAccessible only]
- PackageAssetName: string  [read-only, not replicated, not scriptable]
- PackageContent: Content  [read-only, not replicated]
- PackageId: ContentId  [read-only, not replicated]
- PermissionLevel: PackagePermission  [read-only, not replicated, not scriptable]
- SerializedDefaultAttributes: BinaryString  [write: NotAccessible only]
- Status: string  [read-only, not replicated, RobloxScript only]
- VersionNumber: int64  [not replicated, write: NotAccessible only]

## PackageService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PackageService

## Pages
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/Pages

Properties:
- IsFinished: boolean  [read-only, not replicated]

Methods:
- :AdvanceToNextPageAsync() -> ()  [yields]
- :GetCurrentPage() -> Array

## Pants
Inherits Clothing. https://create.roblox.com/docs/reference/engine/classes/Pants

Properties:
- PantsTemplate: ContentId
- PantsTemplateContent: Content

## Part
Inherits FormFactorPart. https://create.roblox.com/docs/reference/engine/classes/Part

Properties:
- Shape: PartType  [not replicated]

## PartAdornment
Inherits GuiBase3d. not creatable. https://create.roblox.com/docs/reference/engine/classes/PartAdornment

Properties:
- Adornee: BasePart

## ParticleEmitter
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter

Properties:
- Acceleration: Vector3
- Brightness: float
- Color: ColorSequence
- Drag: float
- EmissionDirection: NormalId
- Enabled: boolean
- FlipbookBlendFrames: boolean
- FlipbookFramerate: NumberRange
- FlipbookIncompatible: string
- FlipbookLayout: ParticleFlipbookLayout
- FlipbookMode: ParticleFlipbookMode
- FlipbookSizeX: int
- FlipbookSizeY: int
- FlipbookStartRandom: boolean
- Lifetime: NumberRange
- LightEmission: float
- LightInfluence: float
- LocalTransparencyModifier: float  [hidden, not replicated]
- LockedToPart: boolean
- Orientation: ParticleOrientation
- Rate: float
- Rotation: NumberRange
- RotSpeed: NumberRange
- Shape: ParticleEmitterShape
- ShapeInOut: ParticleEmitterShapeInOut
- ShapePartial: float
- ShapeStyle: ParticleEmitterShapeStyle
- Size: NumberSequence
- Speed: NumberRange
- SpreadAngle: Vector2
- Squash: NumberSequence
- Texture: ContentId
- TextureContent: Content
- TimeScale: float
- Transparency: NumberSequence
- VelocityInheritance: float
- VelocitySpread: float  [not replicated, deprecated]
- WindAffectsDrag: boolean
- ZOffset: float

Methods:
- :Clear() -> ()
- :Emit(particleCount: int = 16) -> ()

## ParticleEmitter2D
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter2D

Properties:
- Acceleration: Vector2
- Blend: float
- Brightness: float
- Color: ColorSequence
- Drag: float
- EmissionAngle: float
- EmissionMode: ParticleEmitter2DEmissionMode
- EmissionOffset: Vector2
- EmissionSpread: Vector2
- Enabled: boolean
- FlipbookBlendFrames: boolean
- FlipbookFramerate: NumberRange
- FlipbookLayout: ParticleFlipbookLayout
- FlipbookMode: ParticleFlipbookMode
- FlipbookSizeX: int
- FlipbookSizeY: int
- FlipbookStartRandom: boolean
- Lifetime: NumberRange
- LightInfluence: float
- LockedToParent: boolean
- Rate: float
- Rotation: NumberRange
- RotSpeed: NumberRange
- Size: NumberSequence
- Speed: NumberRange
- SpreadAngle: float
- Squash: NumberSequence
- TextureContent: Content
- TimeScale: float
- Transparency: NumberSequence
- ZIndex: int

Methods:
- :Clear() -> ()
- :Emit(particleCount: int = 16) -> ()

## PartOperation
Inherits TriangleMeshPart. https://create.roblox.com/docs/reference/engine/classes/PartOperation

Properties:
- RenderFidelity: RenderFidelity
- SmoothingAngle: float
- TriangleCount: int  [write: RobloxEngine only]
- UsePartColor: boolean

Methods:
- :SubstituteGeometry(source: Instance) -> ()

## PartOperationAsset
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/PartOperationAsset

## Path
Inherits Instance. not creatable. https://create.roblox.com/docs/reference/engine/classes/Path

Properties:
- Status: PathStatus  [read-only, not replicated]

Methods:
- :CheckOcclusionAsync(start: int) -> int  [yields]
- :ComputeAsync(start: Vector3, finish: Vector3) -> ()  [yields]
- :GetPointCoordinates() -> Array  [deprecated]
- :GetWaypoints() -> Array

Events:
- Blocked(blockedWaypointIdx: int)
- Unblocked(unblockedWaypointIdx: int)

## Path2D
Inherits GuiBase. https://create.roblox.com/docs/reference/engine/classes/Path2D

Properties:
- Closed: boolean
- Color3: Color3
- SelectedControlPoint: int  [not replicated, RobloxScript only]
- SelectedControlPointData: Path2DControlPoint  [not replicated, RobloxScript only]
- Thickness: float
- Visible: boolean
- ZIndex: int

Methods:
- :GetBoundingRect() -> Rect
- :GetControlPoint(index: int) -> Path2DControlPoint
- :GetControlPoints() -> Array
- :GetLength() -> float
- :GetMaxControlPoints() -> int
- :GetPositionOnCurve(t: float) -> UDim2
- :GetPositionOnCurveArcLength(t: float) -> UDim2
- :GetTangentOnCurve(t: float) -> Vector2
- :GetTangentOnCurveArcLength(t: float) -> Vector2
- :InsertControlPoint(index: int, point: Path2DControlPoint) -> ()
- :RemoveControlPoint(index: int) -> ()
- :SetControlPoints(controlPoints: Array) -> ()
- :UpdateControlPoint(index: int, point: Path2DControlPoint) -> ()

Events:
- ControlPointChanged()

## PathfindingLink
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/PathfindingLink

Properties:
- Attachment0: Attachment
- Attachment1: Attachment
- IsBidirectional: boolean
- Label: string

## PathfindingModifier
Inherits Instance. https://create.roblox.com/docs/reference/engine/classes/PathfindingModifier

Properties:
- Label: string
- PassThrough: boolean

## PathfindingService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PathfindingService

Properties:
- EmptyCutoff: float  [not replicated, deprecated]

Methods:
- :ComputeRawPathAsync(start: Vector3, finish: Vector3, maxDistance: float) -> Path  [yields, deprecated]
- :ComputeSmoothPathAsync(start: Vector3, finish: Vector3, maxDistance: float) -> Path  [yields, deprecated]
- :CreatePath(agentParameters: Dictionary = nil) -> Path
- :FindPathAsync(start: Vector3, finish: Vector3) -> Path  [yields]

## PhysicsService
Inherits Instance. not creatable, service. https://create.roblox.com/docs/reference/engine/classes/PhysicsService

Methods:
- :CollisionGroupContainsPart(name: string, part: BasePart) -> boolean  [deprecated]
- :CollisionGroupsAreCollidable(name1: string, name2: string) -> boolean
- :CollisionGroupSetCollidable(name1: string, name2: string, collidable: boolean) -> ()
- :CreateCollisionGroup(name: string) -> int  [deprecated]
- :GetCollisionGroupId(name: string) -> int  [deprecated]
- :GetCollisionGroupName(name: int) -> string  [deprecated]
- :GetCollisionGroups() -> Array  [deprecated]
- :GetMaxCollisionGroups() -> int
- :GetRegisteredCollisionGroups() -> Array
- :IsCollisionGroupRegistered(name: string) -> boolean
- :RegisterCollisionGroup(name: string) -> ()
- :RemoveCollisionGroup(name: string) -> ()  [deprecated]
- :RenameCollisionGroup(from: string, to: string) -> ()
- :SetPartCollisionGroup(part: BasePart, name: string) -> ()  [deprecated]
- :UnregisterCollisionGroup(name: string) -> ()
