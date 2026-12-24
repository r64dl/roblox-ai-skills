# Studio

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### POST /event-subscription/v1/subscribe
subscribe user/client to a list of specific events (request size limited)
- body: application/json object
- returns: SubscribeResponse
- auth: API key
- stability: experimental
- scopes: studio:write

### POST /event-subscription/v1/unsubscribe
unsubscribe user/client from a list of specific events (request size limited)
- body: application/json object
- auth: API key
- stability: experimental
- scopes: studio:write

### POST /event-subscription/v1/unsubscribe-client
unsubscribe a client from all events to which it is subscribed associated with the requesting user
- body: application/json object
- auth: API key
- stability: experimental
- scopes: studio:write

### POST /event-subscription/v1/unsubscribe-user
unsubscribe a user from all events to which they are subscribed
- auth: API key
- stability: experimental
- scopes: studio:write

### DELETE /studio-user-data-api/beta-feature
Deletes multiple beta features by their names
- body: application/json object
- auth: API key
- stability: experimental
- scopes: studio.beta-feature:write

### GET /studio-user-data-api/beta-feature
Lists all of the beta features from the DB for the user
- query: cursor?: string, pageSize?: integer
- returns: ListAllBetaFeaturesResponse
- auth: API key
- stability: experimental
- scopes: studio.beta-feature:read

### PATCH /studio-user-data-api/beta-feature
Updates beta features with partial updates
- body: application/json UpdateBetaFeatureRequest[]
- auth: API key
- stability: experimental
- scopes: studio.beta-feature:write

### POST /studio-user-data-api/beta-feature
Adds beta feature to database.
- body: application/json object
- auth: API key
- stability: experimental
- scopes: studio.beta-feature:write

### GET /studio-user-data-api/beta-feature-metadata
Gets the BetaFeature metadata from the database.
- returns: BetaFeatureMetadataDto
- auth: API key
- stability: experimental
- scopes: studio.beta-feature:read

### PATCH /studio-user-data-api/beta-feature-metadata
Adds BetaFeature Metadata to database.
- body: application/json object
- auth: API key
- stability: experimental
- scopes: studio.beta-feature:write

### POST /studio-user-data-api/beta-feature/initialize
Removes a specific plugin metadata
- body: application/json CreateBetaFeatureRequest[]
- auth: API key
- stability: experimental
- scopes: studio.beta-feature:write

### DELETE /studio-user-data-api/plugin-metadata
Clears all user plugin metadata
- auth: API key
- stability: experimental
- scopes: studio.plugin:write

### GET /studio-user-data-api/plugin-metadata
List all the plugin metadata from the database.
- query: cursor?: string, pageSize?: integer
- returns: ListAllPluginMetadataResponse
- auth: API key
- stability: experimental
- scopes: studio.plugin:read

### PATCH /studio-user-data-api/plugin-metadata
Updates a plugin metadata with a partial update
- body: application/json object
- auth: API key
- stability: experimental
- scopes: studio.plugin:write

### POST /studio-user-data-api/plugin-metadata
Adds plugin metadata to database.
- body: application/json object
- auth: API key
- stability: experimental
- scopes: studio.plugin:write

### PATCH /studio-user-data-api/plugin-metadata/batch
Batch add or update plugin metadata to database.
- body: application/json CreatePluginMetadataRequest[]
- auth: API key
- stability: experimental
- scopes: studio.plugin:write

### DELETE /studio-user-data-api/plugin-metadata/{pluginAssetId}
Removes a specific plugin metadata
- path: pluginAssetId: integer
- auth: API key
- stability: experimental
- scopes: studio.plugin:write

### GET /studio-user-settings/plugin-permissions
Get all plugin permissions for a user and a specified plugin permission type. If permissionType is not specified, the default permission type returned will be ScriptInjection for backwards compatability.
- query: permissionType?: string, exclusiveStartId?: integer, pageSize?: integer
- returns: PluginPermissionResponseCollection[]
- auth: API key
- stability: experimental
- scopes: studio.plugin-permission:read

### GET /studio-user-settings/plugin-permissions/types
Get plugin permissions for a user and plugin. If permissionType is not specified, retrieve all plugin permission types for the plugin. Otherwise, only retrieve plugin permissions for the plugin and the specified plugin permission type.
- query: permissionType?: string
- returns: PluginPermissionResponse[]
- auth: API key
- stability: experimental
- scopes: studio.plugin-permission:read

### GET /studio-user-settings/plugin-permissions/v2/plugins
Get all plugin permissions for a user and a specified plugin permission type. If permissionType is not specified, the default permission type returned will be ScriptInjection for backwards compatability.
- query: permissionType?: string, cursor?: string, pageSize?: integer
- returns: PluginPermissionResponseCollectionPaginatedResponse
- auth: API key
- stability: experimental
- scopes: studio.plugin-permission:read

### GET /studio-user-settings/plugin-permissions/{pluginId}
Get plugin permissions for a user and plugin. If permissionType is not specified, retrieve all plugin permission types for the plugin. Otherwise, only retrieve plugin permissions for the plugin and the specified plugin permission type.
- path: pluginId: integer
- query: permissionType?: string
- returns: PluginPermissionResponse[]
- auth: API key
- stability: experimental
- scopes: studio.plugin-permission:read

### POST /studio-user-settings/plugin-permissions/{pluginId}
Creates or updates plugin permissions for a user and plugin.
- path: pluginId: integer
- body: application/json ?
- auth: API key
- stability: experimental
- scopes: studio.plugin-permission:write

### GET /studio-user-settings/v1/user/studiodata/{clientKey}
Get studio user data for a user and the clientKey.
- path: clientKey: string
- auth: API key
- stability: experimental
- scopes: user.settings:read

### PATCH /studio-user-settings/v1/user/studiodata/{clientKey}
Creates or updates studio user data for a user and the clientKey.
- path: clientKey: string
- body: application/json ?
- auth: API key
- stability: experimental
- scopes: user.settings:write
