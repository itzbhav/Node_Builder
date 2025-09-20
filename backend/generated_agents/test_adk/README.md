# test Integration

This integration provides access to the test API with real endpoints.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in `config.json`

3. Run the integration:
   ```python
   from test_integration import TestIntegrationNode
   
   node = TestIntegrationNode()
   result = await node.execute(context)
   ```

## Available Operations

- **Test**: API operation

## Authentication

This integration uses API token authentication. Set your API key in the configuration.
