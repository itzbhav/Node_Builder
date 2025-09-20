# slack Integration

This integration provides access to the slack API with real endpoints.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in `config.json`

3. Run the integration:
   ```python
   from slack_integration import SlackIntegrationNode
   
   node = SlackIntegrationNode()
   result = await node.execute(context)
   ```

## Available Operations

- **conversations_list**: List conversations
- **conversations_create**: Create conversations
- **conversations_info**: Info conversations
- **conversations_members**: Members conversations
- **conversations_join**: Join conversations
- **conversations_leave**: Leave conversations
- **conversations_archive**: Archive conversations
- **conversations_unarchive**: Unarchive conversations
- **conversations_close**: Close conversations
- **conversations_history**: History conversations

## Authentication

This integration uses API token authentication. Set your API key in the configuration.
