# Groups

Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.

### POST /cloud-authentication/v1/canUseApiKeys
Checks whether the current user can create and use API keys under the group.
- body: application/json object
- returns: CanUseApiKeysResponse
- auth: API key
- stability: experimental
- scopes: group.permission:read

### GET /cloud/v2/groups/{group_id}
Get Group
- path: group_id: string
- returns: Group
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta

### GET /cloud/v2/groups/{group_id}/forum-categories
List Group Forum Categories
- path: group_id: string
- query: maxPageSize?: integer, pageToken?: string, filter?: string
- returns: ListGroupForumCategoriesResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: group-forum:read, group-forum:read

### GET /cloud/v2/groups/{group_id}/forum-categories/{forum_category_id}/posts
List Group Forum Posts
- path: group_id: string, forum_category_id: string
- query: maxPageSize?: integer, pageToken?: string, filter?: string, view?: string
- returns: ListGroupForumPostsResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: group-forum:read, group-forum:read

### GET /cloud/v2/groups/{group_id}/forum-categories/{forum_category_id}/posts/{post_id}/comments
List Group Forum Comments
- path: group_id: string, forum_category_id: string, post_id: string
- query: maxPageSize?: integer, pageToken?: string, filter?: string
- returns: ListGroupForumCommentsResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: group-forum:read, group-forum:read

### GET /cloud/v2/groups/{group_id}/join-requests
List Group Join Requests
- path: group_id: string
- query: maxPageSize?: integer, pageToken?: string, filter?: string
- returns: ListGroupJoinRequestsResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: group:read, group:read

### POST /cloud/v2/groups/{group_id}/join-requests/{join_request_id}:accept
Accept Group Join Request
- path: group_id: string, join_request_id: string
- body: application/json AcceptGroupJoinRequestRequest
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: group:write, group:write

### POST /cloud/v2/groups/{group_id}/join-requests/{join_request_id}:decline
Decline Group Join Request
- path: group_id: string, join_request_id: string
- body: application/json DeclineGroupJoinRequestRequest
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: group:write, group:write

### GET /cloud/v2/groups/{group_id}/memberships
List Group Memberships
- path: group_id: string
- query: maxPageSize?: integer, pageToken?: string, filter?: string
- returns: ListGroupMembershipsResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta

### PATCH /cloud/v2/groups/{group_id}/memberships/{membership_id}
Update Group Membership
- path: group_id: string, membership_id: string
- body: application/json GroupMembership
- returns: GroupMembership
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: group:write, group:write

### POST /cloud/v2/groups/{group_id}/memberships/{membership_id}:assignRole
Assign Role Group Membership
- path: group_id: string, membership_id: string
- body: application/json AssignRoleGroupMembershipRequest
- returns: GroupMembership
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: group:write, group:write

### POST /cloud/v2/groups/{group_id}/memberships/{membership_id}:unassignRole
Unassign Role Group Membership
- path: group_id: string, membership_id: string
- body: application/json UnassignRoleGroupMembershipRequest
- returns: GroupMembership
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: group:write, group:write

### GET /cloud/v2/groups/{group_id}/roles
List Group Roles
- path: group_id: string
- query: maxPageSize?: integer, pageToken?: string
- returns: ListGroupRolesResponse
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: group:read

### GET /cloud/v2/groups/{group_id}/roles/{role_id}
Get Group Role
- path: group_id: string, role_id: string
- returns: GroupRole
- auth: API key, OAuth 2.0
- callable from HttpService in a game with an API key secret
- stability: beta
- scopes: group:read

### GET /legacy-develop/v1/user/groups/canmanage
Gets a list of Groups that a user can manage.
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Api.Develop.Models.GroupModel_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-group:manage

### POST /legacy-groups/v1/groups/policies
Gets group policy info used for compliance.
- body: application/json Roblox.Groups.Api.GroupPolicyRequest
- returns: Roblox.Groups.Api.GroupPoliciesResponse
- auth: API key, OAuth 2.0
- scopes: legacy-group:manage

### GET /legacy-groups/v1/groups/{groupId}/audit-log
List Group Audit Log Entries
- path: groupId: integer
- query: actionType?: string, userId?: integer, limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Groups.Api.GroupAuditLogPageResponse_Roblox.Groups.Api.Models.Response.GroupAuditLogResponseItem_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-group:manage

