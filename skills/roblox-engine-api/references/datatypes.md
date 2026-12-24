# Datatypes: AdReward to Vector3int16

Generated from Roblox creator-docs (CC BY 4.0), Studio 0.751.0.7511598. Names, signatures and tags only.

## AdReward
https://create.roblox.com/docs/reference/engine/datatypes/AdReward

## Axes
https://create.roblox.com/docs/reference/engine/datatypes/Axes

Constructors:
- Axes.new(axes: Tuple)

Properties:
- X: bool
- Y: bool
- Z: bool
- Top: bool
- Bottom: bool
- Left: bool
- Right: bool
- Back: bool
- Front: bool

## BrickColor
https://create.roblox.com/docs/reference/engine/datatypes/BrickColor

Constructors:
- BrickColor.new(val: number)
- BrickColor.new(r: number, g: number, b: number)
- BrickColor.new(name: string)
- BrickColor.new(color: Color3)
- BrickColor.palette(paletteValue: number)
- BrickColor.random()
- BrickColor.White()
- BrickColor.Gray()
- BrickColor.DarkGray()
- BrickColor.Black()
- BrickColor.Red()
- BrickColor.Yellow()
- BrickColor.Green()
- BrickColor.Blue()
- BrickColor.New(val: number)
- BrickColor.New(r: number, g: number, b: number)
- BrickColor.New(name: string)
- BrickColor.New(color: Color3)
- BrickColor.Random()

Properties:
- Number: number
- r: number
- g: number
- b: number
- Name: string
- Color: Color3
- name: string
- number: number

## CatalogSearchParams
https://create.roblox.com/docs/reference/engine/datatypes/CatalogSearchParams

Constructors:
- CatalogSearchParams.new()

Properties:
- SearchKeyword: string
- MinPrice: number
- MaxPrice: number
- SortType: CatalogSortType
- SortAggregation: Enum.CatalogSortAggregation
- CategoryFilter: CatalogCategoryFilter
- SalesTypeFilter: Enum.SalesTypeFilter
- BundleTypes: Array<BundleType>
- AssetTypes: Array<AvatarAssetType>
- IncludeOffSale: bool
- CreatorName: string
- CreatorType: Enum.CreatorTypeFilter
- CreatorId: number
- Limit: number

## CFrame
https://create.roblox.com/docs/reference/engine/datatypes/CFrame

Constructors:
- CFrame.new()
- CFrame.new(pos: Vector3)
- CFrame.new(pos: Vector3, lookAt: Vector3)
- CFrame.new(x: number, y: number, z: number)
- CFrame.new(x: number, y: number, z: number, qX: number, qY: number, qZ: number, qW: number)
- CFrame.new(x: number, y: number, z: number, R00: number, R01: number, R02: number, R10: number, R11: number, R12: number, R20: number, R21: number, R22: number)
- CFrame.lookAt(at: Vector3, lookAt: Vector3, up: Vector3 = Vector3.yAxis)
- CFrame.lookAlong(at: Vector3, direction: Vector3, up: Vector3 = Vector3.yAxis)
- CFrame.fromRotationBetweenVectors(from: Vector3, to: Vector3)
- CFrame.fromEulerAngles(rx: number, ry: number, rz: number, order: RotationOrder = Enum.RotationOrder.XYZ)
- CFrame.fromEulerAnglesXYZ(rx: number, ry: number, rz: number)
- CFrame.fromEulerAnglesYXZ(rx: number, ry: number, rz: number)
- CFrame.Angles(rx: number, ry: number, rz: number)
- CFrame.fromOrientation(rx: number, ry: number, rz: number)
- CFrame.fromAxisAngle(v: Vector3, r: number)
- CFrame.fromMatrix(pos: Vector3, vX: Vector3, vY: Vector3, vZ: Vector3 = vX:Cross(vY).Unit)

Constants:
- identity: CFrame

