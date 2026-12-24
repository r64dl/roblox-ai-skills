# Commerce

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /commerce/v1/experiences/{experienceId}/commerce-products
List commerce products for an experience.
- path: experienceId: integer
- query: limit?: integer, cursor?: string
- returns: CommerceApi_Models_Responses_ListCommerceProductsResponse
- auth: API key
- stability: experimental
- scopes: universe.commerce-product:read

### POST /commerce/v1/experiences/{experienceId}/commerce-products
Create a commerce product for an experience.
- path: experienceId: integer
- body: application/json object
- returns: CommerceApi_Models_Responses_CreateCommerceProductResponse
- auth: API key
- stability: experimental
- scopes: universe.commerce-product:write

### GET /commerce/v1/experiences/{experienceId}/commerce-products/virtual-benefits/{assetId}
Get the details of a virtual benefit by asset id.
- path: experienceId: integer, assetId: string
- query: benefitType?: object
- returns: CommerceApi_Models_Responses_GetVirtualBenefitResponse
- auth: API key
- stability: experimental
- scopes: universe.commerce-product:read

### DELETE /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId}
Archive a commerce product for an experience.
- path: experienceId: integer, commerceProductId: string
- auth: API key
- stability: experimental
- scopes: universe.commerce-product:write

### PUT /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId}
Updates content on a draft commerce product.
- path: experienceId: integer, commerceProductId: string
- body: application/json object
- auth: API key
- stability: experimental
- scopes: universe.commerce-product:write

### POST /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId}/image
Updates image on a draft commerce product.
- path: experienceId: integer, commerceProductId: string
- body: multipart/form-data { UniverseId?: integer, CommerceProductId.Id?: integer, CommerceProductId.ExternalId?: string, ImageFile?: string }
- returns: CommerceApi_Models_Responses_UploadVirtualBenefitImageResponse
- auth: API key
- stability: experimental
- scopes: universe.commerce-product:write

### PUT /commerce/v1/experiences/{experienceId}/commerce-products/{commerceProductId}/status
Update the status of a commerce product for an experience.
- path: experienceId: integer, commerceProductId: string
- body: application/json object
- returns: CommerceApi_Models_Responses_UpdateCommerceProductResponse
- auth: API key
- stability: experimental
- scopes: universe.commerce-product:write
