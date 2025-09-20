# CleanExample Integration

This integration provides access to the CleanExample API with real endpoints.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in config.json
3. Run the integration:
   ```python
   from cleanexample_integration import CleanexampleIntegrationNode
   
   node = CleanexampleIntegrationNode('node_id', {'api_token': 'your_token'})
   result = await node.execute(context)
   ```

## Available Operations

- **list_orders**: list_orders operation
- **create_orders**: create_orders operation
- **list_payments**: list_payments operation
- **list_customers**: list_customers operation

## Authentication

This integration uses API token authentication. Set your API key in the configuration.