Properties:
- Position: Vector3
- Rotation: CFrame
- X: number
- Y: number
- Z: number
- LookVector: Vector3
- RightVector: Vector3
- UpVector: Vector3
- XVector: Vector3
- YVector: Vector3
- ZVector: Vector3
- lookVector: Vector3
- p: Vector3
- rightVector: Vector3
- upVector: Vector3
- x: number
- y: number
- z: number

Methods:
- :Inverse() -> CFrame
- :Lerp(goal: CFrame, alpha: number) -> CFrame
- :Orthonormalize() -> CFrame
- :ToWorldSpace(...: Tuple<CFrame>) -> Tuple<CFrame>
- :ToObjectSpace(...: Tuple<CFrame>) -> Tuple<CFrame>
- :PointToWorldSpace(...: Tuple<Vector3>) -> Tuple<Vector3>
- :PointToObjectSpace(...: Tuple<Vector3>) -> Tuple<Vector3>
- :VectorToWorldSpace(...: Tuple<Vector3>) -> Tuple<Vector3>
- :VectorToObjectSpace(...: Tuple<Vector3>) -> Tuple<Vector3>
- :GetComponents() -> Tuple
- :ToEulerAngles(order: RotationOrder = Enum.RotationOrder.XYZ) -> (number, number, number)
- :ToEulerAnglesXYZ() -> (number, number, number)
- :ToEulerAnglesYXZ() -> (number, number, number)
- :ToOrientation() -> (number, number, number)
- :ToAxisAngle() -> (Vector3, number)
- :components() -> Tuple
- :FuzzyEq(other: CFrame, epsilon: number = 0.00001 (1e-5)) -> bool
- :AngleBetween(other: CFrame) -> number
- :inverse() -> CFrame
- :lerp(goal: CFrame, alpha: number) -> CFrame
- :pointToObjectSpace(...: Tuple<Vector3>) -> Tuple<Vector3>
- :pointToWorldSpace(...: Tuple<Vector3>) -> Tuple<Vector3>
- :toAxisAngle() -> (Vector3, number)
- :toEulerAngles(order: RotationOrder = Enum.RotationOrder.XYZ) -> (number, number, number)
- :toEulerAnglesXYZ() -> (number, number, number)
- :toEulerAnglesYXZ() -> (number, number, number)
- :toObjectSpace(...: Tuple<CFrame>) -> Tuple<CFrame>
- :toOrientation() -> (number, number, number)
- :toWorldSpace(...: Tuple<CFrame>) -> Tuple<CFrame>
- :vectorToObjectSpace(...: Tuple<Vector3>) -> Tuple<Vector3>
- :vectorToWorldSpace(...: Tuple<Vector3>) -> Tuple<Vector3>

Operators:
- CFrame * CFrame -> CFrame
- CFrame * Vector3 -> Vector3
- CFrame + Vector3 -> CFrame
- CFrame - Vector3 -> CFrame

## Collection
https://create.roblox.com/docs/reference/engine/datatypes/Collection

Properties:
- Enabled: bool
- Query: string
- Root: Instance

Methods:
- :Destroy()
- :ForEach(callback: function)
- :GetCount() -> number

## Color3
https://create.roblox.com/docs/reference/engine/datatypes/Color3

Constructors:
- Color3.new(red: number = 0, green: number = 0, blue: number = 0)
- Color3.fromRGB(red: number = 0, green: number = 0, blue: number = 0)
- Color3.fromHSV(hue: number, saturation: number, value: number)
- Color3.fromHex(hex: string)

Properties:
- R: number
- G: number
- B: number
- r: number
- g: number
- b: number

Methods:
- :Lerp(color: Color3, alpha: number) -> Color3
- :ToHSV() -> (number, number, number)
- :ToHex() -> string
- :GetLuminance() -> number
- :GetContrastRatio(other: Color3) -> number
- :GetContrastingColor(...: Color3) -> Color3
- :lerp(color: Color3, alpha: number) -> Color3

Functions:
- Color3.toHSV(color: Color3) -> (number, number, number)

## ColorSequence
https://create.roblox.com/docs/reference/engine/datatypes/ColorSequence

