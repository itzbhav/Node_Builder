# testplatform Integration

This integration provides access to the testplatform API with real endpoints.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in `config.json`

3. Run the integration:
   ```python
   from testplatform_integration import TestplatformIntegrationNode
   
   node = TestplatformIntegrationNode()
   result = await node.execute(context)
   ```

## Available Operations

- **Send Message**: API operation

## Authentication

This integration uses API token authentication. Set your API key in the configuration.
