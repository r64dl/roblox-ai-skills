# Localization

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### POST /feedback-api/v1/feedback/create-localization
Ingest a new localization feedback event. This endpoint is necessary cause RCC does not support protobuf, thus can't use default CreateFeedback ep.
- body: application/json object
- auth: API key
- stability: experimental
- scopes: universe.localization:write

### GET /legacy-game-internationalization/v1/game-icon/games/{gameId}
Get all icons for a game
- path: gameId: integer
- query: width?: integer, height?: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetGameIconResponse_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### DELETE /legacy-game-internationalization/v1/game-icon/games/{gameId}/language-codes/{languageCode}
Delete a localized icon from a game
- path: gameId: integer, languageCode: string
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### POST /legacy-game-internationalization/v1/game-icon/games/{gameId}/language-codes/{languageCode}
Update a game's localized icon
- path: gameId: integer, languageCode: string
- body: multipart/form-data { Files?: string }
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### POST /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/alt-text
Updates the game thumbnail alt text.
- path: gameId: integer, languageCode: string
- body: application/json Roblox.GameInternationalization.Api.UpdateThumbnailAltTextRequest
- returns: string
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### POST /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/image
Uploads a localized game thumbnail.
- path: gameId: integer, languageCode: string
- body: multipart/form-data { Files?: string }
- returns: Roblox.GameInternationalization.Api.Models.Response.UploadImageForGameThumbnailResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### POST /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/images/order
Orders the specified image Ids for the game thumbnails.
- path: gameId: integer, languageCode: string
- body: application/json Roblox.GameInternationalization.Api.SortImageIdsRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### DELETE /legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/images/{imageId}
Deletes the game thumbnail.
- path: gameId: integer, languageCode: string, imageId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### POST /legacy-game-internationalization/v1/name-description/games/translation-history
Gets the history for name or description in a provided language.
- body: application/json Roblox.GameInternationalization.Api.GetNameDescriptionHistoryV2Request
- returns: Roblox.GameInternationalization.Api.GetNameDescriptionHistoryResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### PATCH /legacy-game-internationalization/v1/name-description/games/{gameId}
Updates a game's name and/or description in multiple languages.
- path: gameId: integer
- body: application/json Roblox.GameInternationalization.Api.UpdateNameDescriptionsRequest
- returns: Roblox.GameInternationalization.Api.UpdateNameDescriptionsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### PATCH /legacy-game-internationalization/v1/source-language/games/{gameId}
Sets the source language of a game
- path: gameId: integer
- query: languageCode: string
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}
Add or remove supported languages for a game.
- path: gameId: integer
- body: application/json Roblox.GameInternationalization.Api.PatchLanguage[]
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### GET /legacy-game-internationalization/v1/supported-languages/games/{gameId}/automatic-translation-status
Get the automatic translation status of supported languages for a game.
- path: gameId: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.LanguageOrLocaleSettings_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/automatic-translation-status
Enable or disable automatic translation for a game and language.
- path: gameId: integer, languageCode: string
- body: application/json boolean
- returns: Roblox.GameInternationalization.Api.EditAutomaticTranslationStatusForGameAndLanguageResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/image-translation-status
Enable or disable image translation for a game and language.
- path: gameId: integer, languageCode: string
- body: application/json boolean
- returns: Roblox.GameInternationalization.Api.EditImageTranslationStatusForGameAndLanguageResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### PATCH /legacy-game-internationalization/v1/supported-languages/games/{gameId}/languages/{languageCode}/universe-display-info-automatic-translation-settings
Update the switch which controls if the UniverseDisplayInformation should be automatically translated.
- path: gameId: integer, languageCode: string
- body: application/json boolean
- returns: Roblox.GameInternationalization.Api.UpdateUniverseDisplayInfoAutomaticTranslationSettingsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### GET /legacy-game-internationalization/v1/supported-languages/games/{gameId}/universe-display-info-automatic-translation-settings
Get UniverseDisplayInfo automatic translation settings.
- path: gameId: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.UniverseDisplayInfoAutomaticTranslationSettings_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### POST /legacy-localization-tables/v1/autolocalization/games/{gameId}/autolocalizationtable
Gets the auto-localization table for a game, creating it if it doesn't exist
- path: gameId: integer
- returns: Roblox.LocalizationTables.Api.GameAutolocalizationInformationResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### PATCH /legacy-localization-tables/v1/autolocalization/games/{gameId}/settings
Sets a game's auto-localization related settings
- path: gameId: integer
- body: application/json Roblox.LocalizationTables.Api.SetAutolocalizationSettingsForGameRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### GET /legacy-localization-tables/v1/autolocalization/metadata
Metadata for AutoLocalization Configuration
- returns: Roblox.LocalizationTables.Api.AutoLocalizationMetadataResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### GET /legacy-localization-tables/v1/localization-table/limits
Get limits for translation table entries operations
- returns: Roblox.LocalizationTables.Api.GetLimitsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### GET /legacy-localization-tables/v1/localization-table/tables/{tableId}
Get table information by the id of the table.
- path: tableId: string
- returns: Roblox.LocalizationTables.Api.GetTableResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### PATCH /legacy-localization-tables/v1/localization-table/tables/{tableId}
Updates the tables contents based on what is provided.
- path: tableId: string
- query: gameId?: integer
- body: application/json Roblox.LocalizationTables.Api.UpdateTableContentsRequest
- returns: Roblox.LocalizationTables.Api.UpdateTableContentsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### GET /legacy-localization-tables/v1/localization-table/tables/{tableId}/entries
Gets a batch of entries for a table.
- path: tableId: string
- query: cursor?: string, gameId?: integer, entryFormat?: string
- returns: Roblox.LocalizationTables.Api.GetTableEntriesPagedResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### POST /legacy-localization-tables/v1/localization-table/tables/{tableId}/entries/translation-history
Gets the translation history for each entry passed in.
- path: tableId: string
- query: gameId?: integer
- body: application/json Roblox.LocalizationTables.Api.GetTableEntriesTranslationHistoryRequest
- returns: Roblox.LocalizationTables.Api.GetTableEntriesTranslationHistoryResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### GET /legacy-localization-tables/v1/localization-table/tables/{tableId}/entry-count
Gets the number of entries in the specified table
- path: tableId: string
- query: gameId?: integer, entryFormat?: string
- returns: Roblox.LocalizationTables.Api.GetTableEntryCountResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-universe:manage

