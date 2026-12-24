# Analytics

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /analytics-alert-control-plane/v1/resource/{resourceType}/id/{resourceId}/alerts
Returns the alert configurations for a resource. Optionally filter by alert IDs, firing status, severity, or metric name.
- path: resourceType: AlertStorage.ResourceType, resourceId: string
- query: ids?: string[], firingStatus?: AlertStorage.FiringStatus, severities?: AlertStorage.Severity[], metrics?: string[]
- returns: AnalyticsAlertControlPlane.Models.AlertDetailResponse[]
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics.alert:read

### POST /analytics-alert-control-plane/v1/resource/{resourceType}/id/{resourceId}/alerts
Creates a new alert configuration for a resource.
- path: resourceType: AlertStorage.ResourceType, resourceId: string
- body: application/json AnalyticsAlertControlPlane.Models.CreateAlertConfigRequest
- returns: AnalyticsAlertControlPlane.Models.AlertDetailResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics.alert:write

### GET /analytics-alert-control-plane/v1/resource/{resourceType}/id/{resourceId}/alerts/incidents
Returns alert incidents for a resource whose active window overlaps the specified time range. An incident is included if it was open at any point between `startTime` and `endTime`.
- path: resourceType: AlertStorage.ResourceType, resourceId: string
- query: startTime: string, endTime: string, metric?: string, alertIds?: string[], severities?: AlertStorage.Severity[]
- returns: AnalyticsAlertControlPlane.Models.IncidentDetailResponse[]
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics.alert:read

### DELETE /analytics-alert-control-plane/v1/resource/{resourceType}/id/{resourceId}/alerts/{alertId}
Deletes an alert configuration. This action is irreversible.
- path: resourceType: AlertStorage.ResourceType, resourceId: string, alertId: string
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics.alert:write

### PATCH /analytics-alert-control-plane/v1/resource/{resourceType}/id/{resourceId}/alerts/{alertId}
Updates an existing alert configuration. Only the fields included in the request body are changed; omitted fields retain their current values.
- path: resourceType: AlertStorage.ResourceType, resourceId: string, alertId: string
- body: application/json AnalyticsAlertControlPlane.Models.UpdateAlertConfigRequest
- returns: AnalyticsAlertControlPlane.Models.AlertDetailResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics.alert:write

### POST /analytics-benchmark/v1/universes/{universeId}/benchmarks
Returns daily benchmark percentiles for a metric, comparing a universe against other experiences on Roblox.
- path: universeId: integer
- body: application/json object
- returns: QueryUniverseBenchmarkResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:read

### POST /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboard-documents/validate
Validates a candidate dashboard document.
- path: universeId: integer
- body: application/json { document?: object }
- returns: ValidateDashboardDocumentResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics.dashboard:write

### GET /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards
Lists dashboard metadata for a universe.
- path: universeId: integer
- query: pageSize?: integer, pageToken?: string
- returns: ListDashboardsResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics.dashboard:read

### POST /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards
Creates a dashboard.
- path: universeId: integer
- body: application/json { name?: string, description?: string, document?: object, idempotencyKey?: string }
- returns: CreateDashboardResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics.dashboard:write

### GET /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards/capabilities
Gets the latest published dashboard snapshot.
- path: universeId: integer
- returns: GetDashboardResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics.dashboard:read

### GET /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards/pinned
Gets the latest published dashboard snapshot.
- path: universeId: integer
- returns: GetDashboardResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics.dashboard:read

### GET /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards/{dashboardId}
Gets the latest published dashboard snapshot.
- path: universeId: integer, dashboardId: string
- returns: GetDashboardResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics.dashboard:read

### POST /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards/{dashboardId}/delete
Deletes a dashboard.
- path: universeId: integer, dashboardId: string
- body: application/json { expectedHeadEtag?: string }
- returns: DeleteDashboardResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics.dashboard:write

### PATCH /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards/{dashboardId}/metadata
Updates dashboard metadata.
- path: universeId: integer, dashboardId: string
- body: application/json { expectedHeadEtag?: string, patch?: object }
- returns: UpdateDashboardMetadataResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics.dashboard:write

### POST /analytics-custom-dashboards/v1/universes/{universeId}/custom-dashboards/{dashboardId}/publish
Publishes a caller-provided dashboard document.
- path: universeId: integer, dashboardId: string
- body: application/json { expectedHeadEtag?: string, document?: object, metadataPatch?: object }
- returns: PublishDashboardResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics.dashboard:write

