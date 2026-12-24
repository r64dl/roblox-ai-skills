# Notifications

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /cloud/v2/notification-opt-in
Get User Notification Opt-In
- query: user: string, universe: string
- returns: UserNotificationOptInResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: user.user-notification:read

### GET /cloud/v2/notifications
List Scheduled Notifications
- query: filter: string, pageSize?: integer, pageToken?: string
- returns: ListScheduledNotificationsResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: user.user-notification:read

### POST /cloud/v2/notifications/{notificationId}:cancel
Cancel Scheduled Notification
- path: notificationId: string
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: user.user-notification:write

### POST /cloud/v2/users/{user_id}/notifications
Create User Notification
- path: user_id: string
- body: application/json UserNotification
- returns: UserNotification
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: user.user-notification:write

### PUT /creator-notifications/v1/creator-stream-notifications/users/{userId}/notification/{notificationId}
Sets the read status of a notification.
- path: userId: integer, notificationId: string
- body: application/json object
- auth: API key
- stability: experimental
- scopes: user.creator-notification:write

### GET /creator-notifications/v1/creator-stream-notifications/users/{userId}/notifications
Gets creator notifications for a user.
- path: userId: integer
- query: notificationChannel: integer, gte-created-time?: integer, count?: integer, cursor?: string, full-refresh?: boolean
- returns: GetCreatorStreamNotificationsByUserResponse
- auth: API key
- stability: experimental
- scopes: user.creator-notification:read

### PUT /creator-notifications/v1/creator-stream-notifications/users/{userId}/notifications
Marks all notifications in a channel as read.
- path: userId: integer
- body: application/json object
- auth: API key
- stability: experimental
- scopes: user.creator-notification:write

### PATCH /creator-settings/v1/notifications/settings
Update the Creator Notification preferences for the given user.
- body: application/json object
- returns: UpdateCreatorNotificationSettingsResponse
- auth: API key
- stability: experimental
- scopes: user.notification-preference:write

### POST /creator-settings/v1/notifications/settings
Get all Creator Notifications preferences organized by category and type.
- body: application/json object
- returns: GetAllCreatorNotificationSettingsResponse
- auth: API key
- stability: experimental
- scopes: user.notification-preference:read

### POST /game-update-notifications/v1/filter
Filters game update text.
- body: application/json string
- returns: GameUpdateTextFilterResponse
- auth: API key
- stability: experimental
- scopes: universe:read

### GET /game-update-notifications/v1/history/{universeId}
Retrieves historical records of game update messages.
- path: universeId: integer
- returns: GameUpdateMessageModel[]
- auth: API key
- stability: experimental
- scopes: universe:read

### POST /game-update-notifications/v1/publish/{universeId}
Publishes a new Game Update Notification for a Roblox.Platform.Universes.IUniverse universe.
- path: universeId: integer
- body: application/json string
- returns: GameUpdateMessageModel
- auth: API key
- stability: experimental
- scopes: universe:write

### POST /notifications/v1/developer-configuration/archive-notification
Archives a notification string.
- body: application/json object
- auth: API key
- stability: experimental
- scopes: universe.notification-string:write

### POST /notifications/v1/developer-configuration/create-notification
Creates a notification string for an experience.
- body: application/json object
- returns: CreateNotificationStringResponse
- auth: API key
- stability: experimental
- scopes: universe.notification-string:write

### GET /notifications/v1/developer-configuration/experience-notification
Gets a notification string by ID.
- query: Id?: string
- returns: ConfigureExperienceNotificationResponse
- auth: API key
- stability: experimental
- scopes: universe.notification-string:read

### GET /notifications/v1/developer-configuration/experience-notifications-list
Lists the notification strings for an experience.
- query: UniverseId?: integer, Count?: integer, Cursor?: string, Previous?: boolean, ReverseOrder?: boolean
- returns: ConfigureExperienceNotificationsListResponse
- auth: API key
- stability: experimental
- scopes: universe.notification-string:read

### POST /notifications/v1/developer-configuration/update-notification
Updates the name or content of a notification string.
- body: application/json object
- auth: API key
- stability: experimental
- scopes: universe.notification-string:write

### POST /notifications/v1/report-notification
Reports a notification and removes it from the authenticated user's notification stream.
- body: application/json object
- auth: API key
- stability: experimental
- scopes: notification-report:write
