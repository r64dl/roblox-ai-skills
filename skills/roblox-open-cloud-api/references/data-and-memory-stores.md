# Data and memory stores

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### GET /cloud/v2/universes/{universe_id}/data-stores
List Data Stores
- path: universe_id: string
- query: maxPageSize?: integer, pageToken?: string, filter?: string, showDeleted?: boolean
- returns: ListDataStoresResponse
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.control:list

### DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}
Delete Data Store
- path: universe_id: string, data_store_id: string
- returns: DataStores.DataStore
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: universe-datastores.control:delete

### GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries
List Data Store Entries
- path: universe_id: string, data_store_id: string
- query: maxPageSize?: integer, pageToken?: string, filter?: string, showDeleted?: boolean
- returns: ListDataStoreEntriesResponse
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.objects:list

### POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries
Create Data Store Entry
- path: universe_id: string, data_store_id: string
- query: id: string
- body: application/json DataStoreEntry
- returns: DataStoreEntry
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.objects:create, universe-datastores.control:create

### DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}
Delete Data Store Entry
- path: universe_id: string, data_store_id: string, entry_id: string
- returns: Google.Protobuf.WellKnownTypes.Empty
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.objects:delete

### GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}
Get Data Store Entry
- path: universe_id: string, data_store_id: string, entry_id: string
- returns: DataStoreEntry
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.objects:read, universe-datastores.versions:read

### PATCH /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}
Update Data Store Entry
- path: universe_id: string, data_store_id: string, entry_id: string
- query: allowMissing?: boolean
- body: application/json DataStoreEntry
- returns: DataStoreEntry
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.objects:update, universe-datastores.control:create

### POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}:increment
Increment Data Store Entry
- path: universe_id: string, data_store_id: string, entry_id: string
- body: application/json IncrementDataStoreEntryRequest
- returns: DataStoreEntry
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.objects:create, universe-datastores.objects:update, universe-datastores.control:create

### GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/entries/{entry_id}:listRevisions
List Data Store Entry Revisions
- path: universe_id: string, data_store_id: string, entry_id: string
- query: maxPageSize?: integer, pageToken?: string, filter?: string
- returns: ListDataStoreEntryRevisionsResponse
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.versions:list

### GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries
List Data Store Entries
- path: universe_id: string, data_store_id: string, scope_id: string
- query: maxPageSize?: integer, pageToken?: string, filter?: string, showDeleted?: boolean
- returns: ListDataStoreEntriesResponse
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.objects:list

### POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries
Create Data Store Entry
- path: universe_id: string, data_store_id: string, scope_id: string
- query: id: string
- body: application/json DataStoreEntry
- returns: DataStoreEntry
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.objects:create, universe-datastores.control:create

### DELETE /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}
Delete Data Store Entry
- path: universe_id: string, data_store_id: string, scope_id: string, entry_id: string
- returns: Google.Protobuf.WellKnownTypes.Empty
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.objects:delete

### GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}
Get Data Store Entry
- path: universe_id: string, data_store_id: string, scope_id: string, entry_id: string
- returns: DataStoreEntry
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.objects:read, universe-datastores.versions:read

### PATCH /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}
Update Data Store Entry
- path: universe_id: string, data_store_id: string, scope_id: string, entry_id: string
- query: allowMissing?: boolean
- body: application/json DataStoreEntry
- returns: DataStoreEntry
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.objects:update, universe-datastores.control:create

### POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}:increment
Increment Data Store Entry
- path: universe_id: string, data_store_id: string, scope_id: string, entry_id: string
- body: application/json IncrementDataStoreEntryRequest
- returns: DataStoreEntry
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.objects:create, universe-datastores.objects:update, universe-datastores.control:create

### GET /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}:listRevisions
List Data Store Entry Revisions
- path: universe_id: string, data_store_id: string, scope_id: string, entry_id: string
- query: maxPageSize?: integer, pageToken?: string, filter?: string
- returns: ListDataStoreEntryRevisionsResponse
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.versions:list

### POST /cloud/v2/universes/{universe_id}/data-stores/{data_store_id}:undelete
Undelete Data Store
- path: universe_id: string, data_store_id: string
- body: application/json UndeleteDataStoreRequest
- returns: DataStores.DataStore
- auth: API key
- stability: beta
- scopes: universe-datastores.control:delete

### POST /cloud/v2/universes/{universe_id}/data-stores:snapshot
Snapshot Data Stores
- path: universe_id: string
- body: application/json SnapshotDataStoresRequest
- returns: SnapshotDataStoresResponse
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe-datastores.control:snapshot

### GET /cloud/v2/universes/{universe_id}/memory-store/operations/{operation_id}
Get Memory Store Flush Operation
- path: universe_id: integer, operation_id: string
- query: scope?: string
- returns: MemoryStoreFlushOperation
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: memory-store:get

### POST /cloud/v2/universes/{universe_id}/memory-store/queues/{queue_id}/items
Create Memory Store Queue Item
- path: universe_id: integer, queue_id: string
- body: application/json CreateMemoryStoreQueueItemRequest
- returns: MemoryStoreQueueItem
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: memory-store.queue:add

### POST /cloud/v2/universes/{universe_id}/memory-store/queues/{queue_id}/items:discard
Discard Memory Store Queue Items
- path: universe_id: integer, queue_id: string
- body: application/json DiscardMemoryStoreQueueItemsRequest
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: memory-store.queue:discard

### GET /cloud/v2/universes/{universe_id}/memory-store/queues/{queue_id}/items:read
Read Memory Store Queue Items
- path: universe_id: integer, queue_id: string
- query: count?: integer, allOrNothing?: boolean, invisibilityWindow?: string
- returns: ReadMemoryStoreQueueItemsResponse
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: memory-store.queue:dequeue

### GET /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items
List Memory Store Sorted Map Items
- path: universe_id: integer, sorted_map_id: string
- query: maxPageSize?: integer, pageToken?: string, orderBy?: string, filter?: string
- returns: ListMemoryStoreSortedMapItemsResponse
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: memory-store.sorted-map:read

### POST /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items
Create Memory Store Sorted Map Item
- path: universe_id: integer, sorted_map_id: string
- query: id: string
- body: application/json MemoryStoreSortedMapItem
- returns: MemoryStoreSortedMapItem
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: memory-store.sorted-map:write

### DELETE /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items/{item_id}
Delete Memory Store Sorted Map Item
- path: universe_id: integer, sorted_map_id: string, item_id: string
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: memory-store.sorted-map:write

### GET /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items/{item_id}
Get Memory Store Sorted Map Item
- path: universe_id: integer, sorted_map_id: string, item_id: string
- returns: MemoryStoreSortedMapItem
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: memory-store.sorted-map:read

### PATCH /cloud/v2/universes/{universe_id}/memory-store/sorted-maps/{sorted_map_id}/items/{item_id}
Update Memory Store Sorted Map Item
- path: universe_id: integer, sorted_map_id: string, item_id: string
- query: allowMissing?: boolean
- body: application/json MemoryStoreSortedMapItem
- returns: MemoryStoreSortedMapItem
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: memory-store.sorted-map:write

### POST /cloud/v2/universes/{universe_id}/memory-store:flush
Flush Memory Store
- path: universe_id: integer
- query: scope?: string
- returns: MemoryStoreFlushOperation
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: memory-store:flush

### GET /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries
List Ordered Data Store Entries
- path: universe_id: string, ordered_data_store_id: string, scope_id: string
- query: maxPageSize?: integer, pageToken?: string, orderBy?: string, filter?: string
- returns: ListOrderedDataStoreEntriesResponse
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe.ordered-data-store.scope.entry:read

### POST /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries
Create Ordered Data Store Entry
- path: universe_id: string, ordered_data_store_id: string, scope_id: string
- query: id: string
- body: application/json OrderedDataStoreEntry
- returns: OrderedDataStoreEntry
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe.ordered-data-store.scope.entry:write

### DELETE /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}
Delete Ordered Data Store Entry
- path: universe_id: string, ordered_data_store_id: string, scope_id: string, entry_id: string
- returns: Google.Protobuf.WellKnownTypes.Empty
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe.ordered-data-store.scope.entry:write

### GET /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}
Get Ordered Data Store Entry
- path: universe_id: string, ordered_data_store_id: string, scope_id: string, entry_id: string
- returns: OrderedDataStoreEntry
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe.ordered-data-store.scope.entry:read

### PATCH /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}
Update Ordered Data Store Entry
- path: universe_id: string, ordered_data_store_id: string, scope_id: string, entry_id: string
- query: allowMissing?: boolean
- body: application/json OrderedDataStoreEntry
- returns: OrderedDataStoreEntry
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe.ordered-data-store.scope.entry:write

### POST /cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}:increment
Increment Ordered Data Store Entry
- path: universe_id: string, ordered_data_store_id: string, scope_id: string, entry_id: string
- body: application/json IncrementOrderedDataStoreEntryRequest
- returns: OrderedDataStoreEntry
- auth: API key
- callable from HttpService in a game with an API key secret
- stability: stable
- scopes: universe.ordered-data-store.scope.entry:write

### GET /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items
List Keys
- path: universe: integer, hash-map: string
- query: maxPageSize?: integer, pageToken?: string
- returns: ListMemoryStoreHashMapItemsResponse
- auth: API key
- stability: experimental
- scopes: memory-store.hash-map:read

### POST /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items
Create Memory Store Hash Map Item
- path: universe: integer, hash-map: string
- query: id: string
- body: application/json MemoryStoreHashMapItem
- returns: MemoryStoreHashMapItem
- auth: API key
- stability: experimental
- scopes: memory-store.hash-map:write

### DELETE /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items/{item}
Delete Memory Store Hash Map Item
- path: universe: integer, hash-map: string, item: string
- auth: API key
- stability: experimental
- scopes: memory-store.hash-map:write

### GET /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items/{item}
Get Memory Store Hash Map Item
- path: universe: integer, hash-map: string, item: string
- returns: MemoryStoreHashMapItem
- auth: API key
- stability: experimental
- scopes: memory-store.hash-map:read

### PATCH /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items/{item}
Update Memory Store Hash Map Item
- path: universe: integer, hash-map: string, item: string
- query: allowMissing?: boolean
- body: application/json MemoryStoreHashMapItem
- returns: MemoryStoreHashMapItem
- auth: API key
- stability: experimental
- scopes: memory-store.hash-map:write

### POST /cloud/v2/universes/{universe}/memory-store/hash-maps/{hash-map}/items:batchGet
Batch Get Memory Store Hash Map Items
- path: universe: integer, hash-map: string
- body: application/json BatchGetMemoryStoreHashMapItemsRequest
- returns: BatchGetMemoryStoreHashMapItemsResponse
- auth: API key
- stability: experimental
- scopes: memory-store.hash-map:read

### GET /datastores/v1/universes/{universeId}/standard-datastores
List data stores in an experience
- path: universeId: integer
- query: cursor?: string, limit?: integer, prefix?: string
- returns: { data?: DataStore[], nextPageCursor?: string }
- auth: API key
- stability: beta
- scopes: universe-datastores.control:list

### GET /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries
List entries
- path: universeId: integer
- query: datastoreName?: string, scope?: string, allScopes?: boolean, prefix?: string, cursor?: string, limit?: integer
- returns: { keys?: string[], nextPageCursor?: string }
- auth: API key
- stability: beta
- scopes: universe-datastores.objects:list

### DELETE /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry
Delete entry.
- path: universeId: integer
- query: datastoreName?: string, entryKey?: string, scope?: string
- auth: API key
- stability: beta
- scopes: universe-datastores.objects:delete

### GET /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry
Get entry.
- path: universeId: integer
- query: datastoreName?: string, entryKey?: string, scope?: string
- returns: object
- auth: API key
- stability: beta
- scopes: universe-datastores.objects:read

### POST /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry
Set entry.
- path: universeId: integer
- query: datastoreName?: string, entryKey?: string, matchVersion?: string, exclusiveCreate?: boolean, scope?: string
- header: roblox-entry-attributes?: string, roblox-entry-userids?: string, content-md5?: string
- body: application/json string
- returns: EntryVersion
- auth: API key
- stability: beta
- scopes: universe-datastores.objects:update, universe-datastores.objects:create, universe-datastores.control:create

### POST /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry/increment
Increment entry
- path: universeId: integer
- query: datastoreName?: string, entryKey?: string, incrementBy?: integer, scope?: string
- header: roblox-entry-attributes?: string, roblox-entry-userids?: string
- returns: object
- auth: API key
- stability: beta
- scopes: universe-datastores.objects:update, universe-datastores.objects:create, universe-datastores.control:create

### GET /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry/versions
List entry versions
- path: universeId: integer
- query: datastoreName?: string, entryKey?: string, scope?: string, cursor?: string, startTime?: string, endTime?: string, sortOrder?: string, limit?: integer
- returns: EntryVersion
- auth: API key
- stability: beta
- scopes: universe-datastores.versions:list

### GET /datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry/versions/version
Get entry version.
- path: universeId: integer
- query: datastoreName?: string, entryKey?: string, versionId?: string, scope?: string
- returns: object
- auth: API key
- stability: beta
- scopes: universe-datastores.versions:read

### GET /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries
List Ordered Data Store Entries
- path: universeId: string, orderedDataStore: string, scope: string
- query: max_page_size?: integer, page_token?: string, order_by?: string, filter?: string
- returns: ListEntriesResponse
- auth: API key
- stability: beta
- scopes: universe.ordered-data-store.scope.entry:read

### POST /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries
Create Ordered Data Store Entry
- path: universeId: string, orderedDataStore: string, scope: string
- query: id: string
- body: application/json CreateEntryRequest
- returns: Entry
- auth: API key
- stability: beta
- scopes: universe.ordered-data-store.scope.entry:write

### DELETE /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries/{entry}
Delete Ordered Data Store Entry
- path: universeId: string, orderedDataStore: string, scope: string, entry: string
- auth: API key
- stability: beta
- scopes: universe.ordered-data-store.scope.entry:write

### GET /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries/{entry}
Get Ordered Data Store Entry
- path: universeId: string, orderedDataStore: string, scope: string, entry: string
- returns: Entry
- auth: API key
- stability: beta
- scopes: universe.ordered-data-store.scope.entry:read

### PATCH /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries/{entry}
Update Ordered Data Store Entry
- path: universeId: string, orderedDataStore: string, scope: string, entry: string
- query: allow_missing?: boolean
- body: application/json UpdateEntryRequest
- returns: Entry
- auth: API key
- stability: beta
- scopes: universe.ordered-data-store.scope.entry:write

### POST /ordered-data-stores/v1/universes/{universeId}/orderedDataStores/{orderedDataStore}/scopes/{scope}/entries/{entry}:increment
Increment Ordered Data Store Entry
- path: universeId: string, orderedDataStore: string, scope: string, entry: string
- body: application/json IncrementEntryRequest
- returns: Entry
- auth: API key
- stability: beta
- scopes: universe.ordered-data-store.scope.entry:write
