# TestRazorpayTemplate Integration

This integration provides access to the TestRazorpayTemplate API with real endpoints.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in config.json
3. Run the integration:
   ```python
   from testrazorpaytemplate_integration import TestrazorpaytemplateIntegrationNode
   
   node = TestrazorpaytemplateIntegrationNode('node_id', {'api_token': 'your_token'})
   result = await node.execute(context)
   ```

## Available Operations

- **create_orders**: POST /v1/orders
- **get_orders**: GET /v1/orders/{order_id}
- **list_payments**: GET /v1/payments
- **create_customers**: POST /v1/customers

## Authentication

This integration uses API token authentication. Set your API key in the configuration.
