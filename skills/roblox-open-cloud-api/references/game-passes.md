# Game passes

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /game-passes/v1/game-passes/universes/{universeid}/sales-limit
Checks if a game pass can be put on sale
- path: universeid: integer
- returns: GetSalesLimitInfoResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: game-pass:read

### POST /game-passes/v1/game-passes/{gamePassId}:revokeOwnership
Post request to revoke a game pass from a user
- path: gamePassId: integer
- auth: API key
- stability: experimental
- scopes: user.inventory-item:delete

### GET /game-passes/v1/metadata
Get request to fetch metadata on the service
- returns: GamePassMetadataResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: game-pass:read

### POST /game-passes/v1/universes/{universeId}/game-passes
Create game pass
- path: universeId: integer
- body: multipart/form-data { name: string, description?: string, imageFile?: string, isForSale?: boolean, price?: integer, isManagedPricingEnabled?: boolean, isTrialEnabled?: boolean }
- returns: GamePassConfigV2
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: game-pass:write

### GET /game-passes/v1/universes/{universeId}/game-passes/creator
List game passes by universe with configuration details
- path: universeId: integer
- query: pageSize?: integer, pageToken?: string, isForSale?: boolean
- returns: ListGamePassConfigsByUniverseResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: game-pass:read

### POST /game-passes/v1/universes/{universeId}/game-passes/creator:batchGet
Batch get game pass configs by their game pass ids
- path: universeId: integer
- body: application/json object
- returns: BatchGetGamePassConfigsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: game-pass:read

### PATCH /game-passes/v1/universes/{universeId}/game-passes/{gamePassId}
Update game pass
- path: universeId: integer, gamePassId: integer
- body: multipart/form-data { name?: string, description?: string, file?: string, imageFile?: string, isForSale?: boolean, price?: integer, isManagedPricingEnabled?: boolean, isTrialEnabled?: boolean }
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: game-pass:write

### GET /game-passes/v1/universes/{universeId}/game-passes/{gamePassId}/creator
Get game pass with configuration details
- path: universeId: integer, gamePassId: integer
- returns: GamePassConfigV2
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: game-pass:read

### PATCH /legacy-game-internationalization/v1/game-passes/{gamePassId}/description/language-codes/{languageCode}
Update localized description of a game pass
- path: gamePassId: integer, languageCode: string
- body: application/json Roblox.GameInternationalization.Api.UpdateGamePassDescriptionRequest
- returns: Roblox.GameInternationalization.Api.UpdateGamePassDescriptionResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-game-pass:manage

### GET /legacy-game-internationalization/v1/game-passes/{gamePassId}/icons
Get all icons for a game pass
- path: gamePassId: integer
- query: width?: integer, height?: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetGamePassIconResponse_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-game-pass:manage

### DELETE /legacy-game-internationalization/v1/game-passes/{gamePassId}/icons/language-codes/{languageCode}
Delete a localized icon from a game pass
- path: gamePassId: integer, languageCode: string
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-game-pass:manage

### POST /legacy-game-internationalization/v1/game-passes/{gamePassId}/icons/language-codes/{languageCode}
Update a game pass's localized icon
- path: gamePassId: integer, languageCode: string
- body: multipart/form-data { Files?: string }
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-game-pass:manage

### GET /legacy-game-internationalization/v1/game-passes/{gamePassId}/name-description
Get all names and descriptions of a game pass
- path: gamePassId: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.NameDescription_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-game-pass:manage

### DELETE /legacy-game-internationalization/v1/game-passes/{gamePassId}/name-description/language-codes/{languageCode}
Delete localized name and description of a game pass
- path: gamePassId: integer, languageCode: string
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-game-pass:manage

### PATCH /legacy-game-internationalization/v1/game-passes/{gamePassId}/name-description/language-codes/{languageCode}
Update localized name and description of a game pass
- path: gamePassId: integer, languageCode: string
- body: application/json Roblox.GameInternationalization.Api.UpdateGamePassNameDescriptionRequest
- returns: Roblox.GameInternationalization.Api.UpdateGamePassNameDescriptionResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-game-pass:manage

### PATCH /legacy-game-internationalization/v1/game-passes/{gamePassId}/name/language-codes/{languageCode}
Update localized name of a game pass
- path: gamePassId: integer, languageCode: string
- body: application/json Roblox.GameInternationalization.Api.UpdateGamePassNameRequest
- returns: Roblox.GameInternationalization.Api.UpdateGamePassNameResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-game-pass:manage

### GET https://thumbnails.roblox.com/v1/game-passes
Thumbnails game pass icons.
- query: gamePassIds: integer[], size?: string, format?: string, isCircular?: boolean
- auth: none listed
- stability: stable