### POST https://localizationtables.roblox.com/v1/auto-localization-table/games/{gameId}/assets-generation-request
Generates localization asset of a game.
- path: gameId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: universe.localization:write

### POST https://localizationtables.roblox.com/v1/auto-localization-table/games/{gameId}/auto-scrape-cleanup-request
Enqueues an event to flush the auto scraped entries which doesn't have translations.
- path: gameId: integer
- body: application/json Roblox.LocalizationTables.Api.RaiseEventForAutoScrapedEntriesCleanupRequest
- returns: object
- auth: API key
- stability: experimental
- scopes: universe.localization:write

### PATCH https://localizationtables.roblox.com/v1/auto-localization-table/games/{gameId}/ingestion
Ingests entries for auto localization. Needs to be an authorized user.
- path: gameId: integer
- body: application/json Roblox.LocalizationTables.Api.IngestAutoScrapedContentForGameRequest
- returns: object
- auth: API key
- stability: experimental
- scopes: universe.localization:write

### PATCH https://localizationtables.roblox.com/v1/autolocalization/games/{gameId}/autolocalizationtable#localizationtables.roblox.com
Sets the auto-localization table for a game
- path: gameId: integer
- body: application/json Roblox.LocalizationTables.Api.SetAutolocalizationTableForGameRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: universe.localization:write

