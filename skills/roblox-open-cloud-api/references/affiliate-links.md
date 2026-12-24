# Affiliate Links

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /affiliate-links/v1/groups/{groupId}/eligibility
Get the eligibility status of a group
- path: groupId: integer
- returns: GetGroupEligibilityResponse
- auth: API key
- stability: experimental
- scopes: share-link:read

### GET /affiliate-links/v1/groups/{groupId}/links
List the links for the given request owned by group : paginated
- path: groupId: integer
- query: maxPageSize?: integer, sortOrder?: object, pageToken?: string
- returns: ListAffiliateLinksResponse
- auth: API key
- stability: experimental
- scopes: share-link:read

### POST /affiliate-links/v1/groups/{groupId}/links
Create a new affiliate link by Group
- path: groupId: integer
- body: application/json object
- returns: CreateAffiliateLinkResponse
- auth: API key
- stability: experimental
- scopes: share-link:write

### PUT /affiliate-links/v1/groups/{groupId}/links
Update an existing affiliate link by Group
- path: groupId: integer
- body: application/json object
- returns: UpdateAffiliateLinkResponse
- auth: API key
- stability: experimental
- scopes: share-link:write

### GET /affiliate-links/v1/groups/{groupId}/links/metadata
Get the metadata pertaining to the group
- path: groupId: integer
- returns: GetCreatorMetadataResponse
- auth: API key
- stability: experimental
- scopes: share-link:read

### GET /affiliate-links/v1/links
List the links for the given request owned by user : paginated
- query: maxPageSize?: integer, sortOrder?: object, pageToken?: string
- returns: ListAffiliateLinksResponse
- auth: API key
- stability: experimental
- scopes: share-link:read

### POST /affiliate-links/v1/links
Create a new affiliate link by User
- body: application/json object
- returns: CreateAffiliateLinkResponse
- auth: API key
- stability: experimental
- scopes: share-link:write

### PUT /affiliate-links/v1/links
Update existing affiliate link by User
- body: application/json object
- returns: UpdateAffiliateLinkResponse
- auth: API key
- stability: experimental
- scopes: share-link:write

### GET /affiliate-links/v1/links/metadata
Get the metadata pertaining to the user
- returns: GetCreatorMetadataResponse
- auth: API key
- stability: experimental
- scopes: share-link:read

### GET /affiliate-links/v1/links/requirements
Get the outstanding requirements for the user being eligible for the affiliate program
- returns: GetRequirementsResponse
- auth: API key
- stability: experimental
- scopes: share-link:read

### GET /affiliate-links/v1/links/resolve
Resolve Affiliate link by referral code.
- query: referralCode: string
- returns: ResolveAffiliateLinkByReferralCodeResponse
- auth: API key
- stability: experimental
- scopes: share-link:read

### GET /affiliate-links/v1/universes/{universeId}/eligibility
Get the eligibility status of a universe for audience expansion
- path: universeId: integer
- returns: GetUniverseEligibilityResponse
- auth: API key
- stability: experimental
- scopes: share-link:read
