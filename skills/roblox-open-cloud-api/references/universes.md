# Universes

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /cloud/v2/universes/{universeId}
Get Universe
- path: universeId: string
- returns: OpenCloudUniversesService.Universe
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: stable

### PATCH /cloud/v2/universes/{universeId}
Update Universe
- path: universeId: string
- query: updateMask?: string
- body: application/json object
- returns: OpenCloudUniversesService.Universe
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe:write

### GET /cloud/v2/universes/{universeId}/secrets
List Secrets
- path: universeId: integer
- query: limit?: integer, cursor?: string
- returns: SecretPaginatedList
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.secret:read, universe.secret:read

### POST /cloud/v2/universes/{universeId}/secrets
Create Secret
- path: universeId: integer
- body: application/json Secret
- returns: Secret
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.secret:write, universe.secret:write

### GET /cloud/v2/universes/{universeId}/secrets/public-key
Get Public Key
- path: universeId: integer
- returns: Secret
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.secret:read, universe.secret:read

### DELETE /cloud/v2/universes/{universeId}/secrets/{secretId}
Delete Secret
- path: universeId: integer, secretId: string
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.secret:write, universe.secret:write

### PATCH /cloud/v2/universes/{universeId}/secrets/{secretId}
Update Secret
- path: universeId: integer, secretId: string
- body: application/json Secret
- returns: Secret
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.secret:write, universe.secret:write

### POST /cloud/v2/universes/{universeId}:publishMessage
Publish Universe Message
- path: universeId: string
- body: application/json object
- returns: Google_Protobuf_WellKnownTypes_Empty
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-messaging-service:publish

### POST /cloud/v2/universes/{universeId}:restartServers
Restart Universe Servers
- path: universeId: string
- body: application/json object
- returns: RestartUniverseServersResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe:write

### GET /cloud/v2/universes/{universe_id}/subscription-products/{subscription_product_id}/subscriptions/{subscription_id}
Get Subscription
- path: universe_id: string, subscription_product_id: string, subscription_id: string
- query: view?: string
- returns: Roblox.Subscriptions.OpenCloud.V2.Subscription
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe:write, universe.subscription-product.subscription:read

### GET /core-content/v1/allowlist-self-enrollment-eligibility
Checks whether a universe is eligible for self-enrollment in the Core Content allowlist. The universe must not already have an active universe bypass, expedited bypass, or expedited deposit. The acting user must be the resolved owner or have publish / view-analytics access. Eligibility follows the resolved owner user id (user owner, or group owner for group universes).
- query: universeId: integer
- returns: GetAllowlistSelfEnrollmentEligibilityResponse
- auth: API key
- stability: experimental
- scopes: universe.publish-eligibility:read

### GET /core-content/v1/creator-eligibility/{userId}
Get the eligibility status of a single creator.
- path: userId: integer
- returns: GetCreatorEligibilityResponse
- auth: API key
- stability: experimental
- scopes: user.publish-eligibility:read

### POST /core-content/v1/transaction/{universeId}
Creates or resumes the creator's deposit transaction for the given universe.
- path: universeId: integer
- body: application/json object
- returns: CreateUniverseTransactionResponse
- auth: API key
- stability: experimental
- scopes: universe.fee-deposit:write

### POST /core-content/v1/transaction/{universeId}/refund
Refunds the acting creator's current Pending/Charged transaction for the given universe.
- path: universeId: integer
- query: variant?: object
- auth: API key
- stability: experimental
- scopes: universe.fee-deposit:write

### GET /core-content/v1/transaction/{universeId}/status
Gets transaction status for the acting creator and universe.
- path: universeId: integer
- query: variant?: object
- returns: UniverseTransactionStatusResponse
- auth: API key
- stability: experimental
- scopes: universe.fee-deposit:read

### POST /core-content/v1/universe-eligibility/batch
Batch get the eligibility status of multiple universes.
- body: application/json object
- returns: BatchGetUniversePublishEligibilityResponse
- auth: API key
- stability: experimental
- scopes: universe.publish-eligibility:read

