# Slack Integration Node

Comprehensive Slack API integration for workflow automation.

## Features

- **172 API Operations** - Full coverage of Slack API
- **Automatic Retries** - Built-in retry logic with exponential backoff
- **Type Safety** - Full type hints and validation
- **Error Handling** - Comprehensive error handling and logging
- **Examples** - Ready-to-use configuration examples

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure your API token:
```python
config = {
    "api_token": "your_slack_token",
    "operation": "your_operation",
    "timeout_seconds": 30
}
```

3. Use in your workflow:
```python
from slack_integration import SlackIntegrationNode

node = SlackIntegrationNode(config)
result = await node.execute(context)
```

## API Coverage

This integration supports 172 Slack API operations:

- **admin_apps_approve** - `POST /admin.apps.approve`
- **admin_apps_approved_list** - `GET /admin.apps.approved.list`
- **admin_apps_requests_list** - `GET /admin.apps.requests.list`
- **admin_apps_restrict** - `POST /admin.apps.restrict`
- **admin_apps_restricted_list** - `GET /admin.apps.restricted.list`
- **admin_conversations_archive** - `POST /admin.conversations.archive`
- **admin_conversations_convertToPrivate** - `POST /admin.conversations.convertToPrivate`
- **admin_conversations_create** - `POST /admin.conversations.create`
- **admin_conversations_delete** - `POST /admin.conversations.delete`
- **admin_conversations_disconnectShared** - `POST /admin.conversations.disconnectShared`
- **admin_conversations_ekm_listOriginalConnectedChannelInfo** - `GET /admin.conversations.ekm.listOriginalConnectedChannelInfo`
- **admin_conversations_getConversationPrefs** - `GET /admin.conversations.getConversationPrefs`
- **admin_conversations_getTeams** - `GET /admin.conversations.getTeams`
- **admin_conversations_invite** - `POST /admin.conversations.invite`
- **admin_conversations_rename** - `POST /admin.conversations.rename`
- **admin_conversations_restrictAccess_addGroup** - `POST /admin.conversations.restrictAccess.addGroup`
- **admin_conversations_restrictAccess_listGroups** - `GET /admin.conversations.restrictAccess.listGroups`
- **admin_conversations_restrictAccess_removeGroup** - `POST /admin.conversations.restrictAccess.removeGroup`
- **admin_conversations_search** - `GET /admin.conversations.search`
- **admin_conversations_setConversationPrefs** - `POST /admin.conversations.setConversationPrefs`
- And 152 more operations...

## Configuration

See `config.example.json` for a complete configuration example.

## Testing

Run the test suite:
```bash
python test_integration.py
```

Generated on 2025-08-06 11:43:26
