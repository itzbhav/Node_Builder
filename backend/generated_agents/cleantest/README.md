# CleanTest Integration

This integration provides access to the CleanTest API with real endpoints.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in config.json
3. Run the integration:
   ```python
   from cleantest_integration import CleantestIntegrationNode
   
   node = CleantestIntegrationNode('node_id', {'api_token': 'your_token'})
   result = await node.execute(context)
   ```

## Available Operations

- **list_orders**: Get all orders from the system
- **create_orders**: Create a new order in the system
- **list_payments**: List all payments

## Authentication

This integration uses API token authentication. Set your API key in the configuration.