### GET /core-content/v1/universe-eligibility/{universeId}/creator-eligibility
Get the creator eligibility for the owner of a universe. Requires either GranularEdit access or ViewAnalytics access on the universe for the acting user.
- path: universeId: integer
- returns: GetUniverseCreatorEligibilityResponse
- auth: API key
- stability: experimental
- scopes: universe.publish-eligibility:read

### GET /core-content/v2/universe/{universeId}/age-estimation-status
Gets whether the universe owner's AMP age estimation (FAE) is verified and whether they can invite playtesters. Requires publish access or analytics view access on the universe.
- path: universeId: integer
- returns: GetUniverseAgeEstimationStatusResponse
- auth: API key
- stability: experimental
- scopes: universe.publish-eligibility:read

### GET /core-content/v2/universe/{universeId}/audience-reach
Gets the effective audience reach for a universe.
- path: universeId: integer
- returns: GetUniverseAudienceReachResponse
- auth: API key
- stability: experimental
- scopes: universe.publish-eligibility:read

### GET /core-content/v2/universe/{universeId}/chip-status
Gets the playability and audience chip status for a universe.
- path: universeId: integer
- returns: GetUniverseChipStatusResponse
- auth: API key
- stability: experimental
- scopes: universe.publish-eligibility:read

### GET /core-content/v2/user/{userId}/publish-permissions
Gets backend-derived publish permissions for a creator.
- path: userId: integer
- returns: CreatorPublishPermissionsResponse
- auth: API key
- stability: experimental
- scopes: user.publish-eligibility:read

### GET /creator-transparency-service/v1/restriction
GetRestriction
- query: content_id: string, content_type: string
- returns: GetRestrictionResponse
- auth: API key
- stability: experimental
- scopes: universe.access-restriction:read

### POST /experience-guidelines-api/experience-guidelines/get-age-recommendation
Gets the age recommendation for an experience.
- body: application/json V1Beta1.GetAgeRecommendationsRequest
- returns: V1Beta1.GetAgeRecommendationResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:read

### GET /experience-guidelines-service/v1beta1/countries
Gets all country names.
- returns: V1Beta1.GetAllCountriesResponse
- auth: API key
- stability: experimental
- scopes: universe.audience-restriction:read

### GET /experience-guidelines-service/v1beta1/creator-controls-age-restriction/{universeId}
Gets the creator controls age restriction for an experience.
- path: universeId: integer
- returns: V1Beta1.GetCreatorControlsAgeRestrictionResponse
- auth: API key
- stability: experimental
- scopes: universe.audience-restriction:read

### POST /experience-guidelines-service/v1beta1/creator-controls-age-restriction/{universeId}
Saves the creator controls age restriction for an experience.
- path: universeId: integer
- body: application/json object
- returns: V1Beta1.SaveCreatorControlsAgeRestrictionResponse
- auth: API key
- stability: experimental
- scopes: universe.audience-restriction:write

### GET /experience-guidelines-service/v1beta1/creator-controls-geo-restriction/{universeId}
Gets the creator controls geo restriction for an experience.
- path: universeId: integer
- returns: V1Beta1.GetCreatorControlsGeoRestrictionResponse
- auth: API key
- stability: experimental
- scopes: universe.audience-restriction:read

### POST /experience-guidelines-service/v1beta1/creator-controls-geo-restriction/{universeId}
Saves the creator controls geo restriction for an experience.
- path: universeId: integer
- body: application/json object
- returns: V1Beta1.SaveCreatorControlsGeoRestrictionResponse
- auth: API key
- stability: experimental
- scopes: universe.audience-restriction:write

### POST /experience-guidelines-service/v2beta1/detailed-guidelines
Gets the detailed age guidelines for an experience.
- body: application/json object
- returns: V2Beta1.GetDetailedGuidelinesResponse
- auth: API key
- stability: experimental
- scopes: universe.content-maturity:read

