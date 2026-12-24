# Team Create

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /legacy-develop/v1/universes/multiget/teamcreate
Gets TeamCreate settings for multiple universes specified by Ids
- query: ids: integer[]
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.UniverseTeamCreateSettingsModel_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-team-collaboration:manage

### GET /legacy-develop/v1/universes/{universeId}/teamcreate
Gets TeamCreate settings for an Roblox.Platform.Universes.IUniverse.
- path: universeId: integer
- returns: Roblox.Api.Develop.Models.Response.TeamCreateSettingsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-team-collaboration:manage

### PATCH /legacy-develop/v1/universes/{universeId}/teamcreate
Edit team create settings for a universe.
- path: universeId: integer
- body: application/json Roblox.Api.Develop.Models.UpdateTeamCreateSettingsRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-team-collaboration:manage

### DELETE /legacy-develop/v1/universes/{universeId}/teamcreate/memberships
Removes a user from a TeamCreate permissions list.
- path: universeId: integer
- body: application/json Roblox.Api.Develop.Models.TeamCreateMembershipRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-team-collaboration:manage

### POST /place-annotations-service/v1/channel-preference
Creates or updates the authenticated user's notification preference for an annotation thread.
- body: application/json object
- returns: ChannelPreferenceResponse
- auth: API key
- stability: experimental
- scopes: universe.place:write

### POST /place-annotations-service/v1/get-channel-preference
Gets the authenticated user's notification preference for an annotation thread.
- query: channelId?: string, placeId?: integer, userId?: integer
- returns: ChannelPreferenceResponse
- auth: API key
- stability: experimental
- scopes: universe.place:read

### POST /place-annotations-service/v1/get-place-preference
Gets the authenticated user's annotation notification preference for a place.
- query: placeId?: integer, userId?: integer
- returns: PlacePreferenceResponse
- auth: API key
- stability: experimental
- scopes: universe.place:read

### POST /place-annotations-service/v1/place-preference
Creates or updates the authenticated user's annotation notification preference for a place.
- body: application/json object
- returns: PlacePreferenceResponse
- auth: API key
- stability: experimental
- scopes: universe.place:write

### GET /teamcreate/v1/MultiGetUniversesActiveSessionMembers
Invokes Roblox.TeamCreatePresence.Service.MultiGetUniversesActiveSessionMembersOperation operation.
- query: ids?: integer[], maxUsers?: integer
- auth: API key
- stability: experimental
- scopes: universe.team-create:read
