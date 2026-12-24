# Assets

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /asset-delivery-api/v1/assetId/{assetId}
Retrieves an asset by its ID with OpenCloud auth.
- path: assetId: integer
- query: skipSigningScripts?: boolean, clientInsert?: integer, scriptinsert?: integer, modulePlaceId?: integer, serverplaceid?: integer, expectedAssetType?: string, doNotFallbackToBaselineRepresentation?: boolean, contentRepresentationPriorityList?: string, accessContext?: string
- header: Accept-Encoding?: string, Roblox-Place-Id?: integer, AssetType?: string, AssetFormat?: string, Roblox-AssetFormat?: string, Roblox-Usage-Context?: string
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-asset:manage

### GET /asset-delivery-api/v1/assetId/{assetId}/version/{versionNumber}
Retrieves an asset by its ID and version number with OpenCloud auth.
- path: assetId: integer, versionNumber: integer
- query: skipSigningScripts?: boolean, clientInsert?: integer, scriptinsert?: integer, modulePlaceId?: integer, serverplaceid?: integer, expectedAssetType?: string, doNotFallbackToBaselineRepresentation?: boolean, contentRepresentationPriorityList?: string, accessContext?: string
- header: Accept-Encoding?: string, Roblox-Place-Id?: integer, AssetType?: string, AssetFormat?: string, Roblox-AssetFormat?: string, Roblox-Usage-Context?: string
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-asset:manage

### GET /asset-metadata-retrieval-service/v1/audio/metadata
Gets audio metadata for the given asset ids.
- query: assetIds?: integer[]
- returns: GetAudioMetadataResponse
- auth: API key
- stability: experimental
- scopes: asset.audio:read

### PATCH /asset-permissions-api/v1/assets/permissions
Grant a subject permission to multiple assets (up to 50 assets per request). Provide either `requests` (recommended) or the deprecated `assetIds`, but not both. Authorization is required to grant permissions to the subject and asset IDs in the request.
- body: application/json BatchGrantPermissionsRequest
- returns: BatchGrantPermissionsResponse
- auth: API key
- stability: beta
- scopes: asset-permissions:write

### POST /assets/v1/assets
Creates an asset with provided content and metadata.
- body: multipart/form-data { fileContent: string, additionalParameters?: object, request: object }
- returns: Operation
- auth: API key, OAuth 2.0
- stability: beta
- scopes: asset:write

### GET /assets/v1/assets/{assetId}
Retrieve specific asset metadata. Include the `readMask` parameter for additional asset metadata.
- path: assetId: integer
- query: readMask?: string[]
- returns: AssetsUploadApi.Asset
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: asset:read

### PATCH /assets/v1/assets/{assetId}
Updates an asset with provided content and metadata.
- path: assetId: integer
- query: updateMask?: string[]
- body: multipart/form-data { fileContent?: string, additionalParameters?: object, request: object }
- returns: Operation
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: asset:write, universe-places:write, universe:publish

### GET /assets/v1/assets/{assetId}/versions
List Asset Versions of an Asset
- path: assetId: integer
- query: maxPageSize?: integer, pageToken?: string, filter?: string
- returns: ListAssetVersionsResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: asset:read

### GET /assets/v1/assets/{assetId}/versions/{versionNumber}
Get Asset Version
- path: assetId: integer, versionNumber: integer
- returns: AssetVersion
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: asset:read

### POST /assets/v1/assets/{assetId}/versions:rollback
Rollback an asset to a previous version.
- path: assetId: integer
- body: application/json RollbackAssetVersionRequest
- returns: AssetVersion
- auth: API key, OAuth 2.0
- stability: beta
- scopes: asset:write, universe-places:write

### POST /assets/v1/assets/{assetId}:archive
Archives the asset.
- path: assetId: integer
- returns: AssetsUploadApi.Asset
- auth: API key, OAuth 2.0
- stability: beta
- scopes: asset:write

### PATCH /assets/v1/assets/{assetId}:multipartUpload
Starts a multipart upload operation to update assets.
- path: assetId: integer
- body: application/json MultipartUploadStartRequest
- returns: MultipartUploadStartResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: asset:write, universe-places:write, universe:publish

