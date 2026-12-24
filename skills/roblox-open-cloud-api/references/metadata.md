# Metadata

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /cloud-authentication/v1/scopes
Gets the current scope-centric (v2) configuration, mainly for the UI.
- query: groupId.value?: integer, locale?: string
- returns: GetScopesResponse
- auth: API key
- stability: experimental
- scopes: scope:read

### GET /core-content/v1/metadata
Gets public transaction fee metadata from current settings.
- returns: MetadataResponse
- auth: API key
- stability: experimental
- scopes: universe.fee-deposit:read

### GET /creator-updates-api/v1/changelog/posts
Fetches a paginated changelog feed. tag optionally narrows the result to posts carrying that tag. lang selects the language variant (defaults to `en_us`); see CreatorUpdatesApi.Common.ChangelogLanguageCodes for the supported set.
- query: tag?: string, page?: integer, pageSize?: integer, lang?: string
- returns: ChangelogPostsResponse
- auth: API key
- stability: experimental
- scopes: creator-hub:read

### GET /creator-updates-api/v1/changelog/posts/pinned
Fetches the ordered list of pinned changelog posts. Returns an empty list when nothing is pinned or the pinned-posts cache is cold. lang selects the language variant (defaults to `en_us`); see CreatorUpdatesApi.Common.ChangelogLanguageCodes for the supported set.
- query: lang?: string
- returns: ChangelogPostsResponse
- auth: API key
- stability: experimental
- scopes: creator-hub:read

### GET /creator-updates-api/v1/changelog/posts/{id}
Fetches a single changelog post by ID. lang selects the language variant (defaults to `en_us`); see CreatorUpdatesApi.Common.ChangelogLanguageCodes for the supported set.
- path: id: string
- query: lang?: string
- returns: ChangelogPost
- auth: API key
- stability: experimental
- scopes: creator-hub:read

### GET /doc-site/v2/feeds
Returns mixed content feeds for a surface.
- query: surfaceType?: string, feedTypes?: string, perPage?: integer, page?: integer
- returns: GetFeedsResponse
- auth: API key
- stability: experimental
- scopes: creator-hub:read

### GET /oauth/v1/scopes
Gets OpenID Connect and Open Cloud scopes that a user can add as allowed scopes for applications.
- query: locale?: string
- returns: ApplicationAuthorizationsApi.Models.Response.ScopesConfigurationResponse
- auth: API key
- stability: experimental
- scopes: scope:read

### GET https://clientsettings.roblox.com/v1/client-version/{binaryType}
Get client version information for specific binary type
- path: binaryType: string
- returns: Roblox.ClientSettings.Api.Models.Response.ClientVersionResponse
- auth: none listed
- stability: experimental

### GET https://clientsettings.roblox.com/v1/installer-cdns
Get information about which CDNs to use for installation.
- auth: none listed
- stability: experimental

### GET https://clientsettings.roblox.com/v1/mobile-client-version
Get mobile client version information based on app version parameter
- query: appVersion: string
- returns: Roblox.ClientSettings.Api.Models.Response.MobileClientVersionResponse
- auth: none listed
- stability: experimental

### GET https://clientsettings.roblox.com/v2/android-binaries/{version}/channels/{channelName}
Retrieve the Android binary information for a given version and channel name.
- path: version: string, channelName: string
- returns: Roblox.ClientSettings.Api.Models.Response.AndroidBinaryResponse
- auth: none listed

### GET https://clientsettings.roblox.com/v2/client-version/{binaryType}
Get client version information for specific binary type
- path: binaryType: string
- returns: Roblox.ClientSettings.Api.Models.Response.ClientVersionResponse
- auth: none listed
- stability: experimental

### GET https://clientsettings.roblox.com/v2/compression-dictionaries
Returns a listing of all known compression dictionaries, including their SHA256 and creation date. This will be sorted by creation date, with the most recent dictionaries first.
- auth: none listed
- stability: experimental

### GET https://clientsettings.roblox.com/v2/compression-dictionaries/{dictionarySha256}
Returns the specified compression dictionary as a file download.
- path: dictionarySha256: string
- auth: none listed
- stability: experimental
