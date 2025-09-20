# Zoho Books Integration

This integration provides access to the Zoho Books API.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in `config.json`

3. Run the integration:
   ```python
   from zoho books_integration import Zoho BooksIntegrationNode
   
   node = Zoho BooksIntegrationNode()
   result = await node.execute({"data": {}})
   ```

## Available Operations

Check the OPERATIONS dictionary in the integration code for all available endpoints.

## Authentication

This integration uses API key authentication. Set your API key in the configuration.