### POST /assets/v1/assets/{assetId}:restore
Restores an archived asset.
- path: assetId: integer
- returns: AssetsUploadApi.Asset
- auth: API key, OAuth 2.0
- stability: beta
- scopes: asset:write

### POST /assets/v1/assets:multipartUpload
Starts a multipart upload operation to create assets.
- body: application/json MultipartUploadStartRequest
- returns: MultipartUploadStartResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: asset:write

### GET /assets/v1/operations/{operationId}
Get the result of an asset creation or update.
- path: operationId: string
- returns: Operation
- auth: API key, OAuth 2.0
- stability: beta
- scopes: asset:write, universe-places:write, universe:publish

### DELETE /assets/v1/operations/{operationId}:multipartUpload
Abort a multipart asset upload.
- path: operationId: string
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: asset:write, universe-places:write, universe:publish

### POST /assets/v1/operations/{operationId}:multipartUploadChunkComplete
Records a chunk upload complete.
- path: operationId: string
- body: application/json MultipartUploadChunkCompleteRequest
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: asset:write, universe-places:write, universe:publish

### POST /assets/v1/operations/{operationId}:multipartUploadComplete
Records a multipart upload complete and returns a URL to poll the status.
- path: operationId: string
- returns: Operation
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: asset:write, universe-places:write, universe:publish

### GET /catalog-api/v1/favorites/users/{userId}/favorites/{assetTypeId}/assets
Lists the marketplace assets favorited by a given user with the given assetTypeId.
- path: userId: integer, assetTypeId: integer
- query: limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Catalog.Api.CatalogSearchDetailedResponseItem_
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: experimental
- scopes: marketplace.favorite:read

### POST /cloud/v2/universes/{universe_id}:generateSpeechAsset
Generate Speech Asset
- path: universe_id: string
- body: application/json GenerateSpeechAssetRequest
- returns: TextToSpeechService.Operation
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe:write, asset:read, asset:write

### GET /cloud/v2/users/{user_id}/asset-quotas
List Asset Quotas
- path: user_id: integer
- query: maxPageSize?: integer, pageToken?: string, filter?: string
- returns: ListAssetQuotasResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: asset:read

### POST /creator-asset-tooling-api/v1/deep-copy
Creates a deep copy of an asset.
- body: application/json object
- returns: CreateDeepCopyResponse
- auth: API key
- stability: experimental
- scopes: creator-store-product:write

### POST /creator-asset-tooling-api/v1/dependencies
Gets the dependencies for an asset.
- body: application/json object
- returns: GetAssetDependenciesPageResponse
- auth: API key
- stability: experimental
- scopes: asset-permissions:read

### POST /creator-asset-tooling-api/v1/status
Gets the status of an asset operation.
- body: application/json object
- returns: GetDeepCopyOperationStatusResponse
- auth: API key
- stability: experimental
- scopes: creator-store-product:read

### GET /legacy-localization-tables/v1/localization-table/tables/{assetId}
Get table information by the assetId of the table.
- path: assetId: integer
- returns: Roblox.LocalizationTables.Api.GetTableResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### POST /legacy-publish/v1/badges/{badgeId}/icon
Overwrites a badge icon with a new one.
- path: badgeId: integer
- body: multipart/form-data { Files?: string }
- returns: Roblox.Publish.Api.UploadResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-badge:manage

### POST /packages-api/v1/canPublish
Check whether the user can publish an asset that contains the assetIds (textures/meshes) as dependencies.
- body: application/json object
- returns: CanPublishResponse
- auth: API key
- stability: experimental
- scopes: asset-permissions:read

### POST /packages-api/v1/packages/assets/versions/metadata/get
Gets the package metadata for a list of versions of assets. Supports a maximum of 25 objects per request.
- body: application/json GetAssetPackageMetadataRequest[]
- returns: GetPackageMetadataResponse
- auth: API key
- stability: experimental
- scopes: asset.package:read

### POST /packages-api/v1/packages/assets/versions/notes/get
Gets the package version notes for a list of versions of assets. Supports a maximum of 25 objects per request.
- body: application/json GetPackageVersionNoteRequest[]
- returns: GetPackageVersionNoteResponse
- auth: API key
- stability: experimental
- scopes: asset.package:read

