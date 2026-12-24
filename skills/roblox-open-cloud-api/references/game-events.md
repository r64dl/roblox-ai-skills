# Game Events

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### DELETE /virtual-events/v3/game-events/{eventId}
Permanently delete an existing game event. Returns 204 No Content on success. Permission is enforced via an explicit pre-check: callers that can read but not edit receive 403; callers that cannot read receive 404.
- path: eventId: string
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.event:write

### GET /virtual-events/v3/game-events/{eventId}
Get a single game event by ID. Use `?fields=` to request a subset of fields; unknown field names return 400.
- path: eventId: string
- query: fields?: string, view?: string
- returns: GameEventResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.event:read

### PATCH /virtual-events/v3/game-events/{eventId}
Partially update a game event. Only fields present in the request body are changed; omitted or null fields are left unchanged. Empty body is a no-op and returns the current game event resource.
- path: eventId: string
- body: application/json object
- returns: GameEventResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.event:write

### GET /virtual-events/v3/universes/{universeId}/game-events
List game events under a universe. Use `?fields=` to trim the response payload. Response is always 200 (empty list for unknown universe).
- path: universeId: integer
- query: pageSize?: integer, pageToken?: string, reverse?: boolean, startsBefore?: string, startsAfter?: string, endsBefore?: string, endsAfter?: string, visibility?: object, fields?: string
- returns: PaginatedGameEventsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.event:read

### POST /virtual-events/v3/universes/{universeId}/game-events
Create a new game event. Returns the full resource on success.
- path: universeId: integer
- body: application/json object
- returns: GameEventResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.event:write
