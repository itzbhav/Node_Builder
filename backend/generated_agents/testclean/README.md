# TestClean Integration

This integration provides access to the TestClean API with real endpoints.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in config.json
3. Run the integration:
   ```python
   from testclean_integration import TestcleanIntegrationNode
   
   node = TestcleanIntegrationNode('node_id', {'api_token': 'your_token'})
   result = await node.execute(context)
   ```

## Available Operations

- **list_orders**: List orders
- **create_orders**: Create order

## Authentication

This integration uses API token authentication. Set your API key in the configuration.