### GET /packages-api/v1/packages/assets/{assetId}/versions/notes
Gets the package version notes for an asset. Can retrieve notes for all versions or specific versions.
- path: assetId: integer
- query: versionNumbers?: string
- returns: GetPackageVersionNoteResponse
- auth: API key
- stability: experimental
- scopes: asset.package:read

### POST /packages-api/v1/packages/assets/{assetId}/versions/{assetVersionNumber}
Sets the package metadata for an asset version. This turns an assetversion into a package version.
- path: assetId: integer, assetVersionNumber: integer
- body: application/json object
- auth: API key
- stability: experimental
- scopes: asset.package:write

### POST /packages-api/v1/packages/version-note/{assetId}/versions/{assetVersionNumber}
Sets the package version note for an asset version. This turns an assetversion into a package version.
- path: assetId: integer, assetVersionNumber: integer
- body: application/json object
- returns: SetPackageVersionNoteResponse
- auth: API key
- stability: experimental
- scopes: asset.package:write

### POST /packages-api/v1/places/{placeId}/packages
Adds symbolic links to a place with provided asset Ids of packages. If provided asset Ids already exist in the place, it will be unchanged.
- path: placeId: integer
- body: application/json object
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.place:write

### PUT /packages-api/v1/places/{placeId}/packages
Removes all existing symbolic links in a place and adds provided asset Ids of packages as new symbolic links in the place.
- path: placeId: integer
- body: application/json object
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.place:write

### GET /packages-api/v1/universes/{universeId}/packages
Gets all existing packages, which the current user can access (with UseView permission) in a universe.
- path: universeId: integer
- query: sortOrder?: object, limit?: integer, cursor?: string
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.place:read

### GET /studio-plugin-api/v1/plugins
Gets plugin details by ids.
- query: pluginIds?: integer[]
- returns: PluginResponseApiListResponse
- auth: API key
- stability: experimental
- scopes: studio.plugin:read

### GET /toolbox-service/v1/voting/vote
Used to check if the vote exists
- query: assetId: integer, assetType: object
- returns: GetVoteResponse
- auth: API key
- stability: experimental
- scopes: feedback.vote:read

### GET /toolbox-service/v2/assets/{id}
Get Creator Store Asset Details
- path: id: integer
- returns: CreatorStoreAsset
- auth: API key, OAuth 2.0
- stability: beta
- scopes: creator-store-product:read

### GET /toolbox-service/v2/assets:search
Search Creator Store Assets
- query: searchCategoryType?: object, query?: string, modelSubTypes?: ModelSubType[], excludedModelSubTypes?: ModelSubType[], creator?: string, userId?: integer, groupId?: integer, pageToken?: string, pageNumber?: integer, maxPageSize?: integer, sortDirection?: object, sortCategory?: object, audioMinDurationSeconds?: integer, audioMaxDurationSeconds?: integer, audioArtist?: string, audioAlbum?: string, audioTypes?: SearchAudioTypeModel[], includedInstanceTypes?: ModelInstanceType[], includeOnlyVerifiedCreators?: boolean, minPriceCents?: integer, maxPriceCents?: integer, facets?: string[], tags?: string[], categoryPath?: string, searchView?: object, musicChartType?: object, swimlane?: string
- returns: SearchCreatorStoreAssetsResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: creator-store-product:read

### GET https://thumbnails.roblox.com/v1/asset-thumbnail-animated
Thumbnails asset animated.
- query: assetId: integer
- header: Roblox-Place-Id?: integer
- auth: none listed
- stability: stable

### GET https://catalog.roblox.com/v1/asset-to-category
Lists a mapping for assets to category IDs to convert from inventory ID to catalog ID. Creates a mapping to link 'Get More' button in inventory page to the relevant catalog page.
- **Deprecated**
- returns: object
- auth: none listed

### GET https://catalog.roblox.com/v1/asset-to-subcategory
Lists a mapping for assets to subcategory IDs to convert from inventory ID to catalog ID. Creates a mapping to link 'Get More' button in inventory page to the relevant catalog page.
- **Deprecated**
- returns: object
- auth: none listed

