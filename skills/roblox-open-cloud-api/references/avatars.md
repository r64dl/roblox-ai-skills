# Avatars

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /cloud/v2/users/{user_id}/operations/{operation_id}
Get User Thumbnail Generation Operation
- path: user_id: string, operation_id: string
- returns: OpenCloudUsers.Operation
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: stable

### GET /cloud/v2/users/{user_id}:generateThumbnail
Generate User Thumbnail
- path: user_id: string
- query: size?: integer, format?: string, shape?: string
- returns: OpenCloudUsers.Operation
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: stable

### GET /look-api/v1/groups/{curatorGroupIdString}/looks/{lookType}
Lists the looks of one type that a group created.
- path: curatorGroupIdString: string, lookType: string
- query: limit?: integer, cursor?: string, isPrevious?: boolean, universeId?: integer
- returns: GetLooksByCuratorResponse
- auth: API key
- stability: experimental
- scopes: marketplace.look:read

### POST /look-api/v1/looks/create
Creates an avatar or makeup look.
- body: application/json object
- returns: CreateLookResponse
- auth: API key
- stability: experimental
- scopes: marketplace.look:write

### POST /look-api/v1/looks/favorite/create
Adds a look to the signed-in user's favorites.
- body: application/json object
- returns: LookFavoriteResponse
- auth: API key
- stability: experimental
- scopes: marketplace.favorite:write

### POST /look-api/v1/looks/favorite/delete
Removes a look from the signed-in user's favorites.
- body: application/json object
- returns: LookFavoriteResponse
- auth: API key
- stability: experimental
- scopes: marketplace.favorite:write

### POST /look-api/v1/looks/preview
Previews the items and price of an avatar or makeup look without creating it.
- body: application/json object
- returns: PreviewAvatarResponse
- auth: API key
- stability: experimental
- scopes: marketplace.look:read

### POST /look-api/v1/looks/purchase-details
Gets the items and price for buying a set of avatar items as a look.
- body: application/json object
- returns: PurchaseDetailsRequest
- auth: API key
- stability: experimental
- scopes: marketplace.look:read

### DELETE /look-api/v1/looks/{lookId}
Deletes a look.
- path: lookId: string
- auth: API key
- stability: experimental
- scopes: marketplace.look:write

### PATCH /look-api/v1/looks/{lookId}
Updates a look's name or description.
- path: lookId: string
- body: application/json object
- auth: API key
- stability: experimental
- scopes: marketplace.look:write

### GET /look-api/v1/looks/{lookId}/favorite
Gets whether the signed-in user has favorited a look.
- path: lookId: string
- returns: LookFavoriteResponse
- auth: API key
- stability: experimental
- scopes: marketplace.favorite:read

### GET /look-api/v1/users/{curatorUserIdString}/looks
Lists the avatar looks that a user created.
- path: curatorUserIdString: string
- query: limit?: integer, cursor?: string, isPrevious?: boolean
- returns: GetLooksByCuratorResponse
- auth: API key
- stability: experimental
- scopes: marketplace.look:read

### GET /look-api/v1/users/{curatorUserIdString}/looks/{lookType}
Lists the looks of one type that a user created.
- path: curatorUserIdString: string, lookType: string
- query: limit?: integer, cursor?: string, isPrevious?: boolean, universeId?: integer
- returns: GetLooksByCuratorResponse
- auth: API key
- stability: experimental
- scopes: marketplace.look:read

### GET /look-api/v2/looks/by-outfit/{outfitId}
Gets the details of the look made from an outfit.
- path: outfitId: integer
- returns: GetLookDetailResponseV2
- auth: API key
- stability: experimental
- scopes: marketplace.look:read

### GET /look-api/v2/looks/{LookId}
Gets a look's details: its name, description, items and prices.
- path: lookId: string
- returns: GetLookDetailResponseV2
- auth: API key
- stability: experimental
- scopes: marketplace.look:read

### GET https://thumbnails.roblox.com/v1/users/avatar-3d
Get Avatar 3d object for a user
- query: userId: integer
- auth: API key, OAuth 2.0
- stability: beta
- scopes: thumbnail:read
