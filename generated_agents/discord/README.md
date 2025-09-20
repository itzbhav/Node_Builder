# Discord Integration Node

Comprehensive Discord API integration for workflow automation.

## Features

- **2 API Operations** - Full coverage of Discord API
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
    "api_token": "your_discord_token",
    "operation": "your_operation",
    "timeout_seconds": 30
}
```

3. Use in your workflow:
```python
from discord_integration import DiscordIntegrationNode

node = DiscordIntegrationNode(config)
result = await node.execute(context)
```

## API Coverage

This integration supports 2 Discord API operations:

- **send_message** - `POST /channels/{channel_id}/messages`
- **get_guild** - `GET /guilds/{guild_id}`

## Configuration

See `config.example.json` for a complete configuration example.

## Testing

Run the test suite:
```bash
python test_integration.py
```

Generated on 2025-08-07 07:42:19