### PATCH /legacy-groups/v1/groups/{groupId}/description
Update Group Description
- path: groupId: integer
- body: application/json Roblox.Groups.Api.UpdateGroupDescriptionRequest
- returns: Roblox.Groups.Api.GroupDescriptionResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-group:manage

### PATCH /legacy-groups/v1/groups/{groupId}/notification-preference
Updates the group's settings
- path: groupId: integer
- body: application/json Roblox.Groups.Api.UpdateGroupNotificationPreferenceRequest
- returns: integer
- auth: API key, OAuth 2.0
- scopes: legacy-user:manage

### GET /legacy-groups/v1/groups/{groupId}/settings
Get Group Settings
- path: groupId: integer
- returns: Roblox.Groups.Api.GroupSettingsResponse
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-group:manage

### PATCH /legacy-groups/v1/groups/{groupId}/settings
Updates the group's settings
- path: groupId: integer
- body: application/json Roblox.Groups.Api.UpdateGroupSettingsRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key, OAuth 2.0
- scopes: legacy-group:manage

### GET /legacy-groups/v1/user/groups/pending
List Pending Group Join Requests
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Groups.Api.GroupDetailResponse_
- auth: API key, OAuth 2.0
- stability: experimental
- scopes: legacy-group:manage

### POST /ownership-transfer/v1/transfers/cancel
- body: application/json object
- returns: boolean
- auth: API key
- stability: experimental
- scopes: ownership-transfer:write

### POST /ownership-transfer/v1/transfers/invalidTargets
Returns a list of creators that should be excluded as possible targets for a transfer for the given resource due to having been denied too recently
- body: application/json object
- returns: ListInvalidTargetsResponse
- auth: API key
- stability: experimental
- scopes: ownership-transfer:read

### POST /ownership-transfer/v1/transfers/reject
- body: application/json object
- returns: boolean
- auth: API key
- stability: experimental
- scopes: ownership-transfer:write

### POST /ownership-transfer/v1/transfers/resource
- body: application/json object
- returns: Hold
- auth: API key
- stability: experimental
- scopes: ownership-transfer:read

### GET /ownership-transfer/v1/transfers/resource/group/{groupId}/eligibility
- path: groupId: integer
- returns: object
- auth: API key
- stability: experimental
- scopes: ownership-transfer:read

### GET /ownership-transfer/v1/users/permissibleGroups
List of group ids that this user has granular publish for
- returns: integer[]
- auth: API key
- stability: experimental
- scopes: ownership-transfer:read

### GET https://thumbnails.roblox.com/v1/groups/icons
Fetches thumbnail URLs for a list of groups. Ids that do not correspond to groups will be filtered out.
- query: groupIds: integer[], size?: string, format?: string, isCircular?: boolean
- auth: none listed
- stability: stable

### GET https://groups.roblox.com/v1/groups/{groupId}/announcements
List Group Announcements
- path: groupId: integer
- query: announcementIds: string[], contentFormat?: string, limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Groups.Api.AnnouncementResponseModel_
- auth: API key
- stability: experimental
- scopes: group.announcement:read

### POST https://groups.roblox.com/v1/groups/{groupId}/announcements/drafts
Create Group Announcement Draft
- path: groupId: integer
- body: application/json Roblox.Groups.Api.CreateAnnouncementDraftRequest
- returns: Roblox.Groups.Api.AnnouncementDraftResponseModel
- auth: API key
- stability: experimental
- scopes: group.announcement:write

### POST https://groups.roblox.com/v1/groups/{groupId}/announcements/drafts/{draftId}/publish
Publish Group Announcement Draft
- path: groupId: integer, draftId: string
- query: sendNotifications: boolean
- returns: Roblox.Groups.Api.AnnouncementResponseModel
- auth: API key
- stability: experimental
- scopes: group.announcement:write

### DELETE https://groups.roblox.com/v1/groups/{groupId}/announcements/{announcementId}
Delete Group Announcement
- path: groupId: integer, announcementId: string
- auth: API key
- stability: experimental
- scopes: group.announcement:write

### PATCH https://groups.roblox.com/v1/groups/{groupId}/announcements/{announcementId}
Update Group Announcement
- path: groupId: integer, announcementId: string
- body: application/json Roblox.Groups.Api.UpdateAnnouncementRequest
- returns: Roblox.Groups.Api.UpdateAnnouncementResponseModel
- auth: API key
- stability: experimental
- scopes: group.announcement:write