### GET https://itemconfiguration.roblox.com/v1/asset-types/{assetType}/agents
Gets agents of type requestModel.AgentType who are allowed to perform requestModel.ActionType for assetType.
- path: assetType: integer
- query: ActionType: integer, AgentType: integer
- returns: Roblox.ItemConfiguration.Api.AllowedAgentsAssetTypeActionResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://thumbnails.roblox.com/v1/assets-thumbnail-3d
Thumbnails assets.
- query: assetId: integer, useGltf?: boolean
- header: Roblox-Place-Id?: integer
- auth: API key, OAuth 2.0
- stability: beta
- scopes: thumbnail:read

### GET https://catalog.roblox.com/v1/assets/{assetId}/bundles
Lists the bundles a particular asset belongs to. Use the Id of the last bundle in the response to get the next page.
- path: assetId: integer
- query: limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Catalog.Api.BundleDetailsModel_
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### POST https://itemconfiguration.roblox.com/v1/avatar-item-updates/create-context
Mint an avatar item update context (parent operation) for an existing catalog item. Studio threads the returned operationId as the ParentOperationId of the staging asset upload.
- body: application/json Roblox.ItemConfiguration.Api.Models.Request.AvatarItemUpdate.CreateAvatarItemUpdateContextRequest
- returns: Roblox.ItemConfiguration.Api.Models.Response.AvatarItemUpdate.CreateAvatarItemUpdateContextResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:write

### POST https://itemconfiguration.roblox.com/v1/bundles
Create a new bundle with the provided information.
- body: application/json Roblox.ItemConfiguration.Api.Models.Request.Bundle.CreateBundleRequest
- returns: Roblox.ItemConfiguration.Api.Models.Response.Bundle.CreateBundleResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:publish

### POST https://itemconfiguration.roblox.com/v1/bundles/create-context
Generate bundle creation context which is necessary for the bundle creation process.
- body: application/json Roblox.ItemConfiguration.Api.Models.Request.Bundle.CreateBundleContextRequest
- returns: Roblox.ItemConfiguration.Api.Models.Response.Bundle.CreateBundleContextResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:publish

### GET https://catalog.roblox.com/v1/bundles/details
Returns details about the given bundleIds.
- query: bundleIds: integer[]
- returns: Roblox.Catalog.Api.BundleDetailsModel[]
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/bundles/metadata
Get metadata for bundle creation and publishing.
- returns: Roblox.ItemConfiguration.Api.Models.Response.Bundle.BundleMetadataResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/bundles/status/{creationStatusId}
Get status on the CreateBundle request that was previously queued up.
- path: creationStatusId: string
- returns: Roblox.ItemConfiguration.Api.Models.Response.Bundle.GetBundleCreationStatusResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://catalog.roblox.com/v1/bundles/{bundleId}/details
Returns details about the given bundleId.
- path: bundleId: integer
- returns: Roblox.Catalog.Api.BundleDetailsModel
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://catalog.roblox.com/v1/bundles/{bundleId}/recommendations
Gets recommendations for a given bundle, bundleId of 0 returns randomized bundles - Accepts both public and authenticated users.
- path: bundleId: integer
- query: numItems?: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Catalog.Api.BundleDetailsModel_
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://catalog.roblox.com/v1/catalog/check-item-configuration-access
Returns whether the user has access to configure the item.
- query: itemId: integer, itemType: string
- returns: Roblox.Catalog.Api.CheckItemConfigurationAccessResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### POST https://catalog.roblox.com/v1/catalog/items/details
Returns details for one or more catalog items.
- body: application/json Roblox.Catalog.Api.MultigetItemDetailsRequestModel
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Catalog.Api.CatalogSearchDetailedResponseItemV2_
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://catalog.roblox.com/v1/catalog/items/{itemId}/details
Returns catalog item details, complete with user ownership and economy information.
- path: itemId: integer
- query: itemType: string
- returns: Roblox.Catalog.Api.CatalogSearchDetailedCompleteResponseItemV2
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://catalog.roblox.com/v1/categories
Lists Category Names and their Ids.
- **Deprecated**
- returns: Roblox.Catalog.Api.CategoryModel[]
- auth: none listed

### POST https://itemconfiguration.roblox.com/v1/collectibles
Publishes a given target as a Collectible.
- body: application/json Roblox.ItemConfiguration.Api.Models.Request.PublishCollectibleItemRequest
- returns: Roblox.ItemConfiguration.Api.PublishCollectibleItemResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:publish

