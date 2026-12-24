# Friends

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET https://friends.roblox.com/v1/my/friends/count
Get the number of friends a user has
- returns: Roblox.Friends.Api.FriendsCountResponse
- auth: API key
- stability: experimental
- scopes: friend:read

### GET https://friends.roblox.com/v1/my/friends/requests
Get all users that friend requests with targetUserId using exclusive start paging
- query: limit?: integer, cursor?: string, sessionId?: string, friendRequestSort?: integer, uprankUnseen?: boolean
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Friends.Api.FriendRequestResponse_
- auth: API key
- stability: experimental
- scopes: friend:read

### GET https://friends.roblox.com/v1/my/friends/{userId}/status
Gets friend status of a specified user against the requesting user.
- path: userId: integer
- returns: Roblox.Friends.Api.FriendStatusResponseV2
- auth: API key
- stability: experimental
- scopes: friend:read

### GET https://friends.roblox.com/v1/user/friend-requests/count
Return the number of pending friend requests.
- returns: Roblox.Friends.Api.PendingFriendRequestCountModel
- auth: API key
- stability: experimental
- scopes: friend:read

### GET https://friends.roblox.com/v1/users/{userId}/friends/find
Get a paginated list of all friends for the specified user.
- path: userId: integer
- query: userSort?: integer, cursor?: string, limit?: integer, findFriendsType?: integer
- returns: Roblox.Paging.CursoredPagedResult_Roblox.Friends.Api.Models.Response.FriendResponse_
- auth: API key
- stability: experimental
- scopes: friend:read

### GET https://friends.roblox.com/v1/users/{userId}/friends/recommendations
Get Friend Recommendations for a user, based on the recommendation source they're in an experiment for
- path: userId: integer
- query: source?: string, includeProfileFrame?: boolean
- returns: Roblox.Friends.Api.FriendRecommendationResponse
- auth: API key
- stability: experimental
- scopes: friend:read

### GET https://friends.roblox.com/v1/users/{userId}/friends/search
Search for friends by name using a text query.
- path: userId: integer
- query: query?: string, cursor?: string, limit?: integer
- returns: Roblox.Paging.CursoredPagedResult_Roblox.Friends.Api.Models.Response.FriendResponse_
- auth: API key
- stability: experimental
- scopes: friend:read

### GET https://friends.roblox.com/v1/users/{userId}/friends/statuses
Gets a list of friend statuses of specified users against the specified user.
- path: userId: integer
- query: userIds: integer[]
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Friends.Api.FriendStatusResponse_
- auth: API key
- stability: experimental
- scopes: friend:read
