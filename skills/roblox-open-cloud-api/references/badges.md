# Badges

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### PATCH /legacy-badges/v1/badges/{badgeId}
Updates badge configuration.
- path: badgeId: integer
- body: application/json Roblox.Badges.Api.UpdateBadgeRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe.badge:write, legacy-universe.badge:manage-and-spend-robux

### POST /legacy-badges/v1/universes/{universeId}/badges
Creates a new badge.
- path: universeId: integer
- body: multipart/form-data { name?: string, description?: string, paymentSourceType?: integer, files?: string, expectedCost?: integer, isActive?: boolean, idempotencyKey?: string }
- returns: Roblox.Web.Responses.Badges.BadgeResponseV2
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe.badge:manage-and-spend-robux

### PATCH /legacy-game-internationalization/v1/badges/{badgeId}/description/language-codes/{languageCode}
Update localized description of a badge
- path: badgeId: integer, languageCode: string
- body: application/json Roblox.GameInternationalization.Api.UpdateBadgeDescriptionRequest
- returns: Roblox.GameInternationalization.Api.UpdateBadgeDescriptionResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-badge:manage

### GET /legacy-game-internationalization/v1/badges/{badgeId}/icons
Get all icons for a badge
- path: badgeId: integer
- query: width?: integer, height?: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetBadgeIconResponse_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-badge:manage

### DELETE /legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode}
Delete a localized icon from a badge
- path: badgeId: integer, languageCode: string
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-badge:manage

### POST /legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode}
Update a badge's localized icon
- path: badgeId: integer, languageCode: string
- body: multipart/form-data { Files?: string }
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-badge:manage

### GET /legacy-game-internationalization/v1/badges/{badgeId}/name-description
Get all names and descriptions of a badge
- path: badgeId: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.NameDescription_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-badge:manage

### DELETE /legacy-game-internationalization/v1/badges/{badgeId}/name-description/language-codes/{languageCode}
Delete localized name and description of a badge
- path: badgeId: integer, languageCode: string
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-badge:manage

### PATCH /legacy-game-internationalization/v1/badges/{badgeId}/name-description/language-codes/{languageCode}
Update localized name and description of a badge
- path: badgeId: integer, languageCode: string
- body: application/json Roblox.GameInternationalization.Api.UpdateBadgeNameDescriptionRequest
- returns: Roblox.GameInternationalization.Api.UpdateBadgeNameDescriptionResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-badge:manage

### PATCH /legacy-game-internationalization/v1/badges/{badgeId}/name/language-codes/{languageCode}
Update localized name of a badge
- path: badgeId: integer, languageCode: string
- body: application/json Roblox.GameInternationalization.Api.UpdateBadgeNameRequest
- returns: Roblox.GameInternationalization.Api.UpdateBadgeNameResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-badge:manage

### GET https://thumbnails.roblox.com/v1/badges/icons
Thumbnails badge icons.
- query: badgeIds: integer[], size?: string, format?: string, isCircular?: boolean
- auth: none listed
- stability: stable

### GET https://badges.roblox.com/v1/badges/metadata
Gets metadata about the badges system.
- returns: Roblox.Badges.Api.BadgeMetadataResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: badge:read

### GET https://badges.roblox.com/v1/badges/{badgeId}
Gets badge information by the badge Id.
- path: badgeId: integer
- returns: Roblox.Badges.Api.BadgeResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: badge:read

### GET https://badges.roblox.com/v1/universes/{universeId}/badges
Gets badges by their awarding game.
- path: universeId: integer
- query: sortBy?: string, limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Badges.Api.BadgeResponse_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: badge:read

### PATCH https://badges.roblox.com/v1/universes/{universeId}/badges
Updates the order of a set of badges.
- path: universeId: integer
- body: application/json Roblox.Badges.Api.UpdateBadgesOrderRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: badge:write

### GET https://badges.roblox.com/v1/universes/{universeId}/badges/is-authorized-to-reorder
Returns whether the requesting user is authorized to reorder badges for the given universe.
- path: universeId: integer
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: badge:read

### GET https://badges.roblox.com/v1/universes/{universeId}/free-badges-quota
Gets the number of free badges left for the current UTC day by their awarding game.
- path: universeId: integer
- returns: integer
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: badge:read

### DELETE https://badges.roblox.com/v1/user/badges/{badgeId}
Removes a badge from the authenticated user.
- path: badgeId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: badge:delete

### GET https://badges.roblox.com/v1/users/{userId}/badges
Gets a list of badges a user has been awarded.
- path: userId: integer
- query: limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Badges.Api.GetBadgesByUserResponse_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: badge:read