### GET https://gameinternationalization.roblox.com/v1/automatic-translation/games/{gameId}/feature-status
Checks if automatic translation can be enabled for a game. The user must still have proper permissions for the game to get this info.
- path: gameId: integer
- returns: Roblox.GameInternationalization.Api.GetAutomaticTranslationFeatureStatusForGameResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://gameinternationalization.roblox.com/v1/automatic-translation/games/{gameId}/quota
Returns the automatic translation quota info for a game. The user must still have proper permissions for the game to get this info.
- path: gameId: integer
- returns: Roblox.GameInternationalization.Api.GetAutomaticTranslationQuotaForGameResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://gameinternationalization.roblox.com/v1/automatic-translation/languages/{languageCode}/target-languages
Checks if the requested target languages are allowed for automatic translation based on the source language. If there are no requested target languages, then all allowed target languages for the source language will be returned.
- path: languageCode: string
- query: targetLanguages?: string[], gameId?: integer
- returns: Roblox.GameInternationalization.Api.GetAllowedAutomaticTranslationStatusForLanguagesResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://locale.roblox.com/v1/country-regions
Get list of country regions sorted by localized name
- query: locale?: string
- returns: Roblox.Locale.Api.CountryRegionListResponse
- auth: API key
- stability: experimental
- scopes: localization:read

### PATCH https://translationroles.roblox.com/v1/game-localization-roles/games/{gameId}
Assigns or revokes a role
- path: gameId: integer
- body: application/json Roblox.TranslationRoles.Api.UpdateRoleRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: universe.localization:write

### GET https://translationroles.roblox.com/v1/game-localization-roles/games/{gameId}/current-user/roles
Retrieves the list of roles granted to current logged-in user
- path: gameId: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_System.String_
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://translationroles.roblox.com/v1/game-localization-roles/games/{gameId}/roles/{role}/assignees
Gets list of users assigned a specific role in a game.
- path: gameId: integer, role: string
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.TranslationRoles.Api.Assignee_
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://translationroles.roblox.com/v1/game-localization-roles/roles/{role}/current-user
Gets the list of games and associated role assignment info for the requested user and role.
- path: role: string
- query: exclusiveStartKey?: string, pageSize?: integer, groupId?: integer
- returns: Roblox.TranslationRoles.Api.GetGameLocalizationRoleAssignmentsForUserResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://gameinternationalization.roblox.com/v1/game-localization-status/translation-counts-for-language-or-locale
Gets the language translation counts for the specified table. The languages to retrieve must be provided.
- query: gameIds: integer[], languageOrLocaleCode: string, languageOrLocaleType: string
- returns: Roblox.GameInternationalization.Api.GetTranslationCountsForLanguageOrLocaleResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://gameinternationalization.roblox.com/v1/game-localization-status/{gameId}/translation-counts
Gets the language translation counts for all languages of a game
- path: gameId: integer
- returns: Roblox.GameInternationalization.Api.GetTranslationCountsForGameResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://gameinternationalization.roblox.com/v1/game-thumbnails/games/{gameId}/images
Get the localized image ids in all languages for a game.
- path: gameId: integer
- query: width?: integer, height?: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.GetGameThumbnailsResponse_
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://locale.roblox.com/v1/locales
Get list of Supported locales with user locus information.
- query: displayValueLocale?: string
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Locale.Api.SupportedLocaleLocus_
- auth: API key
- stability: experimental
- scopes: localization:read