Constructors:
- ColorSequence.new(c: Color3)
- ColorSequence.new(c0: Color3, c1: Color3)
- ColorSequence.new(keypoints: Array)

Properties:
- Keypoints: Array

## ColorSequenceKeypoint
https://create.roblox.com/docs/reference/engine/datatypes/ColorSequenceKeypoint

Constructors:
- ColorSequenceKeypoint.new(time: number, color: Color3)

Properties:
- Time: number
- Value: Color3

## Content
https://create.roblox.com/docs/reference/engine/datatypes/Content

Constructors:
- Content.fromUri(uri: string)
- Content.fromAssetId(assetId: number)
- Content.fromObject(object: Object)

Constants:
- none: Content

Properties:
- SourceType: Enum.ContentSourceType
- Uri: string?
- Object: Object?

## DateTime
https://create.roblox.com/docs/reference/engine/datatypes/DateTime

Constructors:
- DateTime.now()
- DateTime.fromUnixTimestamp(unixTimestamp: number = 0)
- DateTime.fromUnixTimestampMillis(unixTimestampMillis: number = 0)
- DateTime.fromUniversalTime(year: number = 1970, month: number = 1, day: number = 1, hour: number = 0, minute: number = 0, second: number = 0, millisecond: number = 0)
- DateTime.fromLocalTime(year: number = 1970, month: number = 1, day: number = 1, hour: number = 0, minute: number = 0, second: number = 0, millisecond: number = 0)
- DateTime.fromIsoDate(isoDate: string)

Properties:
- UnixTimestamp: number
- UnixTimestampMillis: number

Methods:
- :ToUniversalTime() -> Dictionary
- :ToLocalTime() -> Dictionary
- :ToIsoDate() -> string
- :FormatUniversalTime(format: string, locale: string) -> string
- :FormatLocalTime(format: string, locale: string) -> string

## DockWidgetPluginGuiInfo
https://create.roblox.com/docs/reference/engine/datatypes/DockWidgetPluginGuiInfo

Constructors:
- DockWidgetPluginGuiInfo.new(InitialDockState: InitialDockState = Enum.InitialDockState.Right, InitialEnabled: bool = false, InitialEnabledShouldOverrideRestore: bool = false, FloatingXSize: number = 0, FloatingYSize: number = 0, MinWidth: number = 0, MinHeight: number = 0)

Properties:
- InitialEnabled: bool
- InitialEnabledShouldOverrideRestore: bool
- FloatingXSize: number
- FloatingYSize: number
- MinWidth: number
- MinHeight: number

## Enum
https://create.roblox.com/docs/reference/engine/datatypes/Enum

Methods:
- :GetEnumItems() -> Array
- :FromName(name: string) -> Enum | nil
- :FromValue(value: number) -> Enum | nil

## EnumItem
https://create.roblox.com/docs/reference/engine/datatypes/EnumItem

Properties:
- Name: string
- Value: number
- EnumType: Enum

## Enums
https://create.roblox.com/docs/reference/engine/datatypes/Enums

Methods:
- :GetEnums() -> Array

## Faces
https://create.roblox.com/docs/reference/engine/datatypes/Faces

Constructors:
- Faces.new(normalIds...: Tuple)

Properties:
- Top: bool
- Bottom: bool
- Left: bool
- Right: bool
- Back: bool
- Front: bool

## FloatCurveKey
https://create.roblox.com/docs/reference/engine/datatypes/FloatCurveKey

Constructors:
- FloatCurveKey.new(time: number, value: number, Interpolation: KeyInterpolationMode = Enum.KeyInterpolationMode.Cubic)

Properties:
- Interpolation: KeyInterpolationMode
- Time: number
- Value: number
- RightTangent: number
- LeftTangent: number

## Font
https://create.roblox.com/docs/reference/engine/datatypes/Font

