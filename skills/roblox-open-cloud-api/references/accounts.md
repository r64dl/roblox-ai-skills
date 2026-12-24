# Accounts

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /brand-platform/v1/brand-metadata/creator/account-info
Get creator account info.
- query: CreatorId?: string, CreatorType?: object
- returns: GetCreatorAccountInfoResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: business-account:read

### PUT /brand-platform/v1/brand-metadata/creator/account-info
Upsert creator account info.
- body: application/json object
- returns: UpsertCreatorAccountInfoResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: business-account:write

### GET /brand-platform/v1/brand-metadata/creator/contact-info
Get creator contact information.
- query: creatorType: object, creatorId: string, contactType: object
- returns: GetCreatorContactResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: business-account:read

### PUT /brand-platform/v1/brand-metadata/creator/contact-info
Upsert creator contact information.
- body: application/json object
- returns: UpsertCreatorContactResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: business-account:write

### GET /brand-platform/v1/brand-metadata/creator/invoice-readiness
Get creator invoice readiness without returning account or contact details.
- query: CreatorId?: string, CreatorType?: object
- returns: GetCreatorInvoiceReadinessResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: business-account:read

### GET /creator-devex-data-service/v1/devexEligibleRobux
GetDevexEligibleRobux for authenticated user. This data is delayed due to needing redshift data via powerhouse and frost
- returns: GetCreatorDevexEligibleRobuxResponse
- auth: API key
- stability: experimental
- scopes: devex:read

### GET /service-efficiency-api/v1/accounts/groups/{groupId}
Operation to Get an Account for a Group.
- path: groupId: integer
- returns: GetAccountResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read

### PUT /service-efficiency-api/v1/accounts/groups/{groupId}
Operation to Update an Account for a Group.
- path: groupId: integer
- body: application/json object
- returns: UpdateAccountResponse
- auth: API key
- stability: experimental
- scopes: extended-services:write

### GET /service-efficiency-api/v1/accounts/users/{userId}
Operation to Get an Account for a User.
- path: userId: integer
- returns: GetAccountResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read

### PUT /service-efficiency-api/v1/accounts/users/{userId}
Operation to Update an Account for a User.
- path: userId: integer
- body: application/json object
- returns: UpdateAccountResponse
- auth: API key
- stability: experimental
- scopes: extended-services:write

### GET /service-efficiency-api/v1/billing_activities/groups/{groupId}
Operation to Get Billing Activities
- path: groupId: integer
- query: startYear: integer, startMonth: integer, endYear: integer, endMonth: integer
- returns: BillingActivitiesResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read

### GET /service-efficiency-api/v1/billing_activities/users/{userId}
Operation to Get Billing Activities
- path: userId: integer
- query: startYear: integer, startMonth: integer, endYear: integer, endMonth: integer
- returns: BillingActivitiesResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read

### GET /service-efficiency-api/v1/bills/groups/{groupId}
Operation to Get Billing Statement for group owned account.
- path: groupId: integer
- query: billId?: string, year?: integer, month?: integer, date?: integer, latest?: boolean
- returns: BillDetailsResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read

### GET /service-efficiency-api/v1/bills/users/{userId}
Operation to Get Billing Statement for user owned account.
- path: userId: integer
- query: billId?: string, year?: integer, month?: integer, date?: integer, latest?: boolean
- returns: BillDetailsResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read

### GET /service-efficiency-api/v1/eligibility/groups/{groupId}
Operation to Check the Eligibility of a Group.
- path: groupId: integer
- returns: CheckEligibilityResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read

### GET /service-efficiency-api/v1/eligibility/users/{userId}
Operation to Check the Eligibility of a User.
- path: userId: integer
- returns: CheckEligibilityResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read

### GET /service-efficiency-api/v1/is_allowed
Endpoint to return whether the current user can access the features in this API, optionally with a universe ID.
- query: universeId?: integer
- returns: boolean
- auth: API key
- stability: experimental
- scopes: extended-services:read

### GET /service-efficiency-api/v1/payment_profiles/groups/{groupId}/service_efficiency
Operation to Get the Service Efficiency Payment Method for a Group.
- path: groupId: integer
- returns: GetServiceEfficiencyPaymentMethodResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read

### PUT /service-efficiency-api/v1/payment_profiles/groups/{groupId}/service_efficiency
Operation to Set the Service Efficiency Payment Method for a Group.
- path: groupId: integer
- query: paymentProfileId: string, paymentProfileOwnerType: string
- returns: SetServiceEfficiencyPaymentMethodResponse
- auth: API key
- stability: experimental
- scopes: extended-services:write

### DELETE /service-efficiency-api/v1/payment_profiles/users/{userId}
Operation to Delete a Payment Profile for a User.
- path: userId: integer
- query: paymentProfileId: string
- returns: DeletePaymentProfileResponse
- auth: API key
- stability: experimental
- scopes: extended-services:write

### GET /service-efficiency-api/v1/payment_profiles/users/{userId}
Operation to List Payment Profiles of a User.
- path: userId: integer
- returns: ListPaymentProfilesResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read

### POST /service-efficiency-api/v1/payment_profiles/users/{userId}
Operation to Create Payment Profile for a User.
- path: userId: integer
- returns: CreatePaymentProfileResponse
- auth: API key
- stability: experimental
- scopes: extended-services:write

### GET /service-efficiency-api/v1/payment_profiles/users/{userId}/service_efficiency
Operation to Get the Service Efficiency Payment Method for a User.
- path: userId: integer
- returns: GetServiceEfficiencyPaymentMethodResponse
- auth: API key
- stability: experimental
- scopes: extended-services:read

### PUT /service-efficiency-api/v1/payment_profiles/users/{userId}/service_efficiency
Operation to Set the Service Efficiency Payment Method for a User.
- path: userId: integer
- query: paymentProfileId: string, paymentProfileOwnerType: string
- returns: SetServiceEfficiencyPaymentMethodResponse
- auth: API key
- stability: experimental
- scopes: extended-services:write

### POST /service-efficiency-api/v1/payments/groups/{groupId}
Operation to Submit a Manual Payment for a Group.
- path: groupId: integer
- body: application/json object
- returns: SubmitManualPaymentResponse
- auth: API key
- stability: experimental
- scopes: extended-services:write

### POST /service-efficiency-api/v1/payments/users/{userId}
Operation to Submit a Manual Payment for a User.
- path: userId: integer
- body: application/json object
- returns: SubmitManualPaymentResponse
- auth: API key
- stability: experimental
- scopes: extended-services:write

### GET https://inventory.roblox.com/v1/users/{userId}/can-view-inventory
Gets whether the specified user's inventory can be viewed.
- path: userId: integer
- returns: Roblox.Inventory.Api.Models.CanViewInventoryResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: user.inventory-item:read

### GET https://twostepverification.roblox.com/v1/users/{userId}/recovery-codes
Gets the current status of recovery codes for a user.
- path: userId: integer
- returns: Roblox.TwoStepVerification.Api.RecoveryCodesStatusResponse
- auth: API key
- stability: experimental
- scopes: user.two-step-verification:read