### GET /experience-subscriptions/v1/experiences/{experienceId}/experience-subscriptions
Get developer subscription products for a universe.
- path: experienceId: integer
- query: Cursor?: string, ResultsPerPage?: integer
- returns: GetDeveloperSubscriptionProductsByUniverseResponse
- auth: API key
- stability: experimental
- scopes: universe.subscription-product:read

### GET /experience-subscriptions/v1/experiences/{experienceId}/experience-subscriptions/permission
Get the developer subscription permission for the requesting user.
- path: experienceId: integer
- returns: GetDeveloperSubscriptionPermissionResponse
- auth: API key
- stability: experimental
- scopes: universe.subscription-product:read

### GET /experience-subscriptions/v1/experiences/{experienceId}/experience-subscriptions/prices
Gets the USD prices per price tier.
- path: experienceId: integer
- returns: GetDeveloperSubscriptionPricingResponse
- auth: API key
- stability: experimental
- scopes: universe.subscription-product:read

### GET /experience-subscriptions/v1/experiences/{experienceId}/experience-subscriptions/{subscriptionProductId}
Get an existing developer subscription product by id.
- path: experienceId: integer, subscriptionProductId: string
- returns: DeveloperSubscriptionProductApiResponseModel
- auth: API key
- stability: experimental
- scopes: universe.subscription-product:read

### PATCH /experience-subscriptions/v1/experiences/{experienceId}/experience-subscriptions/{subscriptionProductId}
Update a developer subscription product.
- path: experienceId: integer, subscriptionProductId: string
- body: application/json object
- returns: UpdateDeveloperSubscriptionProductResponse
- auth: API key
- stability: experimental
- scopes: universe.subscription-product:write

### GET /fiat-paid-access-service/v1/payout/account-status
- returns: Roblox.PaidAccess.FiatPaidAccessService.V1.GetFiatPayoutAccountStatusResponse
- auth: API key
- stability: experimental
- scopes: universe.fiat-paid-access:read

### GET /fiat-paid-access-service/v1/product/prices
- returns: Roblox.PaidAccess.FiatPaidAccessService.V1.GetConfiguredPricesResponse
- auth: API key
- stability: experimental
- scopes: universe.fiat-paid-access:read

### GET /fiat-paid-access-service/v1/product/seller
- query: limit?: integer, groupId?: integer, cursor?: string, fetchBackwardsFromCursor?: boolean
- returns: Roblox.PaidAccess.FiatPaidAccessService.V1.GetProductsBySellerResponse
- auth: API key
- stability: experimental
- scopes: universe.fiat-paid-access:read

### GET /fiat-paid-access-service/v1/purchase/list
- query: rootPlaceId?: integer, limit?: integer, fetchBackwardsFromCursor?: boolean, startTime?: string, endTime?: string, cursor?: string
- returns: Roblox.PaidAccess.FiatPaidAccessService.V1.GetPurchasesByProductResponse
- auth: API key
- stability: experimental
- scopes: universe.fiat-paid-access:read

### GET /fiat-paid-access-service/v1/purchase/refund-eligibility
- query: rootPlaceId?: integer
- returns: Roblox.PaidAccess.FiatPaidAccessService.V1.GetRefundEligibilityResponse
- auth: API key
- stability: experimental
- scopes: universe.fiat-paid-access:read

### GET /legacy-develop/v1/universes/multiget/permissions
Returns an array of granted and declined permissions related to the universes with the ids in ids for the authenticated user.
- query: ids: integer[]
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.UniverseIdPermissionsModel_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### POST /legacy-develop/v1/universes/{universeId}/activate
Activates a universes.
- path: universeId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### POST /legacy-develop/v1/universes/{universeId}/deactivate
Deactivates a universe.
- path: universeId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### GET /legacy-develop/v1/universes/{universeId}/permissions
Returns list of granted and declined permissions related to the universe with the id universeId for authenticated user
- path: universeId: integer
- returns: Roblox.Api.Develop.Models.UniversePermissionsModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### POST /messaging-service/v1/universes/{universeId}/topics/{topic}
Publish a cross-server message to a universe
- path: universeId: integer, topic: string
- body: application/json object
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe-messaging-service:publish

