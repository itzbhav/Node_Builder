# TestFix Integration

This integration provides access to the TestFix API with real endpoints.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in config.json
3. Run the integration:
   ```python
   from testfix_integration import TestfixIntegrationNode
   
   node = TestfixIntegrationNode('node_id', {'api_token': 'your_token'})
   result = await node.execute(context)
   ```

## Available Operations

- **list_items**: GET /api/v1/items
- **create_items**: POST /api/v1/items
- **get_items**: GET /api/v1/items/{id}

## Authentication

This integration uses API token authentication. Set your API key in the configuration.