### PATCH https://itemconfiguration.roblox.com/v1/collectibles/bulk-update
Updates some items in bulk.
- body: application/json Roblox.ItemConfiguration.Api.Models.Request.Collectibles.BulkUpdateRequest
- auth: API key
- stability: experimental
- scopes: marketplace.item:write

### GET https://itemconfiguration.roblox.com/v1/collectibles/check-item-configuration-access
Checks the configure access permissions.
- query: TargetType: integer, TargetId: integer
- returns: Roblox.ItemConfiguration.Api.CheckItemConfigurationAccessResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/collectibles/check-item-publish-access
Checks the publish access permissions.
- query: TargetType: integer, TargetId: integer, PublishingType: integer
- returns: Roblox.ItemConfiguration.Api.CheckItemPublishAccessResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/collectibles/check-item-upload-access
Checks the upload access permissions.
- query: targetType: integer, groupId?: integer
- returns: Roblox.ItemConfiguration.Api.CheckItemUploadAccessResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/collectibles/commission-rates
Get commission rates for collectibles.
- returns: Roblox.ItemConfiguration.Api.GetCommissionRatesResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/collectibles/metadata
Gets metadata for Collectibles publishing.
- returns: Roblox.ItemConfiguration.Api.CollectiblesMetadataResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/collectibles/price-floor
Get the price floor for a given item.
- query: TargetType: integer, TargetId: integer, PublishingType: integer
- returns: Roblox.ItemConfiguration.Api.Models.Response.Collectibles.PriceFloorResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/collectibles/publishing-fees
Gets the publishing fee required to publish a collectible item.
- query: TargetType: integer, TargetID: integer, Quantity: integer, SaleLocation: integer, ResaleRestriction: integer, IsFree: boolean, PublishingType: integer
- returns: Roblox.ItemConfiguration.Api.PublishingFeeResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/collectibles/publishing-fees/preview
Previews the publishing fee for an item type before the item exists, so the fee can be shown at upload time. Takes the item's type directly instead of a target id.
- query: AssetType: integer, BundleType: integer, Quantity: integer, PublishingType: integer, IsFree: boolean
- returns: Roblox.ItemConfiguration.Api.PublishingFeePreviewResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/collectibles/regional-pricing/preview
Get the preview for regional prices.
- query: TargetType: integer, TargetId: integer, PublishingType: integer, MinimumPrice: integer, PriceOffset: integer
- returns: Roblox.ItemConfiguration.Api.GetRegionalpricingPreviewResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/collectibles/regional-pricing/representative-countries
Get the representative countries for regional pricing.
- returns: Roblox.ItemConfiguration.Api.GetRepresentativeCountriesResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/collectibles/revenue-split
Get Revenue Split for collectibles.
- query: TargetType: integer, TargetID: string, CollectibleItemType: integer, MinimumPrice: integer, PriceOffset: integer, PurchasePlatform: integer, LicenseId: string
- returns: Roblox.ItemConfiguration.Api.Models.Request.Collectibles.RevenueSplitResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### PATCH https://itemconfiguration.roblox.com/v1/collectibles/update-item-display-information
Update the display information of an item.
- body: application/json Roblox.ItemConfiguration.Api.Models.Request.UpdateItemDisplayInformationRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: marketplace.item:write

### PATCH https://itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}
Update product information about a published Collectible Item.
- path: collectibleItemId: string
- body: application/json Roblox.ItemConfiguration.Api.Models.Request.UpdateCollectibleItemRequest
- auth: API key
- stability: experimental
- scopes: marketplace.item:write

### POST https://itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}/restock
Restock a published limited collectible item by adding additional quantity.
- path: collectibleItemId: string
- body: application/json Roblox.ItemConfiguration.Api.Models.Request.Collectibles.RestockCollectibleItemRequest
- returns: Roblox.ItemConfiguration.Api.Models.Response.Collectibles.RestockCollectibleItemResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:publish