### DELETE /preset-chat/v2/creator/universe/{universeId}/preset-chat
Reverts the universe to Roblox default presets. Transitions the most recent PUBLISHED version to REVOKED_DEFAULT_RESET and clears isLive.
- path: universeId: integer
- returns: RevertToDefaultsResponse
- auth: API key
- stability: experimental
- scopes: universe.preset-chat:write

### GET /preset-chat/v2/creator/universe/{universeId}/preset-chat
Returns the current preset chat state for a universe, including overall status and per-preset statuses. Used by Creator Hub to render the preset management UI.
- path: universeId: integer
- returns: GetUniversePresetStateResponse
- auth: API key
- stability: experimental
- scopes: universe.preset-chat:read

### POST /preset-chat/v2/creator/universe/{universeId}/preset-chat/draft
Creates or updates a draft preset configuration for the universe. Full-replace model: if a DRAFT already exists it is overwritten; otherwise a new one is created. Blocks if a version is currently in PENDING_TRANSLATIONS or PENDING_SAFETY.
- path: universeId: integer
- body: application/json object
- returns: UpsertPresetDraftResponse
- auth: API key
- stability: experimental
- scopes: universe.preset-chat:write

### POST /preset-chat/v2/creator/universe/{universeId}/preset-chat/publish
Publishes the current DRAFT version, triggering translation and safety validation. Returns quickly — full validation is asynchronous. Rate-limited to 3 successful publishes per universe per 24 hours.
- path: universeId: integer
- returns: PublishPresetVersionResponse
- auth: API key
- stability: experimental
- scopes: universe.preset-chat:write

### GET /shops-api/v1/shops
Returns a list of shops for the given scope.
- query: scope.type: ScopeType, scope.scopeId: string
- returns: ListShopsByScopeResponse
- auth: API key
- stability: experimental
- scopes: universe.shop:read

### GET /shops-api/v1/shops/{shopId}/creator
Returns the creator-facing shop configuration for a given shop.
- path: shopId: integer
- query: shopView?: ShopViewType
- returns: GetShopConfigResponse
- auth: API key
- stability: experimental
- scopes: universe.shop:read

### GET /shops-api/v1/shops/{shopId}/items/creator
Returns a paginated list of products in a shop.
- path: shopId: integer
- query: pageSize?: integer, pageToken?: string
- returns: ListShopItemsResponse
- auth: API key
- stability: experimental
- scopes: universe.shop:read

### POST /universes/v1/universes/create
Creates an experience from a template place, owned by the caller or by a group.
- query: groupId?: integer
- body: application/json object
- returns: CreateUniverseOperationResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:write

### GET https://develop.roblox.com/v1/gametemplates
Gets a page of templates that can be used to start off making games.
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.GameTemplateModel_
- auth: none listed
- stability: experimental

### GET https://develop.roblox.com/v1/universes/multiget
Gets a list of universes.
- query: ids: integer[]
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.UniverseModel_
- auth: none listed
- stability: experimental

### GET https://develop.roblox.com/v1/universes/{universeId}
Gets a Roblox.Api.Develop.Models.UniverseModel.
- path: universeId: integer
- returns: Roblox.Api.Develop.Models.UniverseModel
- auth: none listed
- stability: experimental

### GET https://gameinternationalization.roblox.com/v2/supported-languages/games/{gameId}
Get the supported languages for a game.
- path: gameId: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.LanguageWithLocales_
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://groups.roblox.com/v2/{entityType}/{entityId}/permissions/resolved
Get Resolved Permissions
- path: entityType: string, entityId: string
- query: groupId: integer
- returns: Roblox.Groups.Api.ResolvedPermissionsForEntityResponse
- auth: API key
- stability: experimental
- scopes: group.permission:read
