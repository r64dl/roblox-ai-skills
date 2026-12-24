# Observability

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /gameserver-datamodel-dumps/v1/crash-dumps
List crash dumps
- query: universe_id: integer, place_id?: integer, start_time?: string, end_time?: string, offset?: integer, limit?: integer
- returns: internal_controller_http_controller.ListCrashDumpsResponse
- auth: API key
- stability: experimental
- scopes: universe.crash-dump:read

### GET /gameserver-datamodel-dumps/v1/crash-dumps/{dump_id}
Get a specific crash dump
- path: dump_id: string
- returns: gin.H
- auth: API key
- stability: experimental
- scopes: universe.crash-dump:read

### GET /server-management/v1/universes/{universeId}/places/{placeId}/game-servers/{jobId}/client-sessions/{sessionId}/logs
Lists client log entries emitted during a play session on a game server.
- path: universeId: integer, placeId: integer, jobId: string, sessionId: string
- query: MaxPageSize?: integer, PageToken?: string, OrderBy?: string, Filter?: string
- returns: ListClientLogsResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe:read

### GET /server-management/v1/universes/{universeId}/places/{placeId}/game-servers:filter-options
Gets available filter options for game servers.
- path: universeId: integer, placeId: integer
- query: Filter?: object
- returns: FilterOptionsResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:read

### GET /server-management/v1/universes/{universeId}/places/{placeId}/versions/{versionNumber}/game-servers
Lists game servers for a specific place version.
- path: universeId: integer, placeId: integer, versionNumber: string
- query: MaxPageSize?: integer, PageToken?: string, OrderBy?: string, Filter?: string
- returns: ListGameServersResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:read

### GET /server-management/v1/universes/{universeId}/places/{placeId}/versions/{versionNumber}/game-servers/{jobId}/logs
Lists game server logs for a specific server job id
- path: universeId: integer, placeId: integer, versionNumber: string, jobId: string
- query: MaxPageSize?: integer, PageToken?: string, OrderBy?: string, Filter?: string
- returns: ListGameServerLogsResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe:read

### GET /server-management/v1/universes/{universeId}/restarts
List restart statuses for a universe.
- path: universeId: integer
- returns: ListRestartStatusesResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:read

### POST /server-management/v1/universes/{universeId}/restarts
Launch a game server restart for a universe.
- path: universeId: integer
- body: application/json object
- returns: LaunchRestartResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:write

### GET /server-management/v1/universes/{universeId}/restarts:forecast
Forecast the impact of restarting game servers for a universe.
- path: universeId: integer
- returns: ForecastRestartResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe:read

### GET /universe-session-metadata-service/v1/universes/{universeId}/places
Returns the places of a universe that have play sessions, each with the versions that were played.
- path: universeId: integer
- returns: GetSessionPlacesWithVersionsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:read

### POST /universe-session-metadata-service/v1/universes/{universeId}/play-sessions/query
Returns the play sessions of a universe that match the supplied filters, most recently started first.
- path: universeId: integer
- body: application/json object
- returns: PlaySessionQueryResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:read
