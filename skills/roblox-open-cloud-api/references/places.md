# Places

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /cloud/v2/universes/{universeId}/places/{placeId}
Get Place
- path: universeId: string, placeId: string
- returns: Place
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: stable

### PATCH /cloud/v2/universes/{universeId}/places/{placeId}
Update Place
- path: universeId: string, placeId: string
- query: updateMask?: string
- body: application/json object
- returns: Place
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe.place:write

### GET /cloud/v2/universes/{universe_id}/places/{place_id}/instances/{instance_id}
Get Instance
- path: universe_id: string, place_id: string, instance_id: string
- returns: Dmaas.Operation
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe.place.instance:read

### PATCH /cloud/v2/universes/{universe_id}/places/{place_id}/instances/{instance_id}
Update Instance
- path: universe_id: string, place_id: string, instance_id: string
- query: updateMask?: string
- body: application/json Instance
- returns: Dmaas.Operation
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe.place.instance:write

### GET /cloud/v2/universes/{universe_id}/places/{place_id}/instances/{instance_id}/operations/{operation_id}
Get Update Instance Operation
- path: universe_id: string, place_id: string, instance_id: string, operation_id: string
- returns: Dmaas.Operation
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: beta

### GET /cloud/v2/universes/{universe_id}/places/{place_id}/instances/{instance_id}:listChildren
List Instance Children
- path: universe_id: string, place_id: string, instance_id: string
- query: maxPageSize?: integer, pageToken?: string
- returns: Dmaas.Operation
- auth: API key
- stability: beta
- scopes: universe.place.instance:read

### GET /content-safety/v1/places/{assetId}/safety-status
Retrieves the safety status of a place. Requires edit permission on the place's universe.
- path: assetId: integer
- returns: GetPlaceSafetyStatusByIdResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.place:read

### GET /legacy-develop/v1/places/{placeId}/teamcreate/active_session/members
List of users in the active Team Create session
- path: placeId: integer
- query: limit?: integer, cursor?: string
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Web.Responses.Users.SkinnyUserResponse_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-team-collaboration:manage

### DELETE /legacy-develop/v2/teamtest/{placeId}
Close a game instance that is being used for team testing
- path: placeId: integer
- query: gameId: string
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-team-collaboration:manage

### GET /place-version-history-api/v1/{placeId}/contributors
Endpoint used to fetch all previous contributors of a place.
- path: placeId: integer
- query: cursor?: string, pageSize?: integer
- returns: GetPlaceContributorsResponse
- auth: API key
- stability: experimental
- scopes: universe.place:read

### GET /place-version-history-api/v1/{placeId}/history
Endpoint used to get place versions, using various filters
- path: placeId: integer
- query: cursor?: string, isPublished?: boolean, hasNotes?: boolean, saveType?: integer, searchTerm?: string, contributor?: integer, startTime?: string, endTime?: string, pageSize?: integer
- returns: GetPlaceVersionHistoryResponse
- auth: API key
- stability: experimental
- scopes: universe.place:read

### POST /place-version-history-api/v1/{placeId}/version/{version}/notes
Endpoint used to modify the notes of a particular version for a place.
- path: placeId: integer, version: string
- body: application/json object
- returns: UpdatePlaceVersionNotesResponse
- auth: API key
- stability: experimental
- scopes: universe.place:write

### POST /universes/v1/user/universes/{universeId}/places
Creates a place in an experience by copying a template place.
- path: universeId: integer
- body: application/json object
- returns: CreatePlaceOperationResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.place:write

### POST /universes/v1/{universeId}/places/{placeId}/versions
Publish a Place
- path: universeId: integer, placeId: integer
- query: versionType?: string
- body: application/xml string
- returns: CreatePlaceVersionOperationResponse
- auth: API key
- stability: beta
- scopes: universe-places:write

### GET https://develop.roblox.com/v1/universes/{universeId}/places
Gets a list of places for a universe.
- path: universeId: integer
- query: isUniverseCreation?: boolean, limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Api.Develop.Models.IPlaceModel_
- auth: none listed
- stability: experimental
