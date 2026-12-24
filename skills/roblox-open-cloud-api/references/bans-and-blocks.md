# Bans and blocks

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /cloud/v2/universes/{universeId}/places/{placeId}/user-restrictions
List User Restrictions
- path: universeId: string, placeId: string
- query: maxPageSize?: integer, pageToken?: string
- returns: Roblox.OpenCloud.Cloud.V2.ListUserRestrictionsResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe.user-restriction:read

### GET /cloud/v2/universes/{universeId}/places/{placeId}/user-restrictions/{userRestrictionId}
Get User Restriction
- path: universeId: string, placeId: string, userRestrictionId: string
- returns: Roblox.OpenCloud.Cloud.V2.UserRestriction
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe.user-restriction:read

### PATCH /cloud/v2/universes/{universeId}/places/{placeId}/user-restrictions/{userRestrictionId}
Update User Restriction
- path: universeId: string, placeId: string, userRestrictionId: string
- query: updateMask?: string, idempotencyKey.key?: string, idempotencyKey.firstSent?: string
- body: application/json object
- returns: Roblox.OpenCloud.Cloud.V2.UserRestriction
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe.user-restriction:write

### GET /cloud/v2/universes/{universeId}/user-restrictions
List User Restrictions
- path: universeId: string
- query: maxPageSize?: integer, pageToken?: string
- returns: Roblox.OpenCloud.Cloud.V2.ListUserRestrictionsResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe.user-restriction:read

### GET /cloud/v2/universes/{universeId}/user-restrictions/{userRestrictionId}
Get User Restriction
- path: universeId: string, userRestrictionId: string
- returns: Roblox.OpenCloud.Cloud.V2.UserRestriction
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe.user-restriction:read

### PATCH /cloud/v2/universes/{universeId}/user-restrictions/{userRestrictionId}
Update User Restriction
- path: universeId: string, userRestrictionId: string
- query: updateMask?: string, idempotencyKey.key?: string, idempotencyKey.firstSent?: string
- body: application/json object
- returns: Roblox.OpenCloud.Cloud.V2.UserRestriction
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe.user-restriction:write

### GET /cloud/v2/universes/{universeId}/user-restrictions:listLogs
List User Restriction Logs
- path: universeId: string
- query: maxPageSize?: integer, pageToken?: string, filter?: string
- returns: Roblox.OpenCloud.Cloud.V2.ListUserRestrictionLogsResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe.user-restriction:read
