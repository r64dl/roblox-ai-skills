# Thumbnails

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET https://thumbnailsresizer.roblox.com/v1/resize/{hash}/{width}/{height}/{type}/{format}/{filterType}
Resizes larger thumbnails to specified size and format
- path: hash: string, width: integer, height: integer, type: string, format: string
- query: filterType: string, shouldModify?: boolean
- auth: none listed

### GET https://thumbnailsresizer.roblox.com/v1/secureresize/{thumbPrint}/{hash}/{width}/{height}/{type}/{format}/{filterType}
Decrypts and Resizes larger thumbnails to specified size and format
- path: thumbPrint: string, hash: string, width: integer, height: integer, type: string, format: string
- query: filterType?: string
- auth: none listed

### GET https://thumbnails.roblox.com/v1/users/outfit-3d
Get 3d object for an outfit
- query: outfitId: integer
- auth: API key, OAuth 2.0
- stability: beta
- scopes: thumbnail:read
