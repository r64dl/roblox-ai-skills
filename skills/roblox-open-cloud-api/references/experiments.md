# Experiments

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments
Lists experiments for a universe.
- path: universeId: integer
- query: maxPageSize?: integer, skip?: integer, searchKey?: string, stateFilters?: ExperimentState[], sortOrder?: object, sortKey?: object, productTypeFilter?: object
- returns: ListExperimentsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:read

### POST /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments
Creates a new experiment for a universe.
- path: universeId: integer
- body: application/json object
- returns: CreateExperimentResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:write

### DELETE /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId}
Discards an experiment.
- path: universeId: integer, experimentId: string
- returns: DiscardExperimentResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:write

### GET /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId}
Gets an experiment by ID.
- path: universeId: integer, experimentId: string
- returns: GetExperimentResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:read

### PATCH /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId}
Updates an existing experiment.
- path: universeId: integer, experimentId: string
- body: application/json object
- returns: UpdateExperimentResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:write

### GET /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId}/stats
Gets diagnostic stats for an experiment.
- path: universeId: integer, experimentId: string
- returns: GetExperimentStatsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:read

### POST /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId}:complete
Completes an experiment by stopping it and rolling out the requested variant.
- path: universeId: integer, experimentId: string
- body: application/json object
- returns: CompleteExperimentResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:write

### POST /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId}:schedule
Schedules an experiment to start at a future UTC time.
- path: universeId: integer, experimentId: string
- body: application/json object
- returns: ScheduleExperimentResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:write

### POST /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments/{experimentId}:start
Starts an experiment immediately.
- path: universeId: integer, experimentId: string
- returns: StartExperimentResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:write

### POST /creator-configs-public-api/v1/experimentation/universes/{universeId}/experiments:calculateMde
Calculates the Minimum Detectable Effect (MDE) for a prospective experiment.
- path: universeId: integer
- body: application/json object
- returns: CalculateExperimentMdeResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:read

### GET /creator-configs-public-api/v1/experimentation/universes/{universeId}/operations/{operationId}
Gets the status of an experiment async operation.
- path: universeId: integer, operationId: string
- returns: GetExperimentOperationStatusResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe:read

### GET /price-experimentation-api/v2/universes/{universeId}/experiments/{experimentId}/product-details
Returns fully hydrated product details for an experiment, resolving legacy target IDs to actual product identifiers and enriching with metadata.
- path: universeId: integer, experimentId: string
- query: pageSize?: integer, pageToken?: string
- returns: ListExperimentProductDetailsResponse
- auth: API key
- stability: experimental
- scopes: universe.managed-pricing:read

### GET /price-experimentation-api/v2/universes/{universeId}/experiments/{experimentId}/summary
Returns a result summary for an experiment.
- path: universeId: integer, experimentId: string
- returns: GetExperimentSummaryResponse
- auth: API key
- stability: experimental
- scopes: universe.managed-pricing:read

### POST /price-experimentation-api/v2/universes/{universeId}/product-transaction-volumes:batchGet
Returns 30-day transaction volumes for a batch of products in a universe.
- path: universeId: integer
- body: application/json object
- returns: BatchGetProductTransactionVolumesResponse
- auth: API key
- stability: experimental
- scopes: universe.managed-pricing:read
