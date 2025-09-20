"""
Notion Integration Node
=======================
Notion integration for AgentBuilder
Generated with 41 validated operations
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
import re
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class NotionIntegrationNode(BaseNode):
    """Notion integration node"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.base_url = 'https://api.notion.com/v1'

    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="notion_integration",
            name="Notion Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with Notion APIs",
            icon="🔗",
            inputs=[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the Notion operation"
                ),
                NodePort(
                    id="query_data",
                    name="Query Data",
                    type="object",
                    required=False,
                    description="Additional query parameters"
                )
            ],
            outputs=[
                NodePort(
                    id="result",
                    name="Result",
                    type="object",
                    description="Notion API response"
                ),
                NodePort(
                    id="error",
                    name="Error",
                    type="object",
                    description="Error information if operation fails"
                )
            ],
            config=NodeConfig(
                schema={
                    "type": "object",
                    "properties": {
                        "api_token": {
                            "type": "string",
                            "title": "Notion API Token",
                            "description": "Your Notion API token",
                            "format": "password"
                        },
                        "operation": {
                            "type": "string",
                            "enum": [
                                                                     "list_users",
                                                                     "get_user",
                                                                     "create_user",
                                                                     "update_user",
                                                                     "update_user_partial",
                                                                     "delete_user",
                                                                     "activate_user",
                                                                     "deactivate_user",
                                                                     "list_organizations",
                                                                     "get_organization",
                                                                     "create_organization",
                                                                     "update_organization",
                                                                     "update_organization_partial",
                                                                     "delete_organization",
                                                                     "list_projects",
                                                                     "get_project",
                                                                     "create_project",
                                                                     "update_project",
                                                                     "update_project_partial",
                                                                     "delete_project",
                                                                     "list_teams",
                                                                     "get_team",
                                                                     "create_team",
                                                                     "update_team",
                                                                     "update_team_partial",
                                                                     "delete_team",
                                                                     "list_pages",
                                                                     "get_page",
                                                                     "create_page",
                                                                     "update_page",
                                                                     "delete_page",
                                                                     "clone_page",
                                                                     "list_databases",
                                                                     "get_database",
                                                                     "create_database",
                                                                     "update_database",
                                                                     "delete_database",
                                                                     "list_page_relations",
                                                                     "create_page_relation",
                                                                     "update_page_relation",
                                                                     "delete_page_relation"
                                 ],
                            "default": "list_users",
                            "title": "Operation",
                            "description": "The Notion API operation to perform"
                        },
                        "retry_attempts": {
                            "type": "integer",
                            "title": "Retry Attempts",
                            "description": "Number of retry attempts for failed requests",
                            "minimum": 0,
                            "maximum": 5,
                            "default": 3
                        },
                        "timeout_seconds": {
                            "type": "integer",
                            "title": "Request Timeout",
                            "description": "Request timeout in seconds",
                            "minimum": 1,
                            "maximum": 300,
                            "default": 30
                        }
                    },
                    "required": ["api_token", "operation"],
                    "additionalProperties": False
                },
                examples=[
                    {
                        "name": "Example list_users",
                        "description": "Example Notion operation",
                        "config": {
                            "operation": "list_users"
                        }
                    }
                ],
                defaults={
                    "operation": "list_users",
                    "retry_attempts": 3,
                    "timeout_seconds": 30
                }
            )
        )

    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute Notion API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime

        try:
            # Get inputs
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})

            # Get configuration
            api_token = self.config.get('api_token', '')
            
            # FIXED: Operation Priority Order (Intent Router Compatible)
            trigger_data = context.get('trigger', {})
            operation = None
            
            # 1. trigger_data['operation'] ← Intent router output (HIGHEST PRIORITY)
            if trigger_data and trigger_data.get('operation'):
                operation = trigger_data.get('operation')
                print(f"🎯 Using intent router operation: {operation}")
                
            # 2. trigger_data['tool_name'] ← LLM router output
            elif trigger_data and trigger_data.get('tool_name'):
                operation = trigger_data.get('tool_name')
                print(f"🤖 Using LLM router tool_name: {operation}")
                
            # 3. trigger_data['parameters']['operation'] ← Nested parameters
            elif trigger_data and isinstance(trigger_data.get('parameters'), dict) and trigger_data['parameters'].get('operation'):
                operation = trigger_data['parameters']['operation']
                print(f"📋 Using nested parameters operation: {operation}")
                
            # 4. self.config.get('operation') ← Node configuration
            elif self.config.get('operation'):
                operation = self.config.get('operation')
                print(f"⚙️ Using node config operation: {operation}")
                
            # 5. query_data.get('operation') ← Legacy fallback
            elif query_data.get('operation'):
                operation = query_data.get('operation')
                print(f"📄 Using query_data operation: {operation}")
                
            # 6. Safe default ← Final fallback to read operation
            else:
                operation = 'list_users'
                print(f"🛡️ Using safe default operation: {operation}")
            
            # If trigger contains parameters, merge them with query_data
            if isinstance(trigger_data, dict) and 'parameters' in trigger_data:
                trigger_params = trigger_data.get('parameters', {})
                query_data = {**query_data, **trigger_params}
            
            # CRITICAL: Extract clean parameters for operations
            params = query_data.get('parameters', {})
            
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)

            # Validate inputs
            if not api_token:
                return {
                    'success': False,
                    'error': 'Notion API token is required',
                    'operation': operation
                }
                
            # Validate operation is supported
            supported_operations = ['list_users', 'get_user', 'create_user', 'update_user', 'update_user_partial', 'delete_user', 'activate_user', 'deactivate_user', 'list_organizations', 'get_organization', 'create_organization', 'update_organization', 'update_organization_partial', 'delete_organization', 'list_projects', 'get_project', 'create_project', 'update_project', 'update_project_partial', 'delete_project', 'list_teams', 'get_team', 'create_team', 'update_team', 'update_team_partial', 'delete_team', 'list_pages', 'get_page', 'create_page', 'update_page', 'delete_page', 'clone_page', 'list_databases', 'get_database', 'create_database', 'update_database', 'delete_database', 'list_page_relations', 'create_page_relation', 'update_page_relation', 'delete_page_relation']
            if operation not in supported_operations:
                return {
                    'success': False,
                    'error': f'Unsupported operation: {operation}. Supported operations: {list(supported_operations)}',
                    'operation': operation,
                    'supported_operations': list(supported_operations)
                }

            # Setup headers with proper authentication
            
            # Setup authentication headers - BEARER AUTH
            headers = {
                'Authorization': f'Bearer {api_token}',
                'Content-Type': 'application/json'
            }

            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(session, headers, operation, query_data, params)

                        if result.get('success', False):
                            return {
                                'result': result,
                                'status': 'success',
                                'execution_time': datetime.now().isoformat()
                            }
                        else:
                            return {
                                'error': result,
                                'status': 'error',
                                'execution_time': datetime.now().isoformat()
                            }

                except asyncio.TimeoutError:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {
                        'success': False,
                        'error': f'Request timeout after {timeout_seconds} seconds',
                        'operation': operation
                    }
                except Exception as e:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {
                        'success': False,
                        'error': f'Operation failed: {str(e)}',
                        'operation': operation
                    }

        except Exception as e:
            return {
                'success': False,
                'error': f'Notion integration failed: {str(e)}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
        """Execute specific Notion operation"""
        base_url = 'https://api.notion.com/v1'

        if operation == 'list_users':
            return await self._execute_list_users(session, headers, base_url, query_data, params)
        elif operation == 'get_user':
            return await self._execute_get_user(session, headers, base_url, query_data, params)
        elif operation == 'create_user':
            return await self._execute_create_user(session, headers, base_url, query_data, params)
        elif operation == 'update_user':
            return await self._execute_update_user(session, headers, base_url, query_data, params)
        elif operation == 'update_user_partial':
            return await self._execute_update_user_partial(session, headers, base_url, query_data, params)
        elif operation == 'delete_user':
            return await self._execute_delete_user(session, headers, base_url, query_data, params)
        elif operation == 'activate_user':
            return await self._execute_activate_user(session, headers, base_url, query_data, params)
        elif operation == 'deactivate_user':
            return await self._execute_deactivate_user(session, headers, base_url, query_data, params)
        elif operation == 'list_organizations':
            return await self._execute_list_organizations(session, headers, base_url, query_data, params)
        elif operation == 'get_organization':
            return await self._execute_get_organization(session, headers, base_url, query_data, params)
        elif operation == 'create_organization':
            return await self._execute_create_organization(session, headers, base_url, query_data, params)
        elif operation == 'update_organization':
            return await self._execute_update_organization(session, headers, base_url, query_data, params)
        elif operation == 'update_organization_partial':
            return await self._execute_update_organization_partial(session, headers, base_url, query_data, params)
        elif operation == 'delete_organization':
            return await self._execute_delete_organization(session, headers, base_url, query_data, params)
        elif operation == 'list_projects':
            return await self._execute_list_projects(session, headers, base_url, query_data, params)
        elif operation == 'get_project':
            return await self._execute_get_project(session, headers, base_url, query_data, params)
        elif operation == 'create_project':
            return await self._execute_create_project(session, headers, base_url, query_data, params)
        elif operation == 'update_project':
            return await self._execute_update_project(session, headers, base_url, query_data, params)
        elif operation == 'update_project_partial':
            return await self._execute_update_project_partial(session, headers, base_url, query_data, params)
        elif operation == 'delete_project':
            return await self._execute_delete_project(session, headers, base_url, query_data, params)
        elif operation == 'list_teams':
            return await self._execute_list_teams(session, headers, base_url, query_data, params)
        elif operation == 'get_team':
            return await self._execute_get_team(session, headers, base_url, query_data, params)
        elif operation == 'create_team':
            return await self._execute_create_team(session, headers, base_url, query_data, params)
        elif operation == 'update_team':
            return await self._execute_update_team(session, headers, base_url, query_data, params)
        elif operation == 'update_team_partial':
            return await self._execute_update_team_partial(session, headers, base_url, query_data, params)
        elif operation == 'delete_team':
            return await self._execute_delete_team(session, headers, base_url, query_data, params)
        elif operation == 'list_pages':
            return await self._execute_list_pages(session, headers, base_url, query_data, params)
        elif operation == 'get_page':
            return await self._execute_get_page(session, headers, base_url, query_data, params)
        elif operation == 'create_page':
            return await self._execute_create_page(session, headers, base_url, query_data, params)
        elif operation == 'update_page':
            return await self._execute_update_page(session, headers, base_url, query_data, params)
        elif operation == 'delete_page':
            return await self._execute_delete_page(session, headers, base_url, query_data, params)
        elif operation == 'clone_page':
            return await self._execute_clone_page(session, headers, base_url, query_data, params)
        elif operation == 'list_databases':
            return await self._execute_list_databases(session, headers, base_url, query_data, params)
        elif operation == 'get_database':
            return await self._execute_get_database(session, headers, base_url, query_data, params)
        elif operation == 'create_database':
            return await self._execute_create_database(session, headers, base_url, query_data, params)
        elif operation == 'update_database':
            return await self._execute_update_database(session, headers, base_url, query_data, params)
        elif operation == 'delete_database':
            return await self._execute_delete_database(session, headers, base_url, query_data, params)
        elif operation == 'list_page_relations':
            return await self._execute_list_page_relations(session, headers, base_url, query_data, params)
        elif operation == 'create_page_relation':
            return await self._execute_create_page_relation(session, headers, base_url, query_data, params)
        elif operation == 'update_page_relation':
            return await self._execute_update_page_relation(session, headers, base_url, query_data, params)
        elif operation == 'delete_page_relation':
            return await self._execute_delete_page_relation(session, headers, base_url, query_data, params)
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }

    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node with smart examples"""
        operation = self.config.get('operation', 'list_users')
        
        # Generate smart examples based on operation type
        
        return f"""
