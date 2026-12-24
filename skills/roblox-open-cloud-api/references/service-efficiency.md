# Service Efficiency

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /service-efficiency-api/v1/configurations/universes/{universeId}
Operation to Get ConsumerConfiguration for a universe.
- path: universeId: integer
- returns: ConsumerConfigurationResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read

### PATCH /service-efficiency-api/v1/configurations/universes/{universeId}
Operation to Update ConsumerConfiguration for a universe.
- path: universeId: integer
- body: application/json object
- returns: ConsumerConfigurationResponse
- auth: API key
- stability: experimental
- scopes: extended-services:write

### GET /service-efficiency-api/v1/usages/universes/{universeId}
Returns the live monthly free-tier usage for a universe, used by the Service Unlock page. Wraps the cloud-pricing-billing `GetConsumerFreeTierUsage` RPC.
- path: universeId: integer
- returns: FreeTierUsagesResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read
