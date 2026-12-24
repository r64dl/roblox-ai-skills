# Inventories

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /cloud/v2/users/{user_id}/inventory-items
List Inventory Items
- path: user_id: string
- query: maxPageSize?: integer, pageToken?: string, filter?: string
- returns: ListInventoryItemsResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: user.inventory-item:read

### DELETE https://inventory.roblox.com/v1/collections/items/{itemType}/{itemTargetId}
Removes an item to the appropriate collection
- path: itemType: integer, itemTargetId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: user.showcase:write

### POST https://inventory.roblox.com/v1/collections/items/{itemType}/{itemTargetId}
Adds an item to the appropriate collection
- path: itemType: integer, itemTargetId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: user.showcase:write

### GET https://inventory.roblox.com/v1/users/{userId}/assets/collectibles
Gets all collectible assets owned by the specified user.
- path: userId: integer
- query: assetType?: integer, limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Inventory.Api.Models.CollectibleUserAssetModel_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: user.inventory-item:read

### GET https://inventory.roblox.com/v1/users/{userId}/items/{itemType}/{itemTargetId}/is-owned
Gets whether a user owns an item of type itemType with id itemTargetId.
- path: userId: integer, itemType: integer, itemTargetId: integer
- returns: boolean
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: user.inventory-item:read

### GET https://inventory.roblox.com/v1/users/{userId}/places/inventory
Gets Created, MyGames, or OtherGames places inventory for a user
- path: userId: integer
- query: placesTab: integer, itemsPerPage: integer, cursor: integer
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Inventory.Api.Models.PlaceModel_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: user.inventory-item:read

### GET https://inventory.roblox.com/v2/users/{userId}/inventory/{assetTypeId}
Gets user's inventory based on specific asset type
- path: userId: integer, assetTypeId: integer
- query: limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Inventory.Api.Models.InventoryItemModel_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: user.inventory-item:read
