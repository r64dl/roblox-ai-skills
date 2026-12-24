# Creator Store

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### POST /cloud/v2/creator-store-products
Create Creator Store Product
- body: application/json MarketplaceFiatService.CreatorStoreProduct
- returns: MarketplaceFiatService.CreatorStoreProduct
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: creator-store-product:write

### GET /cloud/v2/creator-store-products/{creator_store_product_id}
Get Creator Store Product
- path: creator_store_product_id: string
- returns: MarketplaceFiatService.CreatorStoreProduct
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: creator-store-product:read

### PATCH /cloud/v2/creator-store-products/{creator_store_product_id}
Update Creator Store Product
- path: creator_store_product_id: string
- query: updateMask?: string, allowMissing?: boolean
- body: application/json MarketplaceFiatService.CreatorStoreProduct
- returns: MarketplaceFiatService.CreatorStoreProduct
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: creator-store-product:write

### GET /marketplace-fiat-service/v1/purchaser/payments
- query: pageInfo.cursor?: string, pageInfo.pageSize?: integer, pageInfo.previous?: boolean, startDateTime?: string, endDateTime?: string, purchasePriceFilter?: Roblox.MarketplaceFiat.Shared.V1Beta1.PurchasePriceFilter
- returns: Roblox.MarketplaceFiat.MarketplaceFiatAccountService.V1Beta1.GetPurchaserPaymentsResponse
- auth: API key
- stability: experimental
- scopes: creator-store.purchase:read

### GET /marketplace-fiat-service/v1/purchaser/report/payments
- query: startDate?: string, endDate?: string, purchasePriceFilter?: MarketplaceFiatService.Models.PriceFilter
- returns: string
- auth: API key
- stability: experimental
- scopes: creator-store.purchase:read

### GET /marketplace-fiat-service/v1/seller/balance
- returns: Roblox.MarketplaceFiat.MarketplaceFiatAccountService.V1Beta1.GetSellerAccountBalanceResponse
- auth: API key
- stability: experimental
- scopes: creator-store.payout:read

### GET /marketplace-fiat-service/v1/seller/payments
- query: pageInfo.cursor?: string, pageInfo.pageSize?: integer, pageInfo.previous?: boolean, startDateTime?: string, endDateTime?: string, purchasePriceFilter?: Roblox.MarketplaceFiat.Shared.V1Beta1.PurchasePriceFilter
- returns: Roblox.MarketplaceFiat.MarketplaceFiatAccountService.V1Beta1.GetSellerPaymentsResponse
- auth: API key
- stability: experimental
- scopes: creator-store.payout:read

### GET /marketplace-fiat-service/v1/seller/payouts
- query: pageInfo.cursor?: string, pageInfo.pageSize?: integer, pageInfo.previous?: boolean
- returns: Roblox.MarketplaceFiat.MarketplaceFiatAccountService.V1Beta1.GetSellerPayoutsResponse
- auth: API key
- stability: experimental
- scopes: creator-store.payout:read

### GET /marketplace-fiat-service/v1/seller/payouts-total
- returns: Roblox.MarketplaceFiat.MarketplaceFiatAccountService.V1Beta1.GetSellerPayoutsTotalResponse
- auth: API key
- stability: experimental
- scopes: creator-store.payout:read

### GET /marketplace-fiat-service/v1/seller/products/{productType}
- path: productType: Roblox.MarketplaceFiat.Shared.V1Beta1.ProductType
- query: isFree?: boolean, isPurchasablePerSeller?: boolean, includePricing?: boolean, pageInfo.cursor?: string, pageInfo.pageSize?: integer, pageInfo.previous?: boolean
- returns: Roblox.MarketplaceFiat.MarketplaceFiatAccountService.V1Beta1.GetSellerFiatProductsResponse
- auth: API key
- stability: experimental
- scopes: creator-store-product:read

### GET /marketplace-fiat-service/v1/seller/report/payments
- query: startDate?: string, endDate?: string, purchasePriceFilter?: MarketplaceFiatService.Models.PriceFilter
- returns: string
- auth: API key
- stability: experimental
- scopes: creator-store.payout:read

### GET /marketplace-publishing-requirements-api/v1/requirements
Gets publishing and pricing requirements for a given CreatorStore product and Creator
- query: MarketplaceType?: object, AssetType?: object, AssetSubTypes?: AssetSubType[], AssetId?: integer, AssetVersionNumber?: integer, RequirementChecks?: RequirementCheck[]
- returns: MarketplacePublishingRequirementsApi.GetRequirementsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: creator-store-product:read

### DELETE /toolbox-service/v1/saves
Deletes a save.
- query: targetType?: object, targetId?: integer, collectionName?: string
- auth: API key
- stability: beta
- scopes: creator-store-save:write

### GET /toolbox-service/v1/saves
Gets saves from a collection.
- query: targetType?: object, targetId?: integer, collectionName?: string, sortBy?: object, sortDirection?: object, limit?: integer, page?: integer, keyword?: string, hideOwnedAssets?: boolean
- returns: GetSavesResponse
- auth: API key
- stability: beta
- scopes: creator-store-save:read

### POST /toolbox-service/v1/saves
Creates a save.
- body: application/json CreateSaveRequest
- auth: API key
- stability: beta
- scopes: creator-store-save:write

### POST /toolbox-service/v1/saves:bulkDelete
Bulk deletes saves. Max of 5000 saves per request.
- body: application/json BulkDeleteSavesRequest
- returns: BulkDeleteSavesResponse
- auth: API key
- stability: beta
- scopes: creator-store-save:write

### POST /toolbox-service/v2/assets:search
Search Creator Store Assets
- body: application/json SearchCreatorStoreAssetsRequest
- returns: SearchCreatorStoreAssetsResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: creator-store-product:read

### GET /toolbox-service/v2/home/configuration
Fetches the consolidated v2 home configuration: the frontend taxonomy tree (navigation, swimlanes, layout, and bottom-grid hints) from `Resources/SubcategoriesTaxonomyV2.jsonc`. Display names are localized for the requested locale.
- query: locale?: string, placeId?: integer
- returns: HomeTaxonomyNode
- auth: API key
- stability: experimental
- scopes: creator-store:read
