# Advertising

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /ads-management/v1/advertisable-universes
List advertisable universes
- query: groupId?: string
- returns: ListAdvertisableUniversesResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: ad.campaign:read

### POST /ads-management/v1/audience-estimates
Estimate the addressable audience
- body: application/json AudienceEstimateRequest
- returns: AudienceEstimateResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: ad.campaign:read

### GET /ads-management/v1/billing-accounts
List billing accounts
- query: groupId?: string, maxPageSize?: integer, pageToken?: string
- returns: ListBillingAccountsResponse
- auth: API key
- stability: beta
- scopes: ad.billing:read

### GET /ads-management/v1/billing-accounts/{id}
Get a billing account
- path: id: string
- returns: BillingAccount
- auth: API key
- stability: beta
- scopes: ad.billing:read

### POST /ads-management/v1/billing-accounts/{id}/ad-credit-conversions:preview
Preview a Robux-to-ad-credit conversion
- path: id: string
- body: application/json PreviewAdCreditConversionRequest
- returns: AdCreditConversionPreview
- auth: API key
- stability: experimental
- scopes: ad.billing:read

### GET /ads-management/v1/billing-accounts/{id}/payment-activities
List scoped payment activity
- path: id: string
- query: ledger: string, type?: string, startTime?: string, endTime?: string, maxPageSize?: integer, pageToken?: string
- returns: ListPaymentActivitiesResponse
- auth: API key
- stability: experimental
- scopes: ad.billing:read

### GET /ads-management/v1/campaign-options
Get campaign options
- query: universeId?: string, objective?: string
- returns: CampaignOptionsResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: ad.campaign:read

### POST /ads-management/v1/campaign-recommendations
Recommend budget and duration
- body: application/json CampaignRecommendationRequest
- returns: CampaignRecommendationResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: ad.campaign:read

### GET /ads-management/v1/campaigns
List campaigns
- query: groupId?: string, targetUniverseIds?: string[], endedAfter?: string, maxPageSize?: integer, pageToken?: string
- returns: ListCampaignsResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: ad.campaign:read

### POST /ads-management/v1/campaigns
Create a campaign
- body: application/json CreateCampaignRequest
- returns: Campaign
- auth: API key, OAuth 2.0
- stability: beta
- scopes: ad.campaign:write

### GET /ads-management/v1/campaigns/{campaignId}/ads
List a campaign's ads
- path: campaignId: string
- query: maxPageSize?: integer, pageToken?: string
- returns: ListCampaignAdsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: ad.campaign:read

### GET /ads-management/v1/campaigns/{campaignId}/ads/{adId}
Get one ad
- path: campaignId: string, adId: string
- returns: CampaignAd
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: ad.campaign:read

### PATCH /ads-management/v1/campaigns/{campaignId}/ads/{adId}
Toggle one ad on or off
- path: campaignId: string, adId: string
- body: application/json UpdateCampaignAdRequest
- returns: CampaignAd
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: ad.campaign:write

### GET /ads-management/v1/campaigns/{id}
Get a campaign
- path: id: string
- returns: Campaign
- auth: API key, OAuth 2.0
- stability: beta
- scopes: ad.campaign:read

### PATCH /ads-management/v1/campaigns/{id}
Update a campaign
- path: id: string
- body: application/json UpdateCampaignRequest
- returns: Campaign
- auth: API key, OAuth 2.0
- stability: beta
- scopes: ad.campaign:write

### POST /ads-management/v1/campaigns:batchGetStatus
Batch get campaign status
- body: application/json BatchGetStatusRequest
- returns: BatchGetStatusResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: ad.campaign:read

### POST /ads-management/v1/campaigns:validate
Validate a campaign without creating it
- body: application/json CreateCampaignRequest
- returns: ValidateCampaignResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: ad.campaign:write

### GET /ads-management/v1/creatives
List creatives
- query: groupId?: string, universeId?: string, isArchived?: boolean, assetType?: string, maxPageSize?: integer, pageToken?: string
- returns: ListCreativesResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: ad.campaign:read

### POST /ads-management/v1/creatives
Add an asset to the creative library
- query: groupId?: string
- body: application/json CreateCreativeRequest
- returns: Creative
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: ad.campaign:write

### GET /ads-management/v1/creatives/{id}
Get a creative
- path: id: string
- query: groupId?: string
- returns: Creative
- auth: API key, OAuth 2.0
- stability: beta
- scopes: ad.campaign:read

### PATCH /ads-management/v1/creatives/{id}
Update a creative
- path: id: string
- query: groupId?: string
- body: application/json UpdateCreativeRequest
- returns: Creative
- auth: API key, OAuth 2.0
- stability: beta
- scopes: ad.campaign:write

### POST /ads-management/v1/performance-estimates
Create a performance estimate
- body: application/json PerformanceEstimateRequest
- returns: PerformanceEstimateResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: ad.campaign:read
