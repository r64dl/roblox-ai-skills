# Configs

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}
Gets published config values without metadata.
- path: universeId: string, repository: object
- returns: ConfigRepositoryValues
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:read

### DELETE /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft
Resets (deletes) the current draft.
- path: universeId: string, repository: object
- body: application/json object
- returns: DraftHashResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:write

### GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft
Gets the current draft.
- path: universeId: string, repository: object
- returns: ConfigRepositoryDraft
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:read

### PATCH /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft
Partially updates the draft.
- path: universeId: string, repository: object
- body: application/json object
- returns: DraftHashResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:write

### PUT /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/draft:overwrite
Overwrites the entire draft with the request payload.
- path: universeId: string, repository: object
- body: application/json object
- returns: DraftHashResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:write

### GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/full
Gets full config with metadata.
- path: universeId: string, repository: object
- returns: ConfigRepositoryFull
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:read

### POST /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/publish
Publishes draft changes.
- path: universeId: string, repository: object
- body: application/json object
- returns: PublishDraftResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:write

### GET /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/revisions
Lists revision history.
- path: universeId: string, repository: object
- query: startTime?: string, endTime?: string, MaxPageSize?: integer, Skip?: integer, SearchKey?: string, SortOrder?: string, SortKey?: string
- returns: ListRevisionsResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:read

### POST /creator-configs-public-api/v1/configs/universes/{universeId}/repositories/{repository}/revisions/{revisionId}/restore
Stages a revert to a previous revision.
- path: universeId: string, repository: object, revisionId: string
- returns: DraftHashResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:write
