# Research

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### POST /research-api/v1/research/query
Submit a researcher query
- body: application/json internal_controller_http_controller.SubmitQueryRequest
- returns: internal_controller_http_controller.SubmitQueryResponse
- auth: API key
- stability: experimental
- scopes: research:query

### GET /research-api/v1/research/query/{job_id}
Get a researcher query's status
- path: job_id: string
- returns: internal_controller_http_controller.QueryStatusResponse
- auth: API key
- stability: experimental
- scopes: research:query

### GET /research-api/v1/research/query/{job_id}/result
Get a researcher query's result
- path: job_id: string
- returns: internal_controller_http_controller.QueryResultResponse
- auth: API key
- stability: experimental
- scopes: research:query

### GET /research-api/v1/researcher/roles
Get the caller's researcher-role grants
- returns: internal_controller_http_controller.ResearcherRolesResponse
- auth: API key
- stability: experimental
- scopes: research.role:read