Constructors:
- Font.new(family: Content, weight: FontWeight = Enum.FontWeight.Regular, style: FontStyle = Enum.FontStyle.Normal)
- Font.fromEnum(font: Font)
- Font.fromName(name: string, weight: FontWeight = Enum.FontWeight.Regular, style: FontStyle = Enum.FontStyle.Normal)
- Font.fromId(id: number, weight: FontWeight = Enum.FontWeight.Regular, style: FontStyle = Enum.FontStyle.Normal)

Properties:
- Family: Content
- Weight: FontWeight
- Style: FontStyle
- Bold: bool

## Instance
https://create.roblox.com/docs/reference/engine/datatypes/Instance

Constructors:
- Instance.new(className: string, parent: Instance?)
- Instance.fromExisting(existingInstance: Instance)

## InstanceHandle
https://create.roblox.com/docs/reference/engine/datatypes/InstanceHandle

Constructors:
- InstanceHandle.new(instance: Instance?)

Methods:
- :Get() -> Instance?
- :Wait(timeout: number?) -> Instance?

## NumberRange
https://create.roblox.com/docs/reference/engine/datatypes/NumberRange

Constructors:
- NumberRange.new(value: number)
- NumberRange.new(minimum: number, maximum: number)

Properties:
- Min: number
- Max: number

## NumberSequence
https://create.roblox.com/docs/reference/engine/datatypes/NumberSequence

Constructors:
- NumberSequence.new(n: number)
- NumberSequence.new(n0: number, n1: number)
- NumberSequence.new(Keypoints: Array)

Properties:
- Keypoints: Array

## NumberSequenceKeypoint
https://create.roblox.com/docs/reference/engine/datatypes/NumberSequenceKeypoint

Constructors:
- NumberSequenceKeypoint.new(time: number, value: number)
- NumberSequenceKeypoint.new(time: number, value: number, envelope: number)

Properties:
- Envelope: number
- Time: number
- Value: number

## OverlapParams
https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams

Constructors:
- OverlapParams.new()

Properties:
- ExcludeInstances: {Instance}?
- IncludeInstances: {Instance}?
- MaxParts: number
- CollisionGroup: string
- Tolerance: number
- RespectCanCollide: bool
- BruteForceAllSlow: bool
- FilterDescendantsInstances: Array
- FilterType: RaycastFilterType

Methods:
- :AddToFilter(instances: Instance | Array) -> ()

## Path2DControlPoint
https://create.roblox.com/docs/reference/engine/datatypes/Path2DControlPoint

Constructors:
- Path2DControlPoint.new()
- Path2DControlPoint.new(Position: UDim2)
- Path2DControlPoint.new(Position: UDim2, Left Tangent: UDim2, Right Tangent: UDim2)

Properties:
- Position: UDim2
- LeftTangent: UDim2
- RightTangent: UDim2

## PathWaypoint
https://create.roblox.com/docs/reference/engine/datatypes/PathWaypoint

Constructors:
- PathWaypoint.new(position: Vector3 = Vector3.zero, action: PathWaypointAction = Enum.PathWaypointAction.Walk, label: string)

Properties:
- Action: PathWaypointAction
- Position: Vector3
- Label: string

## PhysicalProperties
https://create.roblox.com/docs/reference/engine/datatypes/PhysicalProperties

Constructors:
- PhysicalProperties.new(material: Material)
- PhysicalProperties.new(density: number, friction: number, elasticity: number)
- PhysicalProperties.new(density: number, friction: number, elasticity: number, frictionWeight: number, elasticityWeight: number)
- PhysicalProperties.new(density: number, friction: number, elasticity: number, frictionWeight: number, elasticityWeight: number, acousticAbsorption: number)

Properties:
- AcousticAbsorption: number
- Density: number
- Friction: number
- Elasticity: number
- FrictionWeight: number
- ElasticityWeight: number

## Random
https://create.roblox.com/docs/reference/engine/datatypes/Random

Constructors:
- Random.new(seed: number = nil)

Methods:
- :NextInteger(min: number, max: number) -> number
- :NextNumber() -> number
- :NextNumber(min: number, max: number) -> number
- :Shuffle(tb: table) -> ()
- :NextUnitVector() -> Vector3
- :Clone() -> Random

