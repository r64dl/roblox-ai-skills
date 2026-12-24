# Webhooks

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /webhook-configuration/v1/groups/{groupId}/webhooks
List a group's webhooks.
- path: groupId: integer
- returns: GetWebhookConfigurationsByTargetIdResponse
- auth: API key
- stability: experimental
- scopes: webhook:read

### POST /webhook-configuration/v1/groups/{groupId}/webhooks
Create a webhook under a group.
- path: groupId: integer
- body: application/json object
- returns: WebhookConfigurationResponse
- auth: API key
- stability: experimental
- scopes: webhook:write

### GET /webhook-configuration/v1/universes/{universeId}/webhooks
Get request to get all webhook configurations for a universe (experience).
- path: universeId: integer
- returns: GetWebhookConfigurationsByTargetIdResponse
- auth: API key
- stability: experimental
- scopes: webhook:read

### POST /webhook-configuration/v1/universes/{universeId}/webhooks
Creates a webhook configuration for a universe (experience).
- path: universeId: integer
- body: application/json object
- returns: WebhookConfigurationResponse
- auth: API key
- stability: experimental
- scopes: webhook:write

### GET /webhook-configuration/v1/users/{userId}/webhooks
List a user's webhooks.
- path: userId: integer
- returns: GetWebhookConfigurationsByTargetIdResponse
- auth: API key
- stability: experimental
- scopes: webhook:read

### POST /webhook-configuration/v1/users/{userId}/webhooks
Create a webhook under a user.
- path: userId: integer
- body: application/json object
- returns: WebhookConfigurationResponse
- auth: API key
- stability: experimental
- scopes: webhook:write

### POST /webhook-configuration/v1/webhooks/event/trigger
Trigger a sample webhook event
- body: application/json object
- auth: API key
- stability: experimental
- scopes: webhook.sample-notification:write

### DELETE /webhook-configuration/v1/webhooks/{webhookConfigurationId}
Delete a webhook.
- path: webhookConfigurationId: string
- auth: API key
- stability: experimental
- scopes: webhook:write

### GET /webhook-configuration/v1/webhooks/{webhookConfigurationId}
Get information about a webhook.
- path: webhookConfigurationId: string
- returns: WebhookConfigurationResponse
- auth: API key
- stability: experimental
- scopes: webhook:read

### PUT /webhook-configuration/v1/webhooks/{webhookConfigurationId}
Update a webhook.
- path: webhookConfigurationId: string
- body: application/json object
- returns: WebhookConfigurationResponse
- auth: API key
- stability: experimental
- scopes: webhook:write