### POST https://locale.roblox.com/v1/locales/set-user-supported-locale
Sets user's supported locale. Null supported locale will clear out user's supported locale (set users' supported locale to null)
- body: application/json Roblox.Locale.Api.SetSupportedLocaleForUserRequest
- returns: Roblox.Locale.Api.SuccessResponse
- auth: API key
- stability: experimental
- scopes: localization:write

### GET https://locale.roblox.com/v1/locales/supported-locales
Get list of supported locales sorted by the Native Name property.
- returns: Roblox.Locale.Api.SupportedLocalesResponse
- auth: API key
- stability: experimental
- scopes: localization:read

### GET https://locale.roblox.com/v1/locales/supported-locales-for-creators
Get list of Supported locales with user locus information for creators.
- query: displayValueLocale?: string
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Locale.Api.SupportedLocaleLocus_
- auth: API key
- stability: experimental
- scopes: localization:read

### GET https://locale.roblox.com/v1/locales/user-locale
Gets user locale. If user is absent returns, locale from http request object.
- returns: Roblox.Locale.Api.UserLocaleResponse
- auth: API key
- stability: experimental
- scopes: localization:read

### GET https://locale.roblox.com/v1/locales/user-localization-locus-supported-locales
Gets each of a user's localization locus supported locales. A localization locus supported locale is a page (or group of pages) that have been defined by the International team which need independent locale support. If the user is null we will attempt to return the locales appropriate for the user's device language.
- returns: Roblox.Locale.Api.UserLocalizationLocusLocalesResponse
- auth: API key
- stability: experimental
- scopes: localization:read

### POST https://localizationtables.roblox.com/v1/localization-table/tables
Creates a Localization Table with the given data. Note that this endpoint simply creates a table and does not associate it with any universe, so if intending to use this to create tables usable in experience more setup will be needed to grant those experiences access.
- body: application/json Roblox.LocalizationTables.Api.CreateTableRequest
- returns: Roblox.LocalizationTables.Api.CreateTableResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:write

### GET https://localizationtables.roblox.com/v1/localization-table/tables/{tableId}/asset-entries
Gets a page of asset (image) entries for the specified table, along with the table's per-locale asset translations.
- path: tableId: string
- query: cursor?: string, gameId?: integer
- returns: Roblox.LocalizationTables.Api.GetTableAssetEntriesPagedResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### POST https://localizationtables.roblox.com/v1/localization-table/tables/{tableId}/entries/translation-feedback
Gets the translation feedback for each entry passed in.
- path: tableId: string
- query: gameId?: integer
- body: application/json Roblox.LocalizationTables.Api.GetTableEntriesTranslationFeedbackRequest
- returns: Roblox.LocalizationTables.Api.GetTableEntriesTranslationFeedbackResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://gameinternationalization.roblox.com/v1/name-description/games/{gameId}
Gets a game's name and description in all supported languages
- path: gameId: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.NameDescription_
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://gameinternationalization.roblox.com/v1/source-language/games/{gameId}
Gets the source language of a game
- path: gameId: integer
- returns: Roblox.GameInternationalization.Api.Language
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://gameinternationalization.roblox.com/v1/source-language/games/{gameId}/language-with-locales
Gets the source language of a game
- path: gameId: integer
- returns: Roblox.GameInternationalization.Api.SourceLanguageWithLocales
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://gameinternationalization.roblox.com/v1/supported-languages/games/{gameId}
Get the supported languages for a game.
- path: gameId: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.LanguageOrLocale_
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://gameinternationalization.roblox.com/v1/supported-languages/games/{gameId}/in-experience-language-selection
Get the user's in-experience language selector languages for a game.
- path: gameId: integer
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.GameInternationalization.Api.LanguageOrLocale_
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://gameinternationalization.roblox.com/v1/translation-analytics/games/{gameId}/download-translation-analytics-report
Download translation analytics report after the report is ready
- path: gameId: integer
- query: startDateTime: string, endDateTime: string, reportType: string, reportSubjectTargetId: integer
- returns: object
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### POST https://gameinternationalization.roblox.com/v1/translation-analytics/games/{gameId}/request-translation-analytics-report
Request translation analytics report to be generated
- path: gameId: integer
- body: application/json Roblox.GameInternationalization.Api.RequestTranslationAnalyticsReportRequest
- returns: Roblox.GameInternationalization.Api.RequestTranslationAnalyticsReportResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:write

### GET https://gameinternationalization.roblox.com/v1/user-localization-settings/player-choice/{universeId}
Get user player choice settings for universe.
- path: universeId: integer
- returns: Roblox.GameInternationalization.Api.Models.Response.GetPlayerChoiceUniverseSettingsResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### GET https://gameinternationalization.roblox.com/v1/user-localization-settings/universe/{universeId}
Get user localization settings for universe.
- path: universeId: integer
- returns: Roblox.GameInternationalization.Api.Models.Response.GetUserLocalizationSettingsForUniverseResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:read

### POST https://gameinternationalization.roblox.com/v1/user-localization-settings/universe/{universeId}
Set user localization settings for universe.
- path: universeId: integer
- body: application/json Roblox.GameInternationalization.Api.Models.Request.SetUserLocalizationSettingsRequest
- returns: Roblox.GameInternationalization.Api.Models.Response.SetUserLocalizationSettingsResponse
- auth: API key
- stability: experimental
- scopes: universe.localization:write
