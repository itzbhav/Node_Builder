# Notion Integration

This integration provides access to the Notion API with real endpoints.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in config.json
3. Run the integration:
   ```python
   from notion_integration import NotionIntegrationNode
   
   node = NotionIntegrationNode('node_id', {'api_token': 'your_token'})
   result = await node.execute(context)
   ```

## Available Operations

- **list_users**: List all users. This operation uses GET method on endpoint /api/v1/users. Optional parameters: page_size, start_cursor. Category: Read Operations. Use pagination parameters for large result sets
- **get_user**: Get a single user. This operation uses GET method on endpoint /api/v1/users/{id}. Required parameters: id. Category: Read Operations
- **create_user**: Create a new user. This operation uses POST method on endpoint /api/v1/users. Optional parameters: properties. Category: Create Operations. Ensure all required fields are provided in the request body
- **update_user**: Update a user. This operation uses PUT method on endpoint /api/v1/users/{id}. Required parameters: id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body
- **update_user_partial**: Update a user partially. This operation uses PATCH method on endpoint /api/v1/users/{id}. Required parameters: id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body
- **delete_user**: Delete a user. This operation uses DELETE method on endpoint /api/v1/users/{id}. Required parameters: id. Category: Delete Operations. This action cannot be undone - use with caution
- **activate_user**: Activate a user. This operation uses POST method on endpoint /api/v1/users/{id}/activate. Required parameters: id. Category: General Operations
- **deactivate_user**: Deactivate a user. This operation uses POST method on endpoint /api/v1/users/{id}/deactivate. Required parameters: id. Category: General Operations
- **list_organizations**: List all organizations. This operation uses GET method on endpoint /api/v1/organizations. Optional parameters: page_size, start_cursor. Category: Read Operations. Use pagination parameters for large result sets
- **get_organization**: Get a single organization. This operation uses GET method on endpoint /api/v1/organizations/{id}. Required parameters: id. Category: Read Operations

## Authentication

This integration uses API token authentication. Set your API key in the configuration.
