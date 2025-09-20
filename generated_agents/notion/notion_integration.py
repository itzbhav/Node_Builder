"""
Platform Integration Node Template
===================================
This is the master template for creating integration nodes compatible with AgentBuilder.
Replace all {{PLACEHOLDERS}} with actual values for your specific platform.
"""

from typing import Dict, Any, List, Optional
import json
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig


class NotionIntegrationNode(BaseNode):
    """Complete Notion API integration with full operation support"""
    
    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="notion_integration",
            name="Notion Integration",
            category=NodeCategory.INTEGRATION,
            description="Complete Notion API integration with support for 20 operations including data retrieval, creation, updates, and management",
            icon="📝",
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
                            "description": "Your Notion API token or key",
                            "format": "password"
                        },
                        "operation": {
                            "type": "string",
                            "enum": [
                                "list_databases",
                                "create_database",
                                "retrieve_database",
                                "query_database",
                                "update_database",
                                "create_page",
                                "retrieve_page",
                                "update_page",
                                "retrieve_page_property",
                                "create_block",
                                "retrieve_block",
                                "update_block",
                                "delete_block",
                                "list_block_children",
                                "append_block_children",
                                "list_users",
                                "retrieve_user",
                                "search",
                                "create_comment",
                                "list_comments"
                            ],
                            "default": "list_databases",
                            "title": "Operation",
                            "description": "The Notion API operation to perform"
                        },
                        # Add platform-specific configuration fields
                        "database_id": {
                            "type": "string",
                            "title": "Database Id",
                            "description": "The ID of the Notion database to interact with"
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
                        "name": "Example List Databases",
                        "description": "Example Notion list databases operation",
                        "config": {
                            "operation": "list_databases",
                            "database_id": "f1d2e3c4-b5a6-7890-1234-567890abcdef"
                        }
                    }
                ],
                defaults={
                    "operation": "list_databases",
                    "retry_attempts": 3,
                    "timeout_seconds": 30
                }
            )
        )
    
    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute Notion API operation"""
        import asyncio
        import aiohttp
        
        try:
            # Get inputs
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})
            
            # Get configuration
            api_token = self.config.get('api_token', '')
            operation = self.config.get('operation', 'list_databases')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
            
            if not api_token:
                return {
                    'error': {
                        'success': False,
                        'error': 'Notion API token is required',
                        'operation': operation
                    }
                }
            
            # Setup headers - CUSTOMIZE FOR YOUR PLATFORM
            headers = {
                'Authorization': f'Bearer {api_token}',  # Or use 'X-API-Key': api_token
                'Content-Type': 'application/json',
                # Add platform-specific headers
                # 'Notion-Version': '{{api_version}}'
            }
            
            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(
                        timeout=aiohttp.ClientTimeout(total=timeout_seconds)
                    ) as session:
                        result = await self._execute_operation(
                            session, headers, operation, query_data
                        )
                        
                        # Return result based on success/failure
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
                        await asyncio.sleep(2 ** attempt)  # Exponential backoff
                        continue
                    return {
                        'error': {
                            'success': False,
                            'error': f'Request timeout after {timeout_seconds} seconds',
                            'operation': operation
                        }
                    }
                except Exception as e:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {
                        'error': {
                            'success': False,
                            'error': f'Operation failed: {str(e)}',
                            'operation': operation
                        }
                    }
            
        except Exception as e:
            return {
                'error': {
                    'success': False,
                    'error': f'Notion integration failed: {str(e)}',
                    'operation': operation if 'operation' in locals() else 'unknown'
                }
            }
    
    async def _execute_operation(
        self, session, headers: dict, operation: str, query_data: dict
    ) -> dict:
        """Execute specific Notion operation"""
        base_url = 'https://api.notion.com'
        
        # Route to specific operation handler  
        if operation == "list_databases":
            return await self._list_databases(session, headers, base_url, query_data)
        elif operation == "create_database":
            return await self._create_database(session, headers, base_url, query_data)
        elif operation == "retrieve_database":
            return await self._retrieve_database(session, headers, base_url, query_data)
        elif operation == "query_database":
            return await self._query_database(session, headers, base_url, query_data)
        elif operation == "update_database":
            return await self._update_database(session, headers, base_url, query_data)
        elif operation == "create_page":
            return await self._create_page(session, headers, base_url, query_data)
        elif operation == "retrieve_page":
            return await self._retrieve_page(session, headers, base_url, query_data)
        elif operation == "update_page":
            return await self._update_page(session, headers, base_url, query_data)
        elif operation == "retrieve_page_property":
            return await self._retrieve_page_property(session, headers, base_url, query_data)
        elif operation == "create_block":
            return await self._create_block(session, headers, base_url, query_data)
        elif operation == "retrieve_block":
            return await self._retrieve_block(session, headers, base_url, query_data)
        elif operation == "update_block":
            return await self._update_block(session, headers, base_url, query_data)
        elif operation == "delete_block":
            return await self._delete_block(session, headers, base_url, query_data)
        elif operation == "list_block_children":
            return await self._list_block_children(session, headers, base_url, query_data)
        elif operation == "append_block_children":
            return await self._append_block_children(session, headers, base_url, query_data)
        elif operation == "list_users":
            return await self._list_users(session, headers, base_url, query_data)
        elif operation == "retrieve_user":
            return await self._retrieve_user(session, headers, base_url, query_data)
        elif operation == "search":
            return await self._search(session, headers, base_url, query_data)
        elif operation == "create_comment":
            return await self._create_comment(session, headers, base_url, query_data)
        elif operation == "list_comments":
            return await self._list_comments(session, headers, base_url, query_data)
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }
    
    async def _list_databases(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List all databases"""
        # Get required parameters
        resource_id = self.config.get('database_id', '')
        if not resource_id:
            return {
                'success': False,
                'error': 'Database Id is required for list_databases operation'
            }
        
        # Build URL
        url = f'{base_url}/v1databases/{resource_id}'
        
        # Build request payload if needed
        payload = {}
        # Add any additional parameters from config or query_data
        
        # Make API request
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'list_databases',
                    'data': data,
                    # Add any extracted/processed data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'List Databases failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _create_database(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Create a new database"""
        # Implement operation 2
        url = f'{base_url}/v1databases'
        
        # Build payload
        payload = {
            # Add operation-specific payload
        }
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status in [200, 201]:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'create_database',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'{{Operation 2}} failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _retrieve_database(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Retrieve database details"""
        # Implement operation 3
        url = f'{base_url}/v1databases{database_id}'
        
        async with session.get(url, headers=headers) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'retrieve_database',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'{{Operation 3}} failed: {error_text}',
                    'status_code': response.status
                }
    
    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node (used in agent generation)"""
        operation = self.config.get('operation', 'list_databases')
        
        return f'''
async def {self.node_id.replace('-', '_')}(input_data, context):
    """Notion integration - {operation}"""
    import aiohttp
    import asyncio
    
    # Configuration
    api_token = "{self.config.get('api_token', 'YOUR_API_TOKEN')}"
    operation = "{operation}"
    
    headers = {{
        'Authorization': f'Bearer {{api_token}}',
        'Content-Type': 'application/json'
    }}
    
    base_url = '{{{{base_api_url}}}}'
    
    try:
        async with aiohttp.ClientSession() as session:
            # Add operation-specific code generation
            if operation == "{{list_databases}}":
                url = f'{{base_url}}/{{{{endpoint_1}}}}'
                async with session.get(url, headers=headers) as response:
                    if response.status == 200:
                        data = await response.json()
                        return {{'success': True, 'data': data}}
                    else:
                        return {{'success': False, 'error': f'Request failed: {{response.status}}'}}
            
            else:
                return {{'success': False, 'error': f'Unsupported operation: {{operation}}'}}
                
    except Exception as e:
        return {{'success': False, 'error': str(e)}}
'''


    async def _list_databases(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List all databases"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/databases'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for list_databases',
                        'operation': 'list_databases',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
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

    async def _create_database(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Create a new database"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/databases'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for create_database',
                        'operation': 'create_database',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'POST' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'POST' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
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

    async def _retrieve_database(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Retrieve database details"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/databases/{database_id}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for retrieve_database',
                        'operation': 'retrieve_database',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'retrieve_database',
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
                        'error': f'retrieve_database failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'retrieve_database',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'retrieve_database error: {str(e)}',
                'operation': 'retrieve_database'
            }

    async def _query_database(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Query database"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/databases/{database_id}/query'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for query_database',
                        'operation': 'query_database',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'POST' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'POST' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'query_database',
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
                        'error': f'query_database failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'query_database',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'query_database error: {str(e)}',
                'operation': 'query_database'
            }

    async def _update_database(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Update database"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/databases/{database_id}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for update_database',
                        'operation': 'update_database',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'PATCH' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'PATCH' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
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

    async def _create_page(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Create a new page"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/pages'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for create_page',
                        'operation': 'create_page',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'POST' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'POST' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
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

    async def _retrieve_page(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Retrieve page"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/pages/{page_id}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for retrieve_page',
                        'operation': 'retrieve_page',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'retrieve_page',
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
                        'error': f'retrieve_page failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'retrieve_page',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'retrieve_page error: {str(e)}',
                'operation': 'retrieve_page'
            }

    async def _update_page(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Update page"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/pages/{page_id}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for update_page',
                        'operation': 'update_page',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'PATCH' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'PATCH' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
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

    async def _retrieve_page_property(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Get page property"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/pages/{page_id}/properties/{property_id}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for retrieve_page_property',
                        'operation': 'retrieve_page_property',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'retrieve_page_property',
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
                        'error': f'retrieve_page_property failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'retrieve_page_property',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'retrieve_page_property error: {str(e)}',
                'operation': 'retrieve_page_property'
            }

    async def _create_block(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Create a block"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/blocks'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for create_block',
                        'operation': 'create_block',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'POST' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'POST' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'create_block',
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
                        'error': f'create_block failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_block',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_block error: {str(e)}',
                'operation': 'create_block'
            }

    async def _retrieve_block(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Retrieve block"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/blocks/{block_id}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for retrieve_block',
                        'operation': 'retrieve_block',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'retrieve_block',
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
                        'error': f'retrieve_block failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'retrieve_block',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'retrieve_block error: {str(e)}',
                'operation': 'retrieve_block'
            }

    async def _update_block(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Update block"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/blocks/{block_id}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for update_block',
                        'operation': 'update_block',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'PATCH' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'PATCH' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'update_block',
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
                        'error': f'update_block failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_block',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_block error: {str(e)}',
                'operation': 'update_block'
            }

    async def _delete_block(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Delete block"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/blocks/{block_id}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for delete_block',
                        'operation': 'delete_block',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'DELETE' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'DELETE' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.delete(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'delete_block',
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
                        'error': f'delete_block failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_block',
                        'url': url,
                        'method': 'DELETE'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_block error: {str(e)}',
                'operation': 'delete_block'
            }

    async def _list_block_children(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List block children"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/blocks/{block_id}/children'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for list_block_children',
                        'operation': 'list_block_children',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'list_block_children',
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
                        'error': f'list_block_children failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_block_children',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_block_children error: {str(e)}',
                'operation': 'list_block_children'
            }

    async def _append_block_children(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Append block children"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/blocks/{block_id}/children'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for append_block_children',
                        'operation': 'append_block_children',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'PATCH' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'PATCH' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.patch(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'append_block_children',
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
                        'error': f'append_block_children failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'append_block_children',
                        'url': url,
                        'method': 'PATCH'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'append_block_children error: {str(e)}',
                'operation': 'append_block_children'
            }

    async def _list_users(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List all users"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/users'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for list_users',
                        'operation': 'list_users',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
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

    async def _retrieve_user(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Retrieve user details"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/users/{user_id}'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for retrieve_user',
                        'operation': 'retrieve_user',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'retrieve_user',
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
                        'error': f'retrieve_user failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'retrieve_user',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'retrieve_user error: {str(e)}',
                'operation': 'retrieve_user'
            }

    async def _search(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Search pages and databases"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/search'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for search',
                        'operation': 'search',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'POST' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'POST' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'search',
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
                        'error': f'search failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'search',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'search error: {str(e)}',
                'operation': 'search'
            }

    async def _create_comment(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Create a comment"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/comments'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for create_comment',
                        'operation': 'create_comment',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'POST' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'POST' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'create_comment',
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
                        'error': f'create_comment failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_comment',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_comment error: {str(e)}',
                'operation': 'create_comment'
            }

    async def _list_comments(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List comments"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/v1/comments'
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r'\{([^}]+)\}', endpoint)
            for param in path_params:
                if param in params:
                    value = params.pop(param)
                    endpoint = endpoint.replace(f'{{{{param}}}}', str(value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {{param}} not provided for list_comments',
                        'operation': 'list_comments',
                        'required_parameters': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make API request
            request_kwargs = {
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {'response': await response.text()}
                    
                    return {
                        'success': True,
                        'operation': 'list_comments',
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
                        'error': f'list_comments failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_comments',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_comments error: {str(e)}',
                'operation': 'list_comments'
            }