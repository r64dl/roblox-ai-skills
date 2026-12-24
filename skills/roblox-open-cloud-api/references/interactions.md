# Interactions

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /legacy-followings/v1/users/{userId}/universes
Gets all the followings between a user with userId and universes
- path: userId: integer
- returns: Roblox.Followings.Api.Models.UserFollowingUniverseResponse[]
- auth: API key, OAuth 2.0
- scopes: legacy-universe.following:read

### DELETE /legacy-followings/v1/users/{userId}/universes/{universeId}
Deletes the following between a user with userId and universe with universeId
- path: userId: integer, universeId: integer
- returns: Roblox.Followings.Api.Models.UserFollowingUniverseResponse
- auth: API key, OAuth 2.0
- scopes: legacy-universe.following:write

### POST /legacy-followings/v1/users/{userId}/universes/{universeId}
Creates the following between a user with userId and universe with universeId
- path: userId: integer, universeId: integer
- returns: Roblox.Followings.Api.Models.UserFollowingUniverseResponse
- auth: API key, OAuth 2.0
- scopes: legacy-universe.following:write

### GET /legacy-followings/v1/users/{userId}/universes/{universeId}/status
Gets the status of a following relationship between a user and a universe.
- path: userId: integer, universeId: integer
- returns: Roblox.Followings.Api.Models.UserFollowingUniverseStatusResponse
- auth: API key, OAuth 2.0
- scopes: legacy-universe.following:read

### GET /legacy-followings/v2/users/{userId}/universes
Gets all universes followed by a user.
- path: userId: integer
- returns: Roblox.Followings.Api.Models.FollowsByTypeResponse
- auth: API key, OAuth 2.0
- scopes: legacy-universe.following:read

### POST /notifications/v1/experience-notifications/unfollow
Unfollows an experience for the authenticated user.
- body: application/json object
- auth: API key
- stability: experimental
- scopes: universe.following:write

### GET /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}
Returns channel information for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.
- path: assetId: integer
- returns: GetChannelInformationResponse
- auth: API key
- stability: experimental
- scopes: feedback:read

### GET /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}/reviews
Returns reviews for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.
- path: assetId: integer
- query: limit?: integer, cursor?: string, startTime?: string, endTime?: string, categoryType?: object, hasComment?: boolean
- returns: ExperienceReviewListResponse
- auth: API key
- stability: experimental
- scopes: feedback:read

### POST /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}/reviews
Submit review controller for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.
- path: assetId: integer
- body: application/json object
- auth: API key
- stability: experimental
- scopes: feedback:write

### GET /player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{assetId}/reviews/export
Returns a csv file player to creator feedback.
- path: assetId: integer
- query: limit?: integer, cursor?: string, startTime?: string, endTime?: string, categoryType?: object, hasComment?: boolean, deviceType?: string[], operatingSystemType?: string[]
- returns: string
- auth: API key
- stability: experimental
- scopes: feedback:read

### POST /player-generated-reviews-service/v1/channels/experience-discovery-page/reviews/{reviewId}/report
Creates new report for specified review for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.
- path: reviewId: string
- body: application/json object
- auth: API key
- stability: experimental
- scopes: feedback:write

### POST https://friends.roblox.com/v1/user/following-exists
Returns whether or not the current user is following each userId in a list of userIds
- body: application/json Roblox.Friends.Api.FollowingExistsRequestModel
- returns: Roblox.Friends.Api.Models.Response.FollowingExistsResponseModel
- auth: API key
- stability: experimental
- scopes: following:read

### GET https://friends.roblox.com/v1/users/{targetUserId}/followers/count
Get the number of following a user has
- path: targetUserId: integer
- returns: Roblox.Friends.Api.FollowCountResponse
- auth: API key
- stability: experimental
- scopes: following:read