### GET https://groups.roblox.com/v1/groups/{groupId}/audit-log
List Group Audit Log Entries
- path: groupId: integer
- query: actionType?: string, userId?: integer, limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Groups.Api.GroupAuditLogPageResponse_Roblox.Groups.Api.Models.Response.GroupAuditLogResponseItem_
- auth: API key
- stability: experimental
- scopes: group.audit-log:read

### PATCH https://groups.roblox.com/v1/groups/{groupId}/description
Update Group Description
- path: groupId: integer
- body: application/json Roblox.Groups.Api.UpdateGroupDescriptionRequest
- returns: Roblox.Groups.Api.GroupDescriptionResponse
- auth: API key
- stability: experimental
- scopes: group.profile:write

### GET https://groups.roblox.com/v1/groups/{groupId}/roles
List Group Roles
- path: groupId: integer
- query: includePrivate: boolean
- returns: Roblox.Groups.Api.GroupAllRolesResponse
- auth: API key
- stability: experimental
- scopes: group.role:read

### DELETE https://groups.roblox.com/v1/groups/{groupId}/roles/{roleId}/users/{userId}
Remove Role from Group Member
- path: groupId: integer, roleId: integer, userId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: group.membership:write

### POST https://groups.roblox.com/v1/groups/{groupId}/rolesets/create
Create Group Role
- path: groupId: integer
- body: application/json Roblox.Groups.Api.Models.Request.CreateRoleSetRequest
- returns: Roblox.Groups.Api.GroupRoleResponse
- auth: API key
- stability: experimental
- scopes: group.role:write

### DELETE https://groups.roblox.com/v1/groups/{groupId}/rolesets/{rolesetId}
Delete Group Role
- path: groupId: integer, rolesetId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: group.role:write

### PATCH https://groups.roblox.com/v1/groups/{groupId}/rolesets/{rolesetId}
Update Group Role
- path: groupId: integer, rolesetId: integer
- body: application/json Roblox.Groups.Api.Models.Request.UpdateRoleSetRequest
- returns: Roblox.Groups.Api.GroupRoleResponse
- auth: API key
- stability: experimental
- scopes: group.role:write

### GET https://groups.roblox.com/v1/groups/{groupId}/settings
Get Group Settings
- path: groupId: integer
- returns: Roblox.Groups.Api.GroupSettingsResponse
- auth: API key
- stability: experimental
- scopes: group.setting:read

### GET https://groups.roblox.com/v1/groups/{groupId}/social-links
List Group Social Links
- path: groupId: integer
- returns: Roblox.Groups.Api.GetSocialLinkResponse
- auth: API key
- stability: experimental
- scopes: group.social-link:read

### POST https://groups.roblox.com/v1/groups/{groupId}/social-links
Create Group Social Link
- path: groupId: integer
- body: application/json Roblox.Groups.Api.SocialLinkRequest
- returns: Roblox.Groups.Api.SocialLinkResponse
- auth: API key
- stability: experimental
- scopes: group.social-link:write

### DELETE https://groups.roblox.com/v1/groups/{groupId}/social-links/{socialLinkId}
Delete Group Social Link
- path: groupId: integer, socialLinkId: integer
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: group.social-link:write

### PATCH https://groups.roblox.com/v1/groups/{groupId}/social-links/{socialLinkId}
Update Group Social Link
- path: groupId: integer, socialLinkId: integer
- body: application/json Roblox.Groups.Api.SocialLinkRequest
- returns: Roblox.Web.WebAPI.ApiEmptyResponseModel
- auth: API key
- stability: experimental
- scopes: group.social-link:write

### GET https://groups.roblox.com/v1/roles
Get Group Roles by ID
- query: ids: integer[], includePrivate: boolean
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Groups.Api.GroupRoleDetailResponse_
- auth: API key
- stability: experimental
- scopes: group.role:read

### GET https://groups.roblox.com/v1/universes/{universeId}/payouts
Gets recurring payouts for a group-owned universe.
- path: universeId: integer
- returns: PublicAllGroupUniversePayoutsResponseModel
- auth: API key
- stability: beta
- scopes: group.payout:read

### GET https://groups.roblox.com/v2/groups
Get Groups by ID
- query: groupIds: integer[]
- returns: Roblox.Web.WebAPI.Models.ApiArrayResponse_Roblox.Web.Responses.Groups.GroupResponseV2_
- auth: API key
- stability: experimental
- scopes: group.profile:read

