# Test Platform Integration

This integration provides access to the Test Platform API with real endpoints.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in config.json
3. Run the integration:
   ```python
   from test platform_integration import Test PlatformIntegrationNode
   
   node = Test PlatformIntegrationNode('node_id', {'api_token': 'your_token'})
   result = await node.execute(context)
   ```

## Available Operations

- **list_items**: List all items
- **create_item**: Create new item

## Authentication

This integration uses API token authentication. Set your API key in the configuration.