## Ray
https://create.roblox.com/docs/reference/engine/datatypes/Ray

Constructors:
- Ray.new(Origin: Vector3 = Vector3.zero, Direction: Vector3 = Vector3.zero)

Properties:
- Unit: Ray
- Origin: Vector3
- Direction: Vector3
- unit: Ray

Methods:
- :ClosestPoint(point: Vector3) -> Vector3
- :Distance(point: Vector3) -> number

## RaycastParams
https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams

Constructors:
- RaycastParams.new()

Properties:
- ExcludeInstances: {Instance}?
- IncludeInstances: {Instance}?
- IgnoreWater: bool
- CollisionGroup: string
- RespectCanCollide: bool
- BruteForceAllSlow: bool
- Margin: number
- SizeGradient: number
- FilterDescendantsInstances: Array
- FilterType: RaycastFilterType

Methods:
- :AddToFilter(instances: Instance | Array) -> ()

## RaycastResult
https://create.roblox.com/docs/reference/engine/datatypes/RaycastResult

Properties:
- Distance: number
- Instance: BasePart
- Material: Material
- Position: Vector3
- Normal: Vector3

## RBXScriptConnection
https://create.roblox.com/docs/reference/engine/datatypes/RBXScriptConnection

Properties:
- Connected: bool

Methods:
- :Disconnect() -> ()

## RBXScriptSignal
https://create.roblox.com/docs/reference/engine/datatypes/RBXScriptSignal

Methods:
- :Connect(func: function) -> RBXScriptConnection
- :ConnectParallel(func: function) -> RBXScriptConnection
- :Once(func: function) -> RBXScriptConnection
- :Wait() -> Variant

## Rect
https://create.roblox.com/docs/reference/engine/datatypes/Rect

Constructors:
- Rect.new()
- Rect.new(min: Vector2, max: Vector2)
- Rect.new(minX: number, minY: number, maxX: number, maxY: number)

Properties:
- Width: number
- Height: number
- Min: Vector2
- Max: Vector2

## Region3
https://create.roblox.com/docs/reference/engine/datatypes/Region3

Constructors:
- Region3.new(min: Vector3 = Vector3.zero, max: Vector3 = Vector3.zero)

Properties:
- CFrame: CFrame
- Size: Vector3

Methods:
- :ExpandToGrid(resolution: number) -> Region3

## Region3int16
https://create.roblox.com/docs/reference/engine/datatypes/Region3int16

Constructors:
- Region3int16.new(min: Vector3int16 = Vector3int16.new(0, 0, 0), max: Vector3int16 = Vector3int16.new(0, 0, 0))

Properties:
- Min: Vector3int16
- Max: Vector3int16

## RotationCurveKey
https://create.roblox.com/docs/reference/engine/datatypes/RotationCurveKey

Constructors:
- RotationCurveKey.new(time: number, cframe: CFrame, Interpolation: KeyInterpolationMode = Enum.KeyInterpolationMode.Cubic)

Properties:
- Interpolation: KeyInterpolationMode
- Time: number
- Value: CFrame
- RightTangent: number
- LeftTangent: number

## Secret
https://create.roblox.com/docs/reference/engine/datatypes/Secret

Methods:
- :AddPrefix(prefix: string) -> Secret
- :AddSuffix(suffix: string) -> Secret
- :addPrefix(prefix: string) -> Secret
- :addSuffix(suffix: string) -> Secret

## SecurityCapabilities
https://create.roblox.com/docs/reference/engine/datatypes/SecurityCapabilities

Constructors:
- SecurityCapabilities.new(...: SecurityCapability)
- SecurityCapabilities.fromCurrent()

Methods:
- :Add(...: SecurityCapability) -> SecurityCapabilities
- :Add(capabilities: SecurityCapabilities) -> SecurityCapabilities
- :Remove(...: SecurityCapability) -> SecurityCapabilities
- :Remove(capabilities: SecurityCapabilities) -> SecurityCapabilities
- :Contains(...: SecurityCapability) -> boolean
- :Contains(capabilities: SecurityCapabilities) -> boolean