### GET https://itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}/restock-eligibility
Returns structured restock eligibility information for a given collectible item. This is the single source of truth the frontend should use to determine whether restocking is available, instead of re-deriving from individual flags.
- path: collectibleItemId: string
- returns: Roblox.ItemConfiguration.Api.Models.Response.Collectibles.RestockEligibilityResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}/restocking-fees
Get the restocking fee for a given collectible item and additional quantity.
- path: collectibleItemId: string
- query: AdditionalQuantity: integer
- returns: Roblox.ItemConfiguration.Api.Models.Response.Collectibles.RestockingFeeResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### DELETE https://itemconfiguration.roblox.com/v1/collectibles/{collectibleItemId}/sale-schedule
Cancel the collectible item's scheduled on/off sale time.
- path: collectibleItemId: string
- returns: Roblox.ItemConfiguration.Api.CancelScheduledSaleStatusResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:write

### POST https://itemconfiguration.roblox.com/v1/creations/get-asset-details
Gets the asset status and other configuration details for the given assetIds list.
- body: application/json Roblox.ItemConfiguration.Api.AssetCreationsDetailsRequest
- returns: Roblox.ItemConfiguration.Api.AssetCreationsDetailsResponse[]
- auth: API key
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/creations/get-assets
Gets the user created asset information filtered by the given asset type.
- query: assetType: string, isArchived?: boolean, groupId?: integer, limit?: integer, cursor?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.ItemConfiguration.Api.AssetCreationsResponse_
- auth: API key
- scopes: marketplace.item:read

### POST https://itemconfiguration.roblox.com/v1/delist-item
Delists an item, permanently archiving it so it is no longer visible to any users on the marketplace.
- query: TargetType: integer, TargetId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: marketplace.item:write

### GET https://catalog.roblox.com/v1/favorites/assets/{assetId}/count
Gets the favorite count for the given asset Id.
- path: assetId: integer
- returns: integer
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://catalog.roblox.com/v1/favorites/bundles/{bundleId}/count
Gets the favorite count for the given bundle Id.
- path: bundleId: integer
- returns: integer
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### DELETE https://catalog.roblox.com/v1/favorites/users/{userId}/assets/{assetId}/favorite
Delete a favorite for an asset by the authenticated user.
- path: userId: integer, assetId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: marketplace.favorite:write

### GET https://catalog.roblox.com/v1/favorites/users/{userId}/assets/{assetId}/favorite
Gets the favorite model for the asset and user.
- path: userId: integer, assetId: integer
- returns: Roblox.Catalog.Api.AssetFavoriteModel
- auth: API key
- stability: experimental
- scopes: marketplace.favorite:read

### POST https://catalog.roblox.com/v1/favorites/users/{userId}/assets/{assetId}/favorite
Create a favorite for an asset by the authenticated user.
- path: userId: integer, assetId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: marketplace.favorite:write

### DELETE https://catalog.roblox.com/v1/favorites/users/{userId}/bundles/{bundleId}/favorite
Delete favorite for the bundle by the authenticated user.
- path: userId: integer, bundleId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: marketplace.favorite:write

### GET https://catalog.roblox.com/v1/favorites/users/{userId}/bundles/{bundleId}/favorite
Gets the favorite model for the bundle and user.
- path: userId: integer, bundleId: integer
- returns: Roblox.Catalog.Api.BundleFavoriteModel
- auth: API key
- stability: experimental
- scopes: marketplace.favorite:read

### POST https://catalog.roblox.com/v1/favorites/users/{userId}/bundles/{bundleId}/favorite
Create a favorite for the bundle by the authenticated user.
- path: userId: integer, bundleId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: marketplace.favorite:write

### GET https://catalog.roblox.com/v1/favorites/users/{userId}/favorites/{assetTypeId}/assets
Lists the marketplace assets favorited by a given user with the given assetTypeId.
- path: userId: integer, assetTypeId: integer
- query: limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Catalog.Api.CatalogSearchDetailedResponseItem_
- auth: API key
- stability: experimental
- scopes: marketplace.favorite:read

### GET https://catalog.roblox.com/v1/favorites/users/{userId}/favorites/{subtypeId}/bundles
Lists the bundles favorited by a given user with the given bundle subtypeId.Switched to EAAS style pagination cursors since July 2024.
- path: userId: integer, subtypeId: integer
- query: itemsPerPage?: integer, cursor?: string, isPrevious?: boolean
- returns: Roblox.Catalog.Api.FavoriteBundlesResponse
- auth: API key
- stability: experimental
- scopes: marketplace.favorite:read

### GET https://itemconfiguration.roblox.com/v1/folders
Gets all folders belonging to the User or a Group.
- query: groupId?: integer
- returns: Roblox.ItemConfiguration.Api.Models.Response.Folder.GetFoldersResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### POST https://itemconfiguration.roblox.com/v1/folders
Creates a new folder.
- body: application/json Roblox.ItemConfiguration.Api.Models.Request.Folder.CreateFolderRequest
- returns: Roblox.ItemConfiguration.Api.Models.Response.Folder.CreateFolderResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:write

### DELETE https://itemconfiguration.roblox.com/v1/folders/{folderId}
Deletes a folder.
- path: folderId: string
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: marketplace.item:write

### GET https://itemconfiguration.roblox.com/v1/folders/{folderId}
Get a specific folder by its ID.
- path: folderId: string
- returns: Roblox.ItemConfiguration.Api.Models.Folder.Folder
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### PATCH https://itemconfiguration.roblox.com/v1/folders/{folderId}
Updates folder details.
- path: folderId: string
- body: application/json Roblox.ItemConfiguration.Api.Models.Request.Folder.UpdateFolderRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: marketplace.item:write

### DELETE https://itemconfiguration.roblox.com/v1/folders/{folderId}/items
Removes one or more items from a folder.
- path: folderId: string
- body: application/json Roblox.ItemConfiguration.Api.Models.Request.Folder.DeleteItemsRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: marketplace.item:write

### GET https://itemconfiguration.roblox.com/v1/folders/{folderId}/items
Gets the contents of a specific folder.
- path: folderId: string
- query: limit?: integer, cursor?: string
- returns: Roblox.ItemConfiguration.Api.Models.Response.Folder.GetFolderItemsResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### POST https://itemconfiguration.roblox.com/v1/folders/{folderId}/items
Adds one or more items to a folder.
- path: folderId: string
- body: application/json Roblox.ItemConfiguration.Api.Models.Request.Folder.AddItemsRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: marketplace.item:write

### GET https://itemconfiguration.roblox.com/v1/items
Get an item by its id.
- query: itemType: integer, itemId: string
- returns: Roblox.ItemConfiguration.Api.GetItemResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/items/by-creator
Gets the marketplace items for a creator by item type (e.g. bundle, asset).
- query: bundleType?: integer, assetType?: integer, taxonomy?: string, cursor?: string, limit?: integer, groupId?: integer
- returns: Roblox.ItemConfiguration.Api.GetItemsByCreatorResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/items/by-token
Gets the marketplace items for a token (i.e. an IEC avatar creation token).
- query: tokenId: string, limit: integer, cursor?: string
- returns: Roblox.ItemConfiguration.Api.Models.Response.GetItemsByTokenResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/items/categories
Gets a category hierarchy (by category domain) used to render category chips, e.g. on the creator dashboard.
- query: categoryDomain?: integer
- returns: Roblox.ItemConfiguration.Api.Models.Response.GetCategoriesResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/items/price-floor
Get the price floor.
- query: collectibleItemType: integer, creationType: integer, isPbr: boolean, isEmissive: boolean, assetType?: integer, bundleType?: integer, categoryId?: string
- returns: Roblox.ItemConfiguration.Api.Models.Response.GetPriceFloorResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/items/upload-fee
Get the upload fee for an item type.
- query: bundleType?: integer, assetType?: integer, IsEmissive?: boolean
- returns: Roblox.ItemConfiguration.Api.GetItemUploadFeeResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item-upload-fee:read

### GET https://itemconfiguration.roblox.com/v1/permissions/action-allowed-for-item-type
Returns whether the authenticated user (or group on their behalf) may perform the given marketplace action for a specific asset, bundle, or look type.
- query: action: integer, groupId?: integer, assetType?: integer, bundleType?: integer, lookType?: integer, trustedCreatorCheck?: boolean
- returns: Roblox.ItemConfiguration.Api.Models.Response.IsActionAllowedForItemTypeResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/permissions/groups
Returns a list of allowed groups for a given Roblox.ItemConfiguration.Api.Enums.MarketplaceAction.
- query: action: integer
- returns: Roblox.ItemConfiguration.Api.Models.Request.AllowedGroupsForActionResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://itemconfiguration.roblox.com/v1/permissions/item-types
Gets item types which the requested action can be performed on.
- query: action: integer, targetTypes: integer[]
- returns: Roblox.ItemConfiguration.Api.Models.Response.AllowedItemTypesForActionResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://develop.roblox.com/v1/plugins
Gets plugin details by ids.
- query: pluginIds: integer[]
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Web.Responses.Plugins.PluginResponse_
- auth: none listed
- stability: experimental

