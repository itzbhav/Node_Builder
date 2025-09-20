"""
Real Zoho Desk API Endpoints
============================
Actual endpoints from Zoho Desk API documentation
"""

ZOHO_DESK_ENDPOINTS = [
    # Tickets
    {'method': 'GET', 'endpoint': '/api/v1/tickets', 'operation': 'list_tickets', 'description': 'List all tickets', 'category': 'Tickets'},
    {'method': 'POST', 'endpoint': '/api/v1/tickets', 'operation': 'create_ticket', 'description': 'Create a new ticket', 'category': 'Tickets'},
    {'method': 'GET', 'endpoint': '/api/v1/tickets/{ticket_id}', 'operation': 'get_ticket', 'description': 'Get ticket details', 'category': 'Tickets'},
    {'method': 'PUT', 'endpoint': '/api/v1/tickets/{ticket_id}', 'operation': 'update_ticket', 'description': 'Update a ticket', 'category': 'Tickets'},
    {'method': 'DELETE', 'endpoint': '/api/v1/tickets/{ticket_id}', 'operation': 'delete_ticket', 'description': 'Delete a ticket', 'category': 'Tickets'},
    {'method': 'POST', 'endpoint': '/api/v1/tickets/{ticket_id}/comments', 'operation': 'add_ticket_comment', 'description': 'Add comment to ticket', 'category': 'Tickets'},
    {'method': 'GET', 'endpoint': '/api/v1/tickets/{ticket_id}/comments', 'operation': 'list_ticket_comments', 'description': 'List ticket comments', 'category': 'Tickets'},
    {'method': 'POST', 'endpoint': '/api/v1/tickets/{ticket_id}/attachments', 'operation': 'upload_ticket_attachment', 'description': 'Upload attachment to ticket', 'category': 'Tickets'},
    {'method': 'GET', 'endpoint': '/api/v1/tickets/{ticket_id}/history', 'operation': 'get_ticket_history', 'description': 'Get ticket history', 'category': 'Tickets'},
    {'method': 'POST', 'endpoint': '/api/v1/tickets/{ticket_id}/merge', 'operation': 'merge_tickets', 'description': 'Merge tickets', 'category': 'Tickets'},
    
    # Contacts
    {'method': 'GET', 'endpoint': '/api/v1/contacts', 'operation': 'list_contacts', 'description': 'List all contacts', 'category': 'Contacts'},
    {'method': 'POST', 'endpoint': '/api/v1/contacts', 'operation': 'create_contact', 'description': 'Create a new contact', 'category': 'Contacts'},
    {'method': 'GET', 'endpoint': '/api/v1/contacts/{contact_id}', 'operation': 'get_contact', 'description': 'Get contact details', 'category': 'Contacts'},
    {'method': 'PUT', 'endpoint': '/api/v1/contacts/{contact_id}', 'operation': 'update_contact', 'description': 'Update a contact', 'category': 'Contacts'},
    {'method': 'DELETE', 'endpoint': '/api/v1/contacts/{contact_id}', 'operation': 'delete_contact', 'description': 'Delete a contact', 'category': 'Contacts'},
    {'method': 'GET', 'endpoint': '/api/v1/contacts/{contact_id}/tickets', 'operation': 'get_contact_tickets', 'description': 'Get tickets for a contact', 'category': 'Contacts'},
    
    # Agents
    {'method': 'GET', 'endpoint': '/api/v1/agents', 'operation': 'list_agents', 'description': 'List all agents', 'category': 'Agents'},
    {'method': 'GET', 'endpoint': '/api/v1/agents/{agent_id}', 'operation': 'get_agent', 'description': 'Get agent details', 'category': 'Agents'},
    {'method': 'PUT', 'endpoint': '/api/v1/agents/{agent_id}', 'operation': 'update_agent', 'description': 'Update agent details', 'category': 'Agents'},
    {'method': 'DELETE', 'endpoint': '/api/v1/agents/{agent_id}', 'operation': 'delete_agent', 'description': 'Delete an agent', 'category': 'Agents'},
    {'method': 'POST', 'endpoint': '/api/v1/agents/{agent_id}/activate', 'operation': 'activate_agent', 'description': 'Activate an agent', 'category': 'Agents'},
    {'method': 'POST', 'endpoint': '/api/v1/agents/{agent_id}/deactivate', 'operation': 'deactivate_agent', 'description': 'Deactivate an agent', 'category': 'Agents'},
    
    # Departments
    {'method': 'GET', 'endpoint': '/api/v1/departments', 'operation': 'list_departments', 'description': 'List all departments', 'category': 'Departments'},
    {'method': 'POST', 'endpoint': '/api/v1/departments', 'operation': 'create_department', 'description': 'Create a department', 'category': 'Departments'},
    {'method': 'GET', 'endpoint': '/api/v1/departments/{department_id}', 'operation': 'get_department', 'description': 'Get department details', 'category': 'Departments'},
    {'method': 'PUT', 'endpoint': '/api/v1/departments/{department_id}', 'operation': 'update_department', 'description': 'Update department', 'category': 'Departments'},
    {'method': 'DELETE', 'endpoint': '/api/v1/departments/{department_id}', 'operation': 'delete_department', 'description': 'Delete department', 'category': 'Departments'},
    
    # Accounts
    {'method': 'GET', 'endpoint': '/api/v1/accounts', 'operation': 'list_accounts', 'description': 'List all accounts', 'category': 'Accounts'},
    {'method': 'POST', 'endpoint': '/api/v1/accounts', 'operation': 'create_account', 'description': 'Create an account', 'category': 'Accounts'},
    {'method': 'GET', 'endpoint': '/api/v1/accounts/{account_id}', 'operation': 'get_account', 'description': 'Get account details', 'category': 'Accounts'},
    {'method': 'PUT', 'endpoint': '/api/v1/accounts/{account_id}', 'operation': 'update_account', 'description': 'Update account', 'category': 'Accounts'},
    {'method': 'DELETE', 'endpoint': '/api/v1/accounts/{account_id}', 'operation': 'delete_account', 'description': 'Delete account', 'category': 'Accounts'},
    
    # Tasks
    {'method': 'GET', 'endpoint': '/api/v1/tasks', 'operation': 'list_tasks', 'description': 'List all tasks', 'category': 'Tasks'},
    {'method': 'POST', 'endpoint': '/api/v1/tasks', 'operation': 'create_task', 'description': 'Create a task', 'category': 'Tasks'},
    {'method': 'GET', 'endpoint': '/api/v1/tasks/{task_id}', 'operation': 'get_task', 'description': 'Get task details', 'category': 'Tasks'},
    {'method': 'PUT', 'endpoint': '/api/v1/tasks/{task_id}', 'operation': 'update_task', 'description': 'Update task', 'category': 'Tasks'},
    {'method': 'DELETE', 'endpoint': '/api/v1/tasks/{task_id}', 'operation': 'delete_task', 'description': 'Delete task', 'category': 'Tasks'},
    
    # Articles (Knowledge Base)
    {'method': 'GET', 'endpoint': '/api/v1/articles', 'operation': 'list_articles', 'description': 'List knowledge base articles', 'category': 'Articles'},
    {'method': 'POST', 'endpoint': '/api/v1/articles', 'operation': 'create_article', 'description': 'Create an article', 'category': 'Articles'},
    {'method': 'GET', 'endpoint': '/api/v1/articles/{article_id}', 'operation': 'get_article', 'description': 'Get article details', 'category': 'Articles'},
    {'method': 'PUT', 'endpoint': '/api/v1/articles/{article_id}', 'operation': 'update_article', 'description': 'Update article', 'category': 'Articles'},
    {'method': 'DELETE', 'endpoint': '/api/v1/articles/{article_id}', 'operation': 'delete_article', 'description': 'Delete article', 'category': 'Articles'},
    
    # Products
    {'method': 'GET', 'endpoint': '/api/v1/products', 'operation': 'list_products', 'description': 'List all products', 'category': 'Products'},
    {'method': 'POST', 'endpoint': '/api/v1/products', 'operation': 'create_product', 'description': 'Create a product', 'category': 'Products'},
    {'method': 'GET', 'endpoint': '/api/v1/products/{product_id}', 'operation': 'get_product', 'description': 'Get product details', 'category': 'Products'},
    {'method': 'PUT', 'endpoint': '/api/v1/products/{product_id}', 'operation': 'update_product', 'description': 'Update product', 'category': 'Products'},
    {'method': 'DELETE', 'endpoint': '/api/v1/products/{product_id}', 'operation': 'delete_product', 'description': 'Delete product', 'category': 'Products'},
    
    # Views
    {'method': 'GET', 'endpoint': '/api/v1/views', 'operation': 'list_views', 'description': 'List all views', 'category': 'Views'},
    {'method': 'GET', 'endpoint': '/api/v1/views/{view_id}', 'operation': 'get_view', 'description': 'Get view details', 'category': 'Views'},
    {'method': 'GET', 'endpoint': '/api/v1/views/{view_id}/tickets', 'operation': 'get_view_tickets', 'description': 'Get tickets in a view', 'category': 'Views'},
    
    # Search
    {'method': 'GET', 'endpoint': '/api/v1/search', 'operation': 'search_all', 'description': 'Search across all resources', 'category': 'Search'},
    {'method': 'GET', 'endpoint': '/api/v1/search/tickets', 'operation': 'search_tickets', 'description': 'Search tickets', 'category': 'Search'},
    {'method': 'GET', 'endpoint': '/api/v1/search/contacts', 'operation': 'search_contacts', 'description': 'Search contacts', 'category': 'Search'},
    {'method': 'GET', 'endpoint': '/api/v1/search/articles', 'operation': 'search_articles', 'description': 'Search articles', 'category': 'Search'},
    
    # Webhooks
    {'method': 'GET', 'endpoint': '/api/v1/webhooks', 'operation': 'list_webhooks', 'description': 'List all webhooks', 'category': 'Webhooks'},
    {'method': 'POST', 'endpoint': '/api/v1/webhooks', 'operation': 'create_webhook', 'description': 'Create a webhook', 'category': 'Webhooks'},
    {'method': 'GET', 'endpoint': '/api/v1/webhooks/{webhook_id}', 'operation': 'get_webhook', 'description': 'Get webhook details', 'category': 'Webhooks'},
    {'method': 'PUT', 'endpoint': '/api/v1/webhooks/{webhook_id}', 'operation': 'update_webhook', 'description': 'Update webhook', 'category': 'Webhooks'},
    {'method': 'DELETE', 'endpoint': '/api/v1/webhooks/{webhook_id}', 'operation': 'delete_webhook', 'description': 'Delete webhook', 'category': 'Webhooks'},
    
    # Teams
    {'method': 'GET', 'endpoint': '/api/v1/teams', 'operation': 'list_teams', 'description': 'List all teams', 'category': 'Teams'},
    {'method': 'POST', 'endpoint': '/api/v1/teams', 'operation': 'create_team', 'description': 'Create a team', 'category': 'Teams'},
    {'method': 'GET', 'endpoint': '/api/v1/teams/{team_id}', 'operation': 'get_team', 'description': 'Get team details', 'category': 'Teams'},
    {'method': 'PUT', 'endpoint': '/api/v1/teams/{team_id}', 'operation': 'update_team', 'description': 'Update team', 'category': 'Teams'},
    {'method': 'DELETE', 'endpoint': '/api/v1/teams/{team_id}', 'operation': 'delete_team', 'description': 'Delete team', 'category': 'Teams'},
    
    # Contracts
    {'method': 'GET', 'endpoint': '/api/v1/contracts', 'operation': 'list_contracts', 'description': 'List all contracts', 'category': 'Contracts'},
    {'method': 'POST', 'endpoint': '/api/v1/contracts', 'operation': 'create_contract', 'description': 'Create a contract', 'category': 'Contracts'},
    {'method': 'GET', 'endpoint': '/api/v1/contracts/{contract_id}', 'operation': 'get_contract', 'description': 'Get contract details', 'category': 'Contracts'},
    {'method': 'PUT', 'endpoint': '/api/v1/contracts/{contract_id}', 'operation': 'update_contract', 'description': 'Update contract', 'category': 'Contracts'},
    {'method': 'DELETE', 'endpoint': '/api/v1/contracts/{contract_id}', 'operation': 'delete_contract', 'description': 'Delete contract', 'category': 'Contracts'},
]

def get_zoho_desk_endpoints():
    """Get real Zoho Desk API endpoints"""
    return ZOHO_DESK_ENDPOINTS