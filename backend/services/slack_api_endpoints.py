"""
Slack API Endpoints Knowledge Base
====================================
Known Slack API endpoints with proper patterns
"""

# Real Slack API endpoints follow these patterns:
# - /api/METHOD.action (e.g., /api/chat.postMessage)
# - /oauth/v2/METHOD
# - /scim/v2/RESOURCE

SLACK_API_METHODS = [
    # Conversations API
    "/api/conversations.list",
    "/api/conversations.create",
    "/api/conversations.info",
    "/api/conversations.members",
    "/api/conversations.join",
    "/api/conversations.leave",
    "/api/conversations.archive",
    "/api/conversations.unarchive",
    "/api/conversations.close",
    "/api/conversations.history",
    "/api/conversations.replies",
    "/api/conversations.setPurpose",
    "/api/conversations.setTopic",
    "/api/conversations.rename",
    "/api/conversations.invite",
    "/api/conversations.kick",
    "/api/conversations.mark",
    
    # Chat API
    "/api/chat.postMessage",
    "/api/chat.postEphemeral",
    "/api/chat.update",
    "/api/chat.delete",
    "/api/chat.meMessage",
    "/api/chat.getPermalink",
    "/api/chat.scheduleMessage",
    "/api/chat.deleteScheduledMessage",
    "/api/chat.scheduledMessages.list",
    
    # Users API
    "/api/users.list",
    "/api/users.info",
    "/api/users.identity",
    "/api/users.setPresence",
    "/api/users.getPresence",
    "/api/users.profile.get",
    "/api/users.profile.set",
    "/api/users.lookupByEmail",
    "/api/users.setPhoto",
    "/api/users.deletePhoto",
    
    # Channels API (legacy, but still supported)
    "/api/channels.list",
    "/api/channels.info",
    "/api/channels.create",
    "/api/channels.join",
    "/api/channels.leave",
    "/api/channels.archive",
    "/api/channels.unarchive",
    "/api/channels.history",
    "/api/channels.mark",
    "/api/channels.rename",
    "/api/channels.setPurpose",
    "/api/channels.setTopic",
    "/api/channels.invite",
    "/api/channels.kick",
    
    # Files API
    "/api/files.upload",
    "/api/files.list",
    "/api/files.info",
    "/api/files.delete",
    "/api/files.revokePublicURL",
    "/api/files.sharedPublicURL",
    "/api/files.comments.add",
    "/api/files.comments.delete",
    "/api/files.comments.edit",
    
    # Reactions API
    "/api/reactions.add",
    "/api/reactions.get",
    "/api/reactions.list",
    "/api/reactions.remove",
    
    # Pins API
    "/api/pins.add",
    "/api/pins.list",
    "/api/pins.remove",
    
    # Stars API
    "/api/stars.add",
    "/api/stars.list",
    "/api/stars.remove",
    
    # Team API
    "/api/team.info",
    "/api/team.accessLogs",
    "/api/team.billableInfo",
    "/api/team.integrationLogs",
    "/api/team.profile.get",
    
    # Auth API
    "/api/auth.test",
    "/api/auth.revoke",
    
    # OAuth API
    "/oauth/v2/authorize",
    "/oauth/v2/access",
    "/api/oauth.v2.access",
    "/api/oauth.v2.exchange",
    
    # Apps API
    "/api/apps.permissions.info",
    "/api/apps.permissions.request",
    "/api/apps.permissions.resources.list",
    "/api/apps.permissions.scopes.list",
    "/api/apps.permissions.users.list",
    "/api/apps.permissions.users.request",
    "/api/apps.uninstall",
    
    # Bots API
    "/api/bots.info",
    
    # Calls API
    "/api/calls.add",
    "/api/calls.end",
    "/api/calls.info",
    "/api/calls.update",
    "/api/calls.participants.add",
    "/api/calls.participants.remove",
    
    # DND (Do Not Disturb) API
    "/api/dnd.endDnd",
    "/api/dnd.endSnooze",
    "/api/dnd.info",
    "/api/dnd.setSnooze",
    "/api/dnd.teamInfo",
    
    # Emoji API
    "/api/emoji.list",
    
    # Groups API (legacy)
    "/api/groups.list",
    "/api/groups.info",
    "/api/groups.create",
    "/api/groups.createChild",
    "/api/groups.history",
    "/api/groups.invite",
    "/api/groups.kick",
    "/api/groups.leave",
    "/api/groups.mark",
    "/api/groups.open",
    "/api/groups.rename",
    "/api/groups.replies",
    "/api/groups.setPurpose",
    "/api/groups.setTopic",
    "/api/groups.unarchive",
    
    # IM API (Direct Messages)
    "/api/im.list",
    "/api/im.open",
    "/api/im.close",
    "/api/im.history",
    "/api/im.mark",
    "/api/im.replies",
    
    # MPIM API (Multi-party Direct Messages)
    "/api/mpim.list",
    "/api/mpim.open",
    "/api/mpim.close",
    "/api/mpim.history",
    "/api/mpim.mark",
    "/api/mpim.replies",
    
    # Reminders API
    "/api/reminders.add",
    "/api/reminders.complete",
    "/api/reminders.delete",
    "/api/reminders.info",
    "/api/reminders.list",
    
    # RTM API
    "/api/rtm.connect",
    "/api/rtm.start",
    
    # Search API
    "/api/search.all",
    "/api/search.files",
    "/api/search.messages",
    
    # Usergroups API
    "/api/usergroups.create",
    "/api/usergroups.disable",
    "/api/usergroups.enable",
    "/api/usergroups.list",
    "/api/usergroups.update",
    "/api/usergroups.users.list",
    "/api/usergroups.users.update",
    
    # Views API
    "/api/views.open",
    "/api/views.push",
    "/api/views.update",
    "/api/views.publish",
    
    # Workflows API
    "/api/workflows.stepCompleted",
    "/api/workflows.stepFailed",
    "/api/workflows.updateStep",
    
    # Admin APIs
    "/api/admin.apps.approve",
    "/api/admin.apps.restrict",
    "/api/admin.apps.approved.list",
    "/api/admin.apps.restricted.list",
    "/api/admin.apps.requests.list",
    "/api/admin.conversations.create",
    "/api/admin.conversations.delete",
    "/api/admin.conversations.invite",
    "/api/admin.conversations.archive",
    "/api/admin.conversations.unarchive",
    "/api/admin.conversations.rename",
    "/api/admin.conversations.search",
    "/api/admin.conversations.setConversationPrefs",
    "/api/admin.conversations.getConversationPrefs",
    "/api/admin.conversations.setTeams",
    "/api/admin.conversations.getTeams",
    "/api/admin.emoji.add",
    "/api/admin.emoji.addAlias",
    "/api/admin.emoji.list",
    "/api/admin.emoji.remove",
    "/api/admin.emoji.rename",
    "/api/admin.inviteRequests.approve",
    "/api/admin.inviteRequests.deny",
    "/api/admin.inviteRequests.list",
    "/api/admin.inviteRequests.approved.list",
    "/api/admin.inviteRequests.denied.list",
    "/api/admin.teams.admins.list",
    "/api/admin.teams.create",
    "/api/admin.teams.list",
    "/api/admin.teams.owners.list",
    "/api/admin.teams.settings.info",
    "/api/admin.teams.settings.setDefaultChannels",
    "/api/admin.teams.settings.setDescription",
    "/api/admin.teams.settings.setDiscoverability",
    "/api/admin.teams.settings.setIcon",
    "/api/admin.teams.settings.setName",
    "/api/admin.users.assign",
    "/api/admin.users.invite",
    "/api/admin.users.list",
    "/api/admin.users.remove",
    "/api/admin.users.session.reset",
    "/api/admin.users.setAdmin",
    "/api/admin.users.setExpiration",
    "/api/admin.users.setOwner",
    "/api/admin.users.setRegular",
]

def is_valid_slack_endpoint(path: str) -> bool:
    """Check if a path is a valid Slack API endpoint"""
    if not path:
        return False
    
    # Check against known endpoints
    if path in SLACK_API_METHODS:
        return True
    
    # Check patterns for Slack APIs
    import re
    slack_patterns = [
        r'^/api/[\w.]+$',  # /api/method.action
        r'^/oauth/v2/[\w]+$',  # OAuth endpoints
        r'^/scim/v2/[\w/]+$',  # SCIM endpoints
        r'^/services/[\w/]+$',  # Service endpoints
    ]
    
    return any(re.match(pattern, path) for pattern in slack_patterns)

def get_slack_endpoints():
    """Get all known Slack API endpoints"""
    return SLACK_API_METHODS