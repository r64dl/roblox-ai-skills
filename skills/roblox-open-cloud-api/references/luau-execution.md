# Luau Execution

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### POST /cloud/v2/universes/{universe_id}/luau-execution-session-task-binary-inputs
Create Luau Execution Session Task Binary Input
- path: universe_id: integer
- body: application/json LuauExecutionSessionTaskBinaryInput
- returns: LuauExecutionSessionTaskBinaryInput
- auth: API key
- stability: stable
- scopes: universe.place.luau-execution-session:write

### POST /cloud/v2/universes/{universe_id}/places/{place_id}/luau-execution-session-tasks
Create Luau Execution Session Task
- path: universe_id: integer, place_id: integer
- body: application/json LuauExecutionSessionTask
- returns: LuauExecutionSessionTask
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe.place.luau-execution-session:write

### POST /cloud/v2/universes/{universe_id}/places/{place_id}/versions/{version_id}/luau-execution-session-tasks
Create Luau Execution Session Task
- path: universe_id: integer, place_id: integer, version_id: integer
- body: application/json LuauExecutionSessionTask
- returns: LuauExecutionSessionTask
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe.place.luau-execution-session:write

### GET /cloud/v2/universes/{universe_id}/places/{place_id}/versions/{version_id}/luau-execution-sessions/{luau_execution_session_id}/tasks/{task_id}
Get Luau Execution Session Task
- path: universe_id: integer, place_id: integer, version_id: integer, luau_execution_session_id: string, task_id: string
- query: view?: object
- returns: LuauExecutionSessionTask
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe.place.luau-execution-session:read, universe.place.luau-execution-session:write

### GET /cloud/v2/universes/{universe_id}/places/{place_id}/versions/{version_id}/luau-execution-sessions/{luau_execution_session_id}/tasks/{task_id}/logs
List Luau Execution Session Task Logs
- path: universe_id: integer, place_id: integer, version_id: integer, luau_execution_session_id: string, task_id: string
- query: view?: object, maxPageSize?: integer, pageToken?: string
- returns: ListLuauExecutionSessionTaskLogsResponse
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe.place.luau-execution-session:read, universe.place.luau-execution-session:write

### GET /game-runtime/v1/universes/{universeId}/places/{placeId}/game-servers
List active GameServers for a place, optionally scoped to a specific place version. Paginated: pass the previous response's `nextPageToken` back as `pageToken` until it is absent.
- path: universeId: integer, placeId: integer, placeVersion: integer
- query: pageToken?: string, maxPageSize?: integer
- returns: Dmaas.ListGameServersResponse
- auth: API key
- stability: experimental
- scopes: universe.place.luau-execution-session:read

### POST /game-runtime/v1/universes/{universeId}/places/{placeId}/game-servers
Create a new GameServer (provisions a game server instance). For `TEAM_CREATE`, no place version can be given and the create response reports `placeVersion` 0. Later gets and lists report the version server management currently reports for the server, which has been observed to stay at the version it opened with after Studio saves newer versions. The `versions/{n}` segment of the returned `path` follows it, so it differs from the create response's `versions/0`. Tasks submitted with an API key to a `TEAM_CREATE` server use the scopes on that key to authorize their calls to Roblox cloud services; see the task create endpoint for how scope forwarding works.
- path: universeId: integer, placeId: integer, placeVersion: integer
- body: application/json object
- returns: GameServerResponse
- auth: API key
- stability: experimental
- scopes: universe.place.luau-execution-session:write

### DELETE /game-runtime/v1/universes/{universeId}/places/{placeId}/game-servers/{jobId}
Stop a GameServer. For a few seconds after create, this can return 404 while the server registers; retry with backoff for up to a minute.
- path: universeId: integer, placeId: integer, placeVersion: integer, jobId: string
- returns: DeleteGameServerResponse
- auth: API key
- stability: experimental
- scopes: universe.place.luau-execution-session:write

### GET /game-runtime/v1/universes/{universeId}/places/{placeId}/game-servers/{jobId}
Get a GameServer by ID. For a few seconds after create, this can return 404 while the server registers; retry with backoff for up to a minute.
- path: universeId: integer, placeId: integer, placeVersion: integer, jobId: string
- returns: GameServerResponse
- auth: API key
- stability: experimental
- scopes: universe.place.luau-execution-session:read