### POST /analytics-query-api/v1/universes/{universeId}/dimension-values
Queries dimension values for a universe.
- path: universeId: integer
- body: application/json DimensionValuesRequest
- returns: DimensionValuesOperationResult
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics:read

### POST /analytics-query-api/v1/universes/{universeId}/metrics
Queries time series metric data for a universe.
- path: universeId: integer
- body: application/json QueryRequest
- returns: QueryOperationResult
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics:read

### GET /analytics-query-api/v1/universes/{universeId}/operations/dimension-values/{operationId}
Retrieves the result of a long-running dimension values operation.
- path: universeId: integer, operationId: string
- returns: DimensionValuesOperationResult
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics:read

### GET /analytics-query-api/v1/universes/{universeId}/operations/metrics/{operationId}
Retrieves the result of a long-running metrics query operation.
- path: universeId: integer, operationId: string
- returns: QueryOperationResult
- auth: API key, OAuth 2.0
- stability: beta
- scopes: universe.analytics:read

### GET /creator-recommended-events-api/v1/live-stats/universes/{universeId}
GetLiveEvents gets the most recent events of an event type for a universe.
- path: universeId: integer
- query: eventType: object, pageSize?: integer, pageToken?: string
- returns: GetLiveEventsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:read

### POST /experience-subscriptions/v1/experiences/{experienceId}/experience-subscriptions/analytics
Get the developer subscriptions analytics for a universe.
- path: experienceId: integer
- body: application/json object
- returns: DeveloperSubscriptionsApi.QueryResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:read

### GET /log-attribute-http-service/v1/universe-regexes
Lists the universe regexes for a universe that have the given status.
- query: universeId?: integer, status?: object
- returns: FindUniverseRegexesHttpResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:read

### POST /log-attribute-http-service/v1/universe-regexes
Creates a universe regex for a universe.
- body: application/json object
- returns: UniverseRegexMutationHttpResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:write

### DELETE /log-attribute-http-service/v1/universe-regexes/{id}
Deletes a universe regex.
- path: id: integer
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:write

### PUT /log-attribute-http-service/v1/universe-regexes/{id}
Updates the pattern, output, and operation of a universe regex.
- path: id: integer
- body: application/json object
- returns: UniverseRegexMutationHttpResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:write

### PUT /log-attribute-http-service/v1/universe-regexes/{id}/ignore
Marks an auto-generated universe regex as ignored.
- path: id: integer
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:write

### PUT /log-attribute-http-service/v1/universe-regexes/{id}/reorder
Moves a universe regex to a new position among the regexes with the same status.
- path: id: integer
- body: application/json object
- returns: UniverseRegexMutationHttpResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:write

### GET /notifications/v1/developer-analytics/get-notifs-analytics
Gets notification analytics for an experience over a date range.
- query: UniverseId?: integer, UserId?: integer, AggregationStartDateTime?: string, AggregationEndDateTime?: string
- returns: GetNotificationsAnalyticsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:read

### GET /universe-analytics-insights/v2/universes/{universeId}/insights
Returns a paginated list of insights.
- path: universeId: integer
- query: cursor?: string, insightTypes?: InsightType[], createdBeforeUtcTime?: string, variants?: string[], limit?: integer
- returns: GetInsightsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:read

### GET /universe-analytics-insights/v2/universes/{universeId}/insights/benchmark-scorecard
Returns the benchmark scorecard for a given metric.
- path: universeId: integer
- query: metric?: string, benchmarkTime?: string
- returns: GetBenchmarkScorecardResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:read

### POST /universe-analytics-insights/v2/universes/{universeId}/insights/metrics-summary
Returns the metrics summary or in-progress status.
- path: universeId: integer
- body: application/json object
- returns: GenerateMetricsSummaryResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:read

### POST /universe-analytics-insights/v2/universes/{universeId}/insights/snooze
Snoozes an insight by the snooze key and insight type.
- path: universeId: integer
- query: insightType?: string, snoozeKey?: string, snoozeDuration?: string
- returns: SnoozeInsightResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:write

### GET /universe-analytics-insights/v2/universes/{universeId}/insights/{id}/detail
Returns detailed data for one insight.
- path: universeId: integer, id: string
- returns: GetInsightResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:read

### GET /universe-performance-raqi/v1/events/logging/universe/{universeId}/log-details
Get logs based on message hash ids, keywords, placeVersions, start/end time.
- path: universeId: integer
- query: messageHashIds?: string[], keyword?: string, startTime?: string, endTime?: string, placeId?: integer, placeVersions?: integer[], firstSeenPlaceVersion?: integer
- returns: ErrorLogDetailResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: universe.analytics:read
