# Developer products

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /developer-products/v1/universes/{universeId}/gifting-trading
Get gifting/trading status for a universe.
- path: universeId: integer
- returns: GetGiftingTradingStatusResponse
- auth: API key
- stability: experimental
- scopes: universe.managed-pricing:read

### POST /developer-products/v1/universes/{universeId}/gifting-trading
Set gifting/trading status for a universe.
- path: universeId: integer
- body: application/json object
- auth: API key
- stability: experimental
- scopes: universe.managed-pricing:write

### POST /developer-products/v2/universes/{universeId}/developer-products
Create developer product
- path: universeId: integer
- body: multipart/form-data { name: string, description?: string, isForSale?: boolean, price?: integer, imageFile?: string, isManagedPricingEnabled?: boolean }
- returns: DeveloperProductConfigV2
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: developer-product:write

### GET /developer-products/v2/universes/{universeId}/developer-products/creator
List developer products by universe with configuration details
- path: universeId: integer
- query: pageSize?: integer, pageToken?: string, isForSale?: boolean
- returns: ListDeveloperProductConfigsV2Response
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: developer-product:read

### POST /developer-products/v2/universes/{universeId}/developer-products/creator:batchGet
Batch get developer product configs by product IDs
- path: universeId: integer
- body: application/json object
- returns: BatchGetDeveloperProductConfigsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: developer-product:read

### PATCH /developer-products/v2/universes/{universeId}/developer-products/{productId}
Update developer product
- path: universeId: integer, productId: integer
- body: multipart/form-data { name?: string, description?: string, isForSale?: boolean, price?: integer, imageFile?: string, isManagedPricingEnabled?: boolean }
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: developer-product:write

### GET /developer-products/v2/universes/{universeId}/developer-products/{productId}/creator
Get developer product with configuration details
- path: universeId: integer, productId: integer
- returns: DeveloperProductConfigV2
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: developer-product:read

### PATCH /legacy-game-internationalization/v1/developer-products/{developerProductId}/description/language-codes/{languageCode}
Update localized description of a developer product
- path: developerProductId: integer, languageCode: string
- body: application/json Roblox.GameInternationalization.Api.UpdateDeveloperProductDescriptionRequest
- returns: Roblox.GameInternationalization.Api.UpdateDeveloperProductDescriptionResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-developer-product:manage

### GET /legacy-game-internationalization/v1/developer-products/{developerProductId}/icons
Get all icons for a developer product
- path: developerProductId: integer
- query: width?: integer, height?: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetDeveloperProductIconResponse_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-developer-product:manage

### DELETE /legacy-game-internationalization/v1/developer-products/{developerProductId}/icons/language-codes/{languageCode}
Delete a localized icon from a developer product
- path: developerProductId: integer, languageCode: string
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-developer-product:manage

### POST /legacy-game-internationalization/v1/developer-products/{developerProductId}/icons/language-codes/{languageCode}
Update a developer product's localized icon
- path: developerProductId: integer, languageCode: string
- body: multipart/form-data { Files?: string }
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-developer-product:manage

### GET /legacy-game-internationalization/v1/developer-products/{developerProductId}/name-description
Get all names and descriptions of a developer product
- path: developerProductId: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.NameDescription_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-developer-product:manage

### DELETE /legacy-game-internationalization/v1/developer-products/{developerProductId}/name-description/language-codes/{languageCode}
Delete localized name and description of a developer product
- path: developerProductId: integer, languageCode: string
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-developer-product:manage

### PATCH /legacy-game-internationalization/v1/developer-products/{developerProductId}/name-description/language-codes/{languageCode}
Update localized name and description of a developer product
- path: developerProductId: integer, languageCode: string
- body: application/json Roblox.GameInternationalization.Api.UpdateDeveloperProductNameDescriptionRequest
- returns: Roblox.GameInternationalization.Api.UpdateDeveloperProductNameDescriptionResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-developer-product:manage

### PATCH /legacy-game-internationalization/v1/developer-products/{developerProductId}/name/language-codes/{languageCode}
Update localized name of a developer product
- path: developerProductId: integer, languageCode: string
- body: application/json Roblox.GameInternationalization.Api.UpdateDeveloperProductNameRequest
- returns: Roblox.GameInternationalization.Api.UpdateDeveloperProductNameResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-developer-product:manage