### GET /game-runtime/v1/universes/{universeId}/places/{placeId}/game-servers/{jobId}/tasks
List a GameServer's tasks, optionally filtered by status (`?filter=status=="QUEUED"`, the same `==` grammar as list-clients; `?filter=status=QUEUED` is also accepted). Paginated: pass the previous response's `nextPageToken` back as `pageToken` until it is absent. Returns task metadata only (no script or output).
- path: universeId: integer, placeId: integer, jobId: string
- query: filter?: string, pageToken?: string, maxPageSize?: integer
- returns: ListGameServerTasksResponse
- auth: API key
- stability: experimental
- scopes: universe.place.luau-execution-session:read

### POST /game-runtime/v1/universes/{universeId}/places/{placeId}/game-servers/{jobId}/tasks
Submit a script task to a GameServer Authorization scope forwarding: a task submitted with an API key to a `TEAM_CREATE` server uses the scopes on that key to authorize its calls to Roblox cloud services, both calls made through `HttpService` and calls made by engine APIs that are backed by a Roblox cloud service. Engine API coverage starts with `SavePlaceAsync` (which needs the `universe:write` and `universe:publish` scopes) and will expand over time, so the calls an existing API key authorizes can grow without any change on your side. For example, if your API key also has the `universe.data-stores:write` scope, scripts run with it will be authorized to make mutating `DataStoreService` calls once coverage includes `DataStoreService`. Follow the principle of least privilege: give the API key you use here only the scopes you want forwarded to your scripts. Team Create tasks submitted with an API key need a user-owned API key. Tasks on `TEAM_TEST` servers don't forward scopes.
- path: universeId: integer, placeId: integer, jobId: string
- body: application/json object
- returns: GameServerTaskResponse
- auth: API key
- stability: experimental
- scopes: universe.place.luau-execution-session:write

### GET /game-runtime/v1/universes/{universeId}/places/{placeId}/game-servers/{jobId}/tasks/{taskId}
Get a script task by ID
- path: universeId: integer, placeId: integer, jobId: string, taskId: string
- query: includeScript?: boolean
- returns: GameServerTaskResponse
- auth: API key
- stability: experimental
- scopes: universe.place.luau-execution-session:read

### GET /game-runtime/v1/universes/{universeId}/places/{placeId}/game-servers/{jobId}/tasks/{taskId}/logs
Get logs for a script task
- path: universeId: integer, placeId: integer, jobId: string, taskId: string
- returns: GameServerTaskLogsResponse
- auth: API key
- stability: experimental
- scopes: universe.place.luau-execution-session:read

### GET /game-runtime/v1/universes/{universeId}/places/{placeId}/versions/{placeVersion}/game-servers
List active GameServers for a place, optionally scoped to a specific place version. Paginated: pass the previous response's `nextPageToken` back as `pageToken` until it is absent.
- path: universeId: integer, placeId: integer, placeVersion: integer
- query: pageToken?: string, maxPageSize?: integer
- returns: Dmaas.ListGameServersResponse
- auth: API key
- stability: experimental
- scopes: universe.place.luau-execution-session:read

### POST /game-runtime/v1/universes/{universeId}/places/{placeId}/versions/{placeVersion}/game-servers
Create a new GameServer (provisions a game server instance). For `TEAM_CREATE`, no place version can be given and the create response reports `placeVersion` 0. Later gets and lists report the version server management currently reports for the server, which has been observed to stay at the version it opened with after Studio saves newer versions. The `versions/{n}` segment of the returned `path` follows it, so it differs from the create response's `versions/0`. Tasks submitted with an API key to a `TEAM_CREATE` server use the scopes on that key to authorize their calls to Roblox cloud services; see the task create endpoint for how scope forwarding works.
- path: universeId: integer, placeId: integer, placeVersion: integer
- body: application/json object
- returns: GameServerResponse
- auth: API key
- stability: experimental
- scopes: universe.place.luau-execution-session:write

### DELETE /game-runtime/v1/universes/{universeId}/places/{placeId}/versions/{placeVersion}/game-servers/{jobId}
Stop a GameServer. For a few seconds after create, this can return 404 while the server registers; retry with backoff for up to a minute.
- path: universeId: integer, placeId: integer, placeVersion: integer, jobId: string
- returns: DeleteGameServerResponse
- auth: API key
- stability: experimental
- scopes: universe.place.luau-execution-session:write

### GET /game-runtime/v1/universes/{universeId}/places/{placeId}/versions/{placeVersion}/game-servers/{jobId}
Get a GameServer by ID. For a few seconds after create, this can return 404 while the server registers; retry with backoff for up to a minute.
- path: universeId: integer, placeId: integer, placeVersion: integer, jobId: string
- returns: GameServerResponse
- auth: API key
- stability: experimental
- scopes: universe.place.luau-execution-session:read