### GET https://catalog.roblox.com/v1/subcategories
Lists Subcategory Names and their Ids.
- **Deprecated**
- returns: object
- auth: none listed

### POST https://catalog.roblox.com/v1/topic/get-topics
Gets topics for a populated request, or trending queries when the request has no topic inputs. Topics and queries are mutually exclusive in the response.
- body: application/json Roblox.Catalog.Api.TopicRequestModel
- returns: Roblox.Catalog.Api.TopicResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://catalog.roblox.com/v1/users/{userId}/bundles
Lists the bundles owned by a given user.
- path: userId: integer
- query: cursor?: string, limit?: integer, sortOrder?: integer
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Catalog.Api.OwnedBundleModel_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: user.inventory-item:read

### GET https://catalog.roblox.com/v1/users/{userId}/bundles/{bundleType}
Lists the bundles of a given bundle type owned by a given user.
- path: userId: integer, bundleType: integer
- query: cursor: string, limit?: integer, sortOrder?: integer
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Catalog.Api.OwnedBundleModel_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: user.inventory-item:read

### GET https://inventory.roblox.com/v1/users/{userId}/items/{itemType}/{itemTargetId}
Gets owned items of the specified item type. Game Servers can make requests for any user, but can only make requests for game passes that belong to the place sending the request. Place creators can make requests as if they were the Game Server.
- path: userId: integer, itemType: integer, itemTargetId: integer
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Inventory.Api.Models.IItemModel_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: user.inventory-item:read

### GET https://inventory.roblox.com/v2/assets/{assetId}/owners
Gets a list of owners of an asset.
- path: assetId: integer
- query: limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Inventory.Api.V2.AssetOwnerResponse_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: user.inventory-item:read

### GET https://inventory.roblox.com/v2/collectible-items/{collectibleItemId}/owners
Gets a list of owners of a collectible item.
- path: collectibleItemId: string
- query: limit?: integer, cursor?: string, sortOrder?: integer
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Inventory.Api.V2.CollectibleItemOwnerResponse_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: user.inventory-item:read

### DELETE https://inventory.roblox.com/v2/inventory/asset/{assetId}
Give up an asset owned by the authenticated user. Assets that are created by Roblox user or are limited edition are not eligible for deletion and will return NotEligibleForDelete.
- path: assetId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: user.inventory-item:delete

### GET https://catalog.roblox.com/v2/recommendations/{subject}
Generic recommendations endpoint for various catalog subjects - assets, bundles, user-inventory etc.
- path: subject: string
- query: assetTypeId?: integer, bundleTypeId?: integer, numItems?: integer, assetId?: integer, bundleId?: integer, details?: boolean
- returns: Roblox.Catalog.Api.RecommendationsArrayResponse
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://catalog.roblox.com/v2/search/items/details
Search for catalog items.
- query: RequiredPropertyFilters?: integer[], Taxonomy?: string, AssetTypeIds?: integer[], BundleTypeIds?: integer[], CategoryFilter?: integer, SortAggregation?: integer, SortType?: integer, CreatorType?: integer, CreatorTargetId?: integer, CreatorName?: string, MaxPrice?: integer, MinPrice?: integer, Keyword?: string, IncludeNotForSale?: boolean, TriggeredByTopicDiscovery?: boolean, SalesTypeFilter?: integer, Topics?: string, limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Catalog.Api.CatalogSearchPageResponse_Roblox.Catalog.Api.CatalogSearchDetailedResponseItemV2_
- auth: API key
- stability: experimental
- scopes: marketplace.item:read

### GET https://inventory.roblox.com/v2/users/{userId}/inventory
Get user's inventory by multiple Roblox.Platform.Assets.AssetType.
- path: userId: integer
- query: assetTypes: object[], filterDisapprovedAssets?: boolean, showApprovedOnly?: boolean, limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Inventory.Api.V2.UserAssetItemModelV2_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: user.inventory-item:read