# Notion Integration - {operation} (with Smart Business Logic)
import aiohttp

api_token = "{self.config.get('api_token', 'YOUR_API_TOKEN')}"

            # Setup authentication headers - BEARER AUTH
            headers = {
                'Authorization': f'Bearer {api_token}',
                'Content-Type': 'application/json'
            }

# Execute {operation} operation with smart features
async with aiohttp.ClientSession() as session:
    # Smart parameters with business logic
    params = {
        # The integration automatically handles:
        # - AgentBuilder workspace creation (for databases)
        # - Parent page relationships  
        # - Parameter format conversion
        # - Success/error logging
    }
    
    result = await execute_operation(session, headers, '{operation}', params)
    print(f"Result: {result}")
"""

    async def _execute_list_users(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """List all users. This operation uses GET method on endpoint /api/v1/users. Optional parameters: page_size, start_cursor. Category: Read Operations. Use pagination parameters for large result sets"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/users''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_users',
                        'operation': 'list_users',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_users',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'list_users failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_users',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_users error: {str(e)}',
                'operation': 'list_users'
            }

    async def _execute_get_user(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Get a single user. This operation uses GET method on endpoint /api/v1/users/{id}. Required parameters: id. Category: Read Operations"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/users/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_user',
                        'operation': 'get_user',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_user',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'get_user failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_user',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_user error: {str(e)}',
                'operation': 'get_user'
            }

    async def _execute_create_user(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Create a new user. This operation uses POST method on endpoint /api/v1/users. Optional parameters: properties. Category: Create Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/users''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_user',
                        'operation': 'create_user',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_user',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_user failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_user',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_user error: {str(e)}',
                'operation': 'create_user'
            }

    async def _execute_update_user(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Update a user. This operation uses PUT method on endpoint /api/v1/users/{id}. Required parameters: id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/users/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_user',
                        'operation': 'update_user',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_user',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_user failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_user',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_user error: {str(e)}',
                'operation': 'update_user'
            }

    async def _execute_update_user_partial(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Update a user partially. This operation uses PATCH method on endpoint /api/v1/users/{id}. Required parameters: id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/users/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_user_partial',
                        'operation': 'update_user_partial',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_user_partial',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PATCH'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_user_partial failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_user_partial',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_user_partial error: {str(e)}',
                'operation': 'update_user_partial'
            }

    async def _execute_delete_user(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Delete a user. This operation uses DELETE method on endpoint /api/v1/users/{id}. Required parameters: id. Category: Delete Operations. This action cannot be undone - use with caution"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/users/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_user',
                        'operation': 'delete_user',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_user',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_user failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_user',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_user error: {str(e)}',
                'operation': 'delete_user'
            }

    async def _execute_activate_user(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Activate a user. This operation uses POST method on endpoint /api/v1/users/{id}/activate. Required parameters: id. Category: General Operations"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/users/{id}/activate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for activate_user',
                        'operation': 'activate_user',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'activate_user',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'activate_user failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'activate_user',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'activate_user error: {str(e)}',
                'operation': 'activate_user'
            }

    async def _execute_deactivate_user(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Deactivate a user. This operation uses POST method on endpoint /api/v1/users/{id}/deactivate. Required parameters: id. Category: General Operations"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/users/{id}/deactivate''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for deactivate_user',
                        'operation': 'deactivate_user',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'deactivate_user',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'deactivate_user failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'deactivate_user',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'deactivate_user error: {str(e)}',
                'operation': 'deactivate_user'
            }

    async def _execute_list_organizations(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """List all organizations. This operation uses GET method on endpoint /api/v1/organizations. Optional parameters: page_size, start_cursor. Category: Read Operations. Use pagination parameters for large result sets"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_organizations',
                        'operation': 'list_organizations',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_organizations',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'list_organizations failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_organizations',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_organizations error: {str(e)}',
                'operation': 'list_organizations'
            }

    async def _execute_get_organization(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Get a single organization. This operation uses GET method on endpoint /api/v1/organizations/{id}. Required parameters: id. Category: Read Operations"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_organization',
                        'operation': 'get_organization',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_organization',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'get_organization failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_organization',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_organization error: {str(e)}',
                'operation': 'get_organization'
            }

    async def _execute_create_organization(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Create a new organization. This operation uses POST method on endpoint /api/v1/organizations. Optional parameters: properties. Category: Create Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_organization',
                        'operation': 'create_organization',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_organization',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_organization failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_organization',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_organization error: {str(e)}',
                'operation': 'create_organization'
            }

    async def _execute_update_organization(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Update an organization. This operation uses PUT method on endpoint /api/v1/organizations/{id}. Required parameters: id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_organization',
                        'operation': 'update_organization',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_organization',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_organization failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_organization',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_organization error: {str(e)}',
                'operation': 'update_organization'
            }

    async def _execute_update_organization_partial(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Update an organization partially. This operation uses PATCH method on endpoint /api/v1/organizations/{id}. Required parameters: id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_organization_partial',
                        'operation': 'update_organization_partial',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_organization_partial',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PATCH'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_organization_partial failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_organization_partial',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_organization_partial error: {str(e)}',
                'operation': 'update_organization_partial'
            }

    async def _execute_delete_organization(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Delete an organization. This operation uses DELETE method on endpoint /api/v1/organizations/{id}. Required parameters: id. Category: Delete Operations. This action cannot be undone - use with caution"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/organizations/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_organization',
                        'operation': 'delete_organization',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_organization',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_organization failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_organization',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_organization error: {str(e)}',
                'operation': 'delete_organization'
            }

    async def _execute_list_projects(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """List all projects. This operation uses GET method on endpoint /api/v1/projects. Optional parameters: page_size, start_cursor. Category: Read Operations. Use pagination parameters for large result sets"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/projects''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_projects',
                        'operation': 'list_projects',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_projects',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'list_projects failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_projects',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_projects error: {str(e)}',
                'operation': 'list_projects'
            }

    async def _execute_get_project(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Get a single project. This operation uses GET method on endpoint /api/v1/projects/{id}. Required parameters: id. Category: Read Operations"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/projects/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_project',
                        'operation': 'get_project',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_project',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'get_project failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_project',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_project error: {str(e)}',
                'operation': 'get_project'
            }

    async def _execute_create_project(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Create a new project. This operation uses POST method on endpoint /api/v1/projects. Optional parameters: properties. Category: Create Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/projects''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_project',
                        'operation': 'create_project',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_project',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_project failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_project',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_project error: {str(e)}',
                'operation': 'create_project'
            }

    async def _execute_update_project(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Update a project. This operation uses PUT method on endpoint /api/v1/projects/{id}. Required parameters: id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/projects/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_project',
                        'operation': 'update_project',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_project',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_project failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_project',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_project error: {str(e)}',
                'operation': 'update_project'
            }

    async def _execute_update_project_partial(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Update a project partially. This operation uses PATCH method on endpoint /api/v1/projects/{id}. Required parameters: id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/projects/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_project_partial',
                        'operation': 'update_project_partial',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_project_partial',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PATCH'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_project_partial failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_project_partial',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_project_partial error: {str(e)}',
                'operation': 'update_project_partial'
            }

    async def _execute_delete_project(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Delete a project. This operation uses DELETE method on endpoint /api/v1/projects/{id}. Required parameters: id. Category: Delete Operations. This action cannot be undone - use with caution"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/projects/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_project',
                        'operation': 'delete_project',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_project',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_project failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_project',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_project error: {str(e)}',
                'operation': 'delete_project'
            }

    async def _execute_list_teams(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """List all teams. This operation uses GET method on endpoint /api/v1/teams. Optional parameters: page_size, start_cursor. Category: Read Operations. Use pagination parameters for large result sets"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/teams''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_teams',
                        'operation': 'list_teams',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_teams',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'list_teams failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_teams',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_teams error: {str(e)}',
                'operation': 'list_teams'
            }

    async def _execute_get_team(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Get a single team. This operation uses GET method on endpoint /api/v1/teams/{id}. Required parameters: id. Category: Read Operations"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/teams/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_team',
                        'operation': 'get_team',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_team',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'get_team failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_team',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_team error: {str(e)}',
                'operation': 'get_team'
            }

    async def _execute_create_team(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Create a new team. This operation uses POST method on endpoint /api/v1/teams. Optional parameters: properties. Category: Create Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/teams''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_team',
                        'operation': 'create_team',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_team',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_team failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_team',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_team error: {str(e)}',
                'operation': 'create_team'
            }

    async def _execute_update_team(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Update a team. This operation uses PUT method on endpoint /api/v1/teams/{id}. Required parameters: id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/teams/{id}''
            method = f''PUT''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_team',
                        'operation': 'update_team',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PUT in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PUT == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.put(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_team',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PUT'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_team failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_team',
                        'url': url,
                        'method': 'PUT'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_team error: {str(e)}',
                'operation': 'update_team'
            }

    async def _execute_update_team_partial(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Update a team partially. This operation uses PATCH method on endpoint /api/v1/teams/{id}. Required parameters: id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/teams/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_team_partial',
                        'operation': 'update_team_partial',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_team_partial',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PATCH'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_team_partial failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_team_partial',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_team_partial error: {str(e)}',
                'operation': 'update_team_partial'
            }

    async def _execute_delete_team(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Delete a team. This operation uses DELETE method on endpoint /api/v1/teams/{id}. Required parameters: id. Category: Delete Operations. This action cannot be undone - use with caution"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/teams/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_team',
                        'operation': 'delete_team',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_team',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_team failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_team',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_team error: {str(e)}',
                'operation': 'delete_team'
            }

    async def _execute_list_pages(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """List all pages. This operation uses GET method on endpoint /api/v1/pages. Optional parameters: page_size, start_cursor. Category: Read Operations. Use pagination parameters for large result sets"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/pages''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_pages',
                        'operation': 'list_pages',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_pages',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'list_pages failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_pages',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_pages error: {str(e)}',
                'operation': 'list_pages'
            }

    async def _execute_get_page(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Get a single page. This operation uses GET method on endpoint /api/v1/pages/{id}. Required parameters: id. Category: Read Operations"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/pages/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_page',
                        'operation': 'get_page',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_page',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'get_page failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_page',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_page error: {str(e)}',
                'operation': 'get_page'
            }

    async def _execute_create_page(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Create a new page. This operation uses POST method on endpoint /api/v1/pages. Optional parameters: properties. Category: Create Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/pages''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_page',
                        'operation': 'create_page',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_page',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_page failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_page',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_page error: {str(e)}',
                'operation': 'create_page'
            }

    async def _execute_update_page(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Update a page. This operation uses PATCH method on endpoint /api/v1/pages/{id}. Required parameters: id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/pages/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_page',
                        'operation': 'update_page',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_page',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PATCH'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_page failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_page',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_page error: {str(e)}',
                'operation': 'update_page'
            }

    async def _execute_delete_page(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Delete a page. This operation uses DELETE method on endpoint /api/v1/pages/{id}. Required parameters: id. Category: Delete Operations. This action cannot be undone - use with caution"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/pages/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_page',
                        'operation': 'delete_page',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_page',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_page failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_page',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_page error: {str(e)}',
                'operation': 'delete_page'
            }

    async def _execute_clone_page(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Clone a page. This operation uses POST method on endpoint /api/v1/pages/{id}/clone. Required parameters: id. Category: General Operations"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/pages/{id}/clone''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for clone_page',
                        'operation': 'clone_page',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'clone_page',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'clone_page failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'clone_page',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'clone_page error: {str(e)}',
                'operation': 'clone_page'
            }

    async def _execute_list_databases(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """List all databases. This operation uses GET method on endpoint /api/v1/databases. Optional parameters: page_size, start_cursor. Category: Read Operations. Use pagination parameters for large result sets"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/databases''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_databases',
                        'operation': 'list_databases',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_databases',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'list_databases failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_databases',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_databases error: {str(e)}',
                'operation': 'list_databases'
            }

    async def _execute_get_database(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Get a single database. This operation uses GET method on endpoint /api/v1/databases/{id}. Required parameters: id. Category: Read Operations"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/databases/{id}''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for get_database',
                        'operation': 'get_database',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'get_database',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'get_database failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_database',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_database error: {str(e)}',
                'operation': 'get_database'
            }

    async def _execute_create_database(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Create a new database. This operation uses POST method on endpoint /api/v1/databases. Optional parameters: properties. Category: Create Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/databases''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_database',
                        'operation': 'create_database',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_database',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_database failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_database',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_database error: {str(e)}',
                'operation': 'create_database'
            }

    async def _execute_update_database(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Update a database. This operation uses PATCH method on endpoint /api/v1/databases/{id}. Required parameters: id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/databases/{id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_database',
                        'operation': 'update_database',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_database',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PATCH'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_database failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_database',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_database error: {str(e)}',
                'operation': 'update_database'
            }

    async def _execute_delete_database(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Delete a database. This operation uses DELETE method on endpoint /api/v1/databases/{id}. Required parameters: id. Category: Delete Operations. This action cannot be undone - use with caution"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/databases/{id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_database',
                        'operation': 'delete_database',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_database',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_database failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_database',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_database error: {str(e)}',
                'operation': 'delete_database'
            }

    async def _execute_list_page_relations(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """List all relations for a page. This operation uses GET method on endpoint /api/v1/pages/{page_id}/relations. Required parameters: page_id. Optional parameters: page_size, start_cursor. Category: Read Operations. Use pagination parameters for large result sets"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/pages/{page_id}/relations''
            method = f''GET''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for list_page_relations',
                        'operation': 'list_page_relations',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if GET in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif GET == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_page_relations',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'list_page_relations failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_page_relations',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_page_relations error: {str(e)}',
                'operation': 'list_page_relations'
            }

    async def _execute_create_page_relation(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Create a new relation for a page. This operation uses POST method on endpoint /api/v1/pages/{page_id}/relations. Required parameters: page_id. Optional parameters: properties. Category: Create Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/pages/{page_id}/relations''
            method = f''POST''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for create_page_relation',
                        'operation': 'create_page_relation',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if POST in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif POST == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_page_relation',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_page_relation failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_page_relation',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_page_relation error: {str(e)}',
                'operation': 'create_page_relation'
            }

    async def _execute_update_page_relation(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Update a relation for a page. This operation uses PATCH method on endpoint /api/v1/pages/{page_id}/relations/{relation_id}. Required parameters: page_id, relation_id. Optional parameters: properties. Category: Update Operations. Ensure all required fields are provided in the request body"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/pages/{page_id}/relations/{relation_id}''
            method = f''PATCH''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for update_page_relation',
                        'operation': 'update_page_relation',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if PATCH in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif PATCH == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'update_page_relation',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'PATCH'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_page_relation failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_page_relation',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_page_relation error: {str(e)}',
                'operation': 'update_page_relation'
            }

    async def _execute_delete_page_relation(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """Delete a relation for a page. This operation uses DELETE method on endpoint /api/v1/pages/{page_id}/relations/{relation_id}. Required parameters: page_id, relation_id. Category: Delete Operations. This action cannot be undone - use with caution"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/api/v1/pages/{page_id}/relations/{relation_id}''
            method = f''DELETE''
            
            # Handle path parameters
            import re
            path_params = re.findall(r'{(\w+)}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(' + param + ', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param} not provided for delete_page_relation',
                        'operation': 'delete_page_relation',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
            if DELETE in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif DELETE == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'delete_page_relation',
                        'data': data,
                        'status_code': response.status,
                        'url': url,
                        'method': 'DELETE'
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'delete_page_relation failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_page_relation',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_page_relation error: {str(e)}',
                'operation': 'delete_page_relation'
            }