### GET https://groups.roblox.com/v2/groups/{entityId}/permissions/resolved
Get Resolved Permissions
- path: entityId: string
- query: groupId: integer
- returns: Roblox.Groups.Api.ResolvedPermissionsForEntityResponse
- auth: API key
- stability: experimental
- scopes: group.permission:read

### GET https://groups.roblox.com/v2/groups/{groupId}/invitations
List open invitations to a group
- path: groupId: integer
- query: Cursor?: string, Limit?: integer, SortOrder?: OrganizationsServiceApi.SortOrder
- returns: GroupInvitationCursorPageResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: group:read

### DELETE https://groups.roblox.com/v2/groups/{groupId}/invitations/{invitationId}
Revoke an invitation to a group (member manager)
- path: groupId: integer, invitationId: integer
- returns: SuccessResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: group:write

### GET https://groups.roblox.com/v2/groups/{groupId}/invitations/{invitationId}
Get an invitation to a group
- path: groupId: integer, invitationId: integer
- returns: GroupInvitation
- auth: API key, OAuth 2.0
- stability: beta
- scopes: group:read

### PATCH https://groups.roblox.com/v2/groups/{groupId}/invitations/{invitationId}
Accept or decline an invitation to a group (recipient)
- path: groupId: integer, invitationId: integer
- body: application/json UpdateGroupInvitationRequestModel
- returns: SuccessResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: group:write

### GET https://groups.roblox.com/v2/groups/{groupId}/permissions/resolved
Get Resolved Permissions
- path: groupId: integer
- query: entityType: string, entityId: string
- returns: Roblox.Groups.Api.ResolvedPermissionsForEntityResponse
- auth: API key
- stability: experimental
- scopes: group.permission:read

### GET https://groups.roblox.com/v2/groups/{groupId}/roles/{roleId}/invitations
List open invitations to a group that grant a role
- path: groupId: integer, roleId: integer
- query: Cursor?: string, Limit?: integer, SortOrder?: OrganizationsServiceApi.SortOrder
- returns: GroupInvitationCursorPageResponse
- auth: API key, OAuth 2.0
- stability: beta
- scopes: group:read

### GET https://groups.roblox.com/v2/groups/{groupId}/roles/{roleId}/permissions
Get Group Role Permissions
- path: groupId: integer, roleId: integer
- query: entityType: string, entityId: string
- returns: Roblox.Groups.Api.RolePermissionsForEntityResponse
- auth: API key
- stability: experimental
- scopes: group.permission:read

### GET https://groups.roblox.com/v2/groups/{groupId}/roles/{roleId}/permissions/{entityType}/{entityId}
Get Group Role Permissions
- path: groupId: integer, roleId: integer, entityType: string, entityId: string
- returns: Roblox.Groups.Api.RolePermissionsForEntityResponse
- auth: API key
- stability: experimental
- scopes: group.permission:read

### GET https://groups.roblox.com/v2/groups/{groupId}/users/search
Search Group Members
- path: groupId: integer
- query: query: string, limit: integer, cursor: string, includeRoles?: boolean, includePrivate?: boolean
- returns: Roblox.Groups.Api.Models.Response.ApiSearchPageResponse_Roblox.Groups.Api.UserGroupRolesResponse_
- auth: API key
- stability: experimental
- scopes: group.membership:read

### GET https://groups.roblox.com/v2/groups/{groupId}/users/{userId}/invitation
Get the open invitation to a group for a user
- path: groupId: integer, userId: integer
- returns: GroupInvitation
- auth: API key, OAuth 2.0
- stability: beta
- scopes: group:read

### GET https://groups.roblox.com/v2/groups/{groupId}/{entityType}/permissions/resolved
List Resolved Permissions for Group Roles
- path: groupId: integer, entityType: string
- query: limit?: integer, cursor?: string, sortOrder?: string
- returns: Roblox.Web.WebAPI.Models.ApiPageResponse_Roblox.Groups.Api.Models.Response.ResolvedPermissionsForEntityPageItemResponse_
- auth: API key
- stability: experimental
- scopes: group.permission:read

### GET https://groups.roblox.com/v2/groups/{groupId}/{entityType}/{entityId}/permissions/resolved
Get Resolved Permissions
- path: groupId: integer, entityType: string, entityId: string
- returns: Roblox.Groups.Api.ResolvedPermissionsForEntityResponse
- auth: API key
- stability: experimental
- scopes: group.permission:read