## SharedTable
https://create.roblox.com/docs/reference/engine/datatypes/SharedTable

Constructors:
- SharedTable.new()
- SharedTable.new(t: table)

Functions:
- SharedTable.clear(st: SharedTable) -> ()
- SharedTable.clone(st: SharedTable, deep: boolean? = false) -> SharedTable
- SharedTable.cloneAndFreeze(st: SharedTable, deep: boolean? = false) -> SharedTable
- SharedTable.increment(st: SharedTable, key: string | number, delta: number) -> number
- SharedTable.isFrozen(st: SharedTable) -> boolean
- SharedTable.size(st: SharedTable) -> number
- SharedTable.update(st: SharedTable, key: string | number, f: function) -> ()

## TweenInfo
https://create.roblox.com/docs/reference/engine/datatypes/TweenInfo

Constructors:
- TweenInfo.new(time: number = 1, easingStyle: EasingStyle = Enum.EasingStyle.Quad, easingDirection: EasingDirection = Enum.EasingDirection.Out, repeatCount: number = 0, reverses: bool = false, delayTime: number = 0)

Properties:
- EasingDirection: EasingDirection
- Time: number
- DelayTime: number
- RepeatCount: number
- EasingStyle: EasingStyle
- Reverses: bool

## UDim
https://create.roblox.com/docs/reference/engine/datatypes/UDim

Constructors:
- UDim.new(Scale: number = 0, Offset: number = 0)

Properties:
- Scale: number
- Offset: number

Operators:
- UDim + UDim -> UDim
- UDim - UDim -> UDim

## UDim2
https://create.roblox.com/docs/reference/engine/datatypes/UDim2

Constructors:
- UDim2.new()
- UDim2.new(xScale: number = 0, xOffset: number = 0, yScale: number = 0, yOffset: number = 0)
- UDim2.new(x: UDim, y: UDim)
- UDim2.fromScale(xScale: number = 0, yScale: number = 0)
- UDim2.fromOffset(xOffset: number = 0, yOffset: number = 0)

Properties:
- X: UDim
- Y: UDim
- Width: UDim
- Height: UDim

Methods:
- :Lerp(goal: UDim2, alpha: number) -> UDim2
- :lerp(goal: UDim2, alpha: number) -> UDim2

Operators:
- UDim2 + UDim2 -> UDim2
- UDim2 - UDim2 -> UDim2

## User
https://create.roblox.com/docs/reference/engine/datatypes/User

Constructors:
- User.fromId(domainUserId: int64)
- User.fromString(userString: string)

Properties:
- Id: int64
- DomainType: DomainType
- DomainId: int64

Methods:
- :ToString() -> string

## ValueCurveKey
https://create.roblox.com/docs/reference/engine/datatypes/ValueCurveKey

Constructors:
- ValueCurveKey.new(time: number, value: any, Interpolation: KeyInterpolationMode = Enum.KeyInterpolationMode.Constant)

Properties:
- Interpolation: KeyInterpolationMode
- Time: number
- Value: any
- RightTangent: number
- LeftTangent: number

## Vector2
https://create.roblox.com/docs/reference/engine/datatypes/Vector2

Constructors:
- Vector2.new(x: number = 0, y: number = 0)

Constants:
- zero: Vector2
- one: Vector2
- xAxis: Vector2
- yAxis: Vector2

Properties:
- X: number
- Y: number
- Magnitude: number
- Unit: Vector2
- x: number
- y: number
- magnitude: number
- unit: Vector2

Methods:
- :Cross(other: Vector2) -> number
- :Abs() -> Vector2
- :Ceil() -> Vector2
- :Floor() -> Vector2
- :Sign() -> Vector2
- :Angle(other: Vector2, isSigned: boolean = false) -> number
- :Dot(v: Vector2) -> number
- :Lerp(v: Vector2, alpha: number) -> Vector2
- :Max(others...: Tuple<Vector2>) -> Vector2
- :Min(others...: Tuple<Vector2>) -> Vector2
- :FuzzyEq(other: Vector2, epsilon: number = 0.00001 (1e-5)) -> bool
- :lerp(v: Vector2, alpha: number) -> Vector2

