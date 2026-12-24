# Thumbnail Personalization

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /content-quality-api/v1/universes/{universeId}/quality-status
- path: universeId: integer
- query: useCase: object
- returns: UniverseQualityStatusResponse
- auth: API key
- stability: experimental
- scopes: universe.content-quality:read

### GET /content-quality-api/v1/universes/{universeId}/thumbnails
- path: universeId: integer
- query: assetIds?: string, useCase?: object
- returns: ThumbnailSignalsResponse
- auth: API key
- stability: experimental
- scopes: universe.content-quality:read

### GET /thumbnail-personalization-api/v1/universes/{universeId}/personalization
Gets a page of thumbnail personalization configurations for a universe.
- path: universeId: integer
- query: status: object, limit?: integer, cursor?: string
- returns: FindPersonalizedConfigsResponse
- auth: API key
- stability: experimental
- scopes: universe.thumbnail:read

### POST /thumbnail-personalization-api/v1/universes/{universeId}/personalization/create
Creates a new active thumbnail personalization configuration for a universe. This deactivates the current active configuration, and the new configuration starts its own statistics.
- path: universeId: integer
- body: application/json object
- returns: string
- auth: API key
- stability: experimental
- scopes: universe.thumbnail:write

### POST /thumbnail-personalization-api/v1/universes/{universeId}/personalization/update
Replaces the homepage thumbnails in an active personalization configuration without changing its identifier or existing statistics.
- path: universeId: integer
- body: application/json object
- returns: string
- auth: API key
- stability: experimental
- scopes: universe.thumbnail:write

### DELETE /thumbnail-personalization-api/v1/universes/{universeId}/thumbnails
Deletes homepage thumbnails from a universe.
- path: universeId: integer
- query: homepageThumbnailIds: string[]
- returns: object
- auth: API key
- stability: experimental
- scopes: universe.thumbnail:write

### GET /thumbnail-personalization-api/v1/universes/{universeId}/thumbnails
Gets a page of homepage thumbnails for a universe.
- path: universeId: integer
- query: limit?: integer, nextCursor?: string
- returns: FindThumbnailsResponse
- auth: API key
- stability: experimental
- scopes: universe.thumbnail:read

### POST /thumbnail-personalization-api/v1/universes/{universeId}/thumbnails/uploads
Uploads one or more images to create homepage thumbnails for a universe.
- path: universeId: integer
- body: multipart/form-data { files: string[] }
- returns: UploadThumbnailsResponse
- auth: API key
- stability: experimental
- scopes: universe.thumbnail:write

### GET /thumbnail-personalization-api/v1/universes/{universeId}/thumbnails/uploads/status
Gets the processing status of homepage thumbnail upload operations.
- path: universeId: integer
- query: operationIds: string[]
- returns: UploadThumbnailsStatusResponse
- auth: API key
- stability: experimental
- scopes: universe.thumbnail:read
