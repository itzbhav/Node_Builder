# Zoho Desk Integration

This integration provides access to the Zoho Desk API with real endpoints.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in config.json
3. Run the integration:
   ```python
   from zoho desk_integration import Zoho DeskIntegrationNode
   
   node = Zoho DeskIntegrationNode('node_id', {'api_token': 'your_token'})
   result = await node.execute(context)
   ```

## Available Operations

- **list_all_organizations**: List all organizations
- **get_a_single_organization**: Get a single organization
- **create_a_new_organization**: Create a new organization
- **update_an_organization**: Update an organization
- **delete_an_organization**: Delete an organization
- **activate_an_organization**: Activate an organization
- **deactivate_an_organization**: Deactivate an organization
- **list_all_agents**: List all agents
- **get_a_single_agent**: Get a single agent
- **create_a_new_agent**: Create a new agent

## Authentication

This integration uses API token authentication. Set your API key in the configuration.
