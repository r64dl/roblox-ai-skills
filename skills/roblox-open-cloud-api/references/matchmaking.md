# Matchmaking

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /matchmaking-api/v1/client-status
Get the client-status
- body: application/json ClientStatusGetRequest
- auth: none listed
- stability: beta

### POST /matchmaking-api/v1/client-status
Set the client-status
- body: application/json ClientStatusSetRequest
- auth: none listed
- stability: beta

### POST /matchmaking-api/v1/game-instances/shutdown
Shutdown game instances.
- body: application/json ShutdownGameInstancesRequest
- returns: ShutdownGameInstancesResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe:write

### POST /matchmaking-api/v1/matchmaking/player-attribute
Create a PlayerAttributeDefinition.
- body: application/json CreateMatchmakingPlayerAttributeDefinitionRequest
- returns: CreateMatchmakingPlayerAttributeDefinitionResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### DELETE /matchmaking-api/v1/matchmaking/player-attribute/{attributeId}
Delete the PlayerAttributeDefinition specified by attributeId.
- path: attributeId: string
- returns: DeleteMatchmakingPlayerAttributeDefinitionResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### PATCH /matchmaking-api/v1/matchmaking/player-attribute/{attributeId}
Update the PlayerAttributeDefinition specified by attributeId.
- path: attributeId: string
- body: application/json UpdateMatchmakingPlayerAttributeDefinitionRequest
- returns: UpdateMatchmakingPlayerAttributeDefinitionResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### GET /matchmaking-api/v1/matchmaking/player-attributes/{universeId}
List all PlayerAttributeDefinitions of a universe.
- path: universeId: integer
- returns: ListMatchmakingPlayerAttributeDefinitionsResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:read

### POST /matchmaking-api/v1/matchmaking/scoring-configuration
Creates a matchmaking scoring configuration.
- body: application/json CreateMatchmakingScoringConfigurationRequest
- returns: CreateMatchmakingScoringConfigurationResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### GET /matchmaking-api/v1/matchmaking/scoring-configuration/default-weights
Gets the default weights for matchmaking scoring signals.
- returns: GetMatchmakingScoringDefaultWeightsResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:read

### GET /matchmaking-api/v1/matchmaking/scoring-configuration/generate-mock-servers
Generates mock servers with random matchmaking signal values.
- query: count?: integer, capacity?: integer, playerAge?: integer, playerPlayHistory?: number, isPlayerVoiceChatEnabled?: boolean
- returns: GenerateMockServerSignalValuesResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:read

### POST /matchmaking-api/v1/matchmaking/scoring-configuration/place
Sets a matchmaking scoring configuration for a place.
- body: application/json SetPlaceMatchmakingScoringConfigurationRequest
- returns: SetMatchmakingScoringConfigurationResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### DELETE /matchmaking-api/v1/matchmaking/scoring-configuration/place/{placeId}
Removes the matchmaking scoring configuration for a place.
- path: placeId: integer
- returns: RemovePlaceMatchmakingScoringConfigurationResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### DELETE /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}
Deletes a matchmaking scoring configuration.
- path: scoringConfigurationId: string
- returns: DeleteMatchmakingScoringConfigurationResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### GET /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}
Updates a matchmaking scoring configuration.
- path: scoringConfigurationId: string
- returns: GetMatchmakingScoringConfigurationResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:read

### PATCH /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}
Updates a matchmaking scoring configuration.
- path: scoringConfigurationId: string
- body: application/json UpdateMatchmakingScoringConfigurationRequest
- returns: UpdateMatchmakingScoringConfigurationResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### POST /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}/signals
Creates a matchmaking scoring configuration signal.
- path: scoringConfigurationId: string
- body: application/json CreateCustomMatchmakingSignalRequest
- returns: CreateCustomMatchmakingSignalResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### DELETE /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}/signals/{signalName}
Deletes a matchmaking scoring configuration custom signal.
- path: scoringConfigurationId: string, signalName: string
- returns: DeleteCustomMatchmakingSignalResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### PATCH /matchmaking-api/v1/matchmaking/scoring-configuration/{scoringConfigurationId}/signals/{signalName}
Updates a matchmaking scoring configuration signal.
- path: scoringConfigurationId: string, signalName: string
- body: application/json UpdateCustomMatchmakingSignalRequest
- returns: UpdateCustomMatchmakingSignalResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### GET /matchmaking-api/v1/matchmaking/scoring-configurations/{universeId}
List all matchmaking scoring configurations for a universe.
- path: universeId: integer
- returns: ListMatchmakingScoringConfigurationsResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:read

### GET /matchmaking-api/v1/matchmaking/scoring-configurations/{universeId}/places
List all places with a matchmaking scoring configuration for a universe.
- path: universeId: integer
- returns: ListPlaceMatchmakingScoringConfigurationsResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:read

### POST /matchmaking-api/v1/matchmaking/server-attribute
Create a ServerAttributeDefinition.
- body: application/json CreateMatchmakingServerAttributeDefinitionRequest
- returns: CreateMatchmakingServerAttributeDefinitionResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### DELETE /matchmaking-api/v1/matchmaking/server-attribute/{attributeId}
Delete the ServerAttributeDefinition specified by attributeId.
- path: attributeId: string
- returns: DeleteMatchmakingServerAttributeDefinitionResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### PATCH /matchmaking-api/v1/matchmaking/server-attribute/{attributeId}
Update the ServerAttributeDefinition specified by attributeId.
- path: attributeId: string
- body: application/json UpdateMatchmakingServerAttributeDefinitionRequest
- returns: UpdateMatchmakingServerAttributeDefinitionResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:write

### GET /matchmaking-api/v1/matchmaking/server-attributes/{universeId}
List all ServerAttributeDefinitions of a universe.
- path: universeId: integer
- returns: ListMatchmakingServerAttributeDefinitionsResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:read

### GET /matchmaking-api/v1/matchmaking/universe/{universeId}/feature-flags
Gets feature flags for a customized matchmaking for a given universe.
- path: universeId: integer
- returns: GetMatchmakingCustomizationFeatureFlagsResponse
- auth: API key
- stability: beta
- scopes: universe.matchmaking-configuration:read
