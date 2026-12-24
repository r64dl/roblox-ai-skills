# Generative AI

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### POST /cloud/v2/universes/{universe_id}:translateText
Translate Text
- path: universe_id: string
- body: application/json TranslateTextRequest
- returns: TranslateTextResponse
- auth: API key
- stability: beta
- scopes: universe:write

### POST /material-generation/v2/generate-material-async
Generates a material
- body: application/json object
- returns: GenerateMaterialOperationResponse
- auth: API key
- stability: experimental
- scopes: asset-generation:write

### POST /material-generation/v2/get-generated-material
- body: application/json object
- returns: GetGenerateMaterialOperationResponse
- auth: API key
- stability: experimental
- scopes: asset-generation:read

### POST /material-generation/v2/get-uploaded-material
Gets the upload status of operation
- body: application/json object
- returns: GetUploadMaterialAsyncResponse
- auth: API key
- stability: experimental
- scopes: asset-generation:read

### POST /material-generation/v2/upload-material-async
Uploads a material asynchronously
- body: application/json object
- returns: UploadMaterialAsyncResponse
- auth: API key
- stability: experimental
- scopes: asset-generation:write