Functions:
- Vector2.max(...: Tuple<Vector2>) -> Vector2
- Vector2.min(...: Tuple<Vector2>) -> Vector2

Operators:
- Vector2 + Vector2 -> Vector2
- Vector2 - Vector2 -> Vector2
- Vector2 * Vector2 -> Vector2
- Vector2 / Vector2 -> Vector2
- Vector2 * number -> Vector2
- Vector2 / number -> Vector2

## Vector2int16
https://create.roblox.com/docs/reference/engine/datatypes/Vector2int16

Constructors:
- Vector2int16.new(x: number = 0, y: number = 0)

Properties:
- X: number
- Y: number
- x: number
- y: number

Operators:
- Vector2int16 + Vector2int16 -> Vector2int16
- Vector2int16 - Vector2int16 -> Vector2int16
- Vector2int16 * Vector2int16 -> Vector2int16
- Vector2int16 / Vector2int16 -> Vector2int16
- Vector2int16 * number -> Vector2int16
- Vector2int16 / number -> Vector2int16

## Vector3
https://create.roblox.com/docs/reference/engine/datatypes/Vector3

Constructors:
- Vector3.new(x: number = 0, y: number = 0, z: number = 0)
- Vector3.FromNormalId(normal: NormalId)
- Vector3.FromAxis(axis: Axis)
- Vector3.fromNormalId(normal: NormalId)
- Vector3.fromAxis(axis: Axis)

Constants:
- zero: Vector3
- one: Vector3
- xAxis: Vector3
- yAxis: Vector3
- zAxis: Vector3

Properties:
- X: number
- Y: number
- Z: number
- Magnitude: number
- Unit: Vector3
- x: number
- y: number
- z: number
- magnitude: number
- unit: Vector3

Methods:
- :Abs() -> Vector3
- :Ceil() -> Vector3
- :Floor() -> Vector3
- :Sign() -> Vector3
- :Cross(other: Vector3) -> Vector3
- :Angle(other: Vector3, axis: Vector3 = nil) -> number
- :Dot(other: Vector3) -> number
- :FuzzyEq(other: Vector3, epsilon: number = 0.00001 aka 1e-5) -> bool
- :Lerp(goal: Vector3, alpha: number) -> Vector3
- :Max(others...: Tuple<Vector3>) -> Vector3
- :Min(others...: Tuple<Vector3>) -> Vector3
- :lerp(goal: Vector3, alpha: number) -> Vector3
- :isClose(other: Vector3, epsilon: number = 0.00001 aka 1e-5) -> bool

Functions:
- Vector3.max(...: Tuple<Vector3>) -> Vector3
- Vector3.min(...: Tuple<Vector3>) -> Vector3

Operators:
- Vector3 + Vector3 -> Vector3
- Vector3 - Vector3 -> Vector3
- Vector3 * Vector3 -> Vector3
- Vector3 / Vector3 -> Vector3
- Vector3 // Vector3 -> Vector3
- Vector3 * number -> Vector3
- Vector3 / number -> Vector3
- Vector3 // number -> Vector3

## Vector3int16
https://create.roblox.com/docs/reference/engine/datatypes/Vector3int16

Constructors:
- Vector3int16.new(x: number = 0, y: number = 0, z: number = 0)

Properties:
- X: number
- Y: number
- Z: number
- x: number
- y: number
- z: number

Operators:
- Vector3int16 + Vector3int16 -> Vector3int16
- Vector3int16 - Vector3int16 -> Vector3int16
- Vector3int16 * Vector3int16 -> Vector3int16
- Vector3int16 / Vector3int16 -> Vector3int16
- Vector3int16 * number -> Vector3int16
- Vector3int16 / number -> Vector3int16
