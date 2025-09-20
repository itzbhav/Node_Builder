"""
Notion Integration Node
=======================
Notion integration for AgentBuilder
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class NotionIntegrationNode(BaseNode):
    """Notion integration node"""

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
                    "create_pages",
                    "create_query"
],
                            "default": "create_pages",
                            "title": "Operation",
                            "description": "The Notion operation to perform"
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
                        "name": "Example create_pages",
                        "description": "Example Notion operation",
                        "config": {
                            "operation": "create_pages"
                        }
                    }
                ],
                defaults={
                    "operation": "create_pages",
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
            operation = self.config.get('operation', 'create_pages')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
              
            if not api_token:
                return {
                    'success': False,
                    'error': 'Notion API token is required',
                    'operation': operation
                }
              
            # Setup headers
            headers = {
                'Authorization': f'Bearer {api_token}',
                'Content-Type': 'application/json',
                'Notion-Version': '2022-06-28'
            }
              
            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(session, headers, operation, query_data)
                          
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
    
    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific Notion operation"""
        base_url = 'https://api.notion.com'
        
        if operation == "create_pages":
            return await self._create_pages(session, headers, base_url, query_data)
        if operation == "create_query":
            return await self._create_query(session, headers, base_url, query_data)
        
        # Fallback to operation map
        operation_map = {
                "create_pages": ("POST", "/v1/pages"),
                "create_query": ("POST", "/v1/databases/{database_id}/query"),
        }
        
        if operation in operation_map:
            method, endpoint = operation_map[operation]
            
            # Handle path parameters
            endpoint_with_params = endpoint
            params = query_data.copy() if query_data else {}
            
            # Replace path parameters
            import re
            path_params = re.findall(r'\{(\w+)\}', endpoint)
            for param in path_params:
                if param in params:
                    endpoint_with_params = endpoint_with_params.replace(f'{{{{param}}}}', str(params.pop(param)))
            
            url = f'{base_url}{endpoint_with_params}'
            
            async with session.request(
                method=method,
                url=url,
                headers=headers,
                json=params if method in ["POST", "PATCH", "PUT"] else None,
                params=params if method == "GET" else None
            ) as response:
                if response.status < 400:
                    data = await response.json()
                    return {
                        'success': True,
                        'operation': operation,
                        'data': data
                    }
                else:
                    error_text = await response.text()
                    return {
                        'success': False,
                        'error': f'Operation failed: {error_text}',
                        'status_code': response.status
                    }
        
        return {
            'success': False,
            'error': f'Unsupported operation: {operation}',
            'operation': operation
        }
    
    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node"""
        operation = self.config.get('operation', 'create_pages')
        return f"""
# Notion Integration - {{operation}}
import aiohttp

api_token = "{{self.config.get('api_token', 'YOUR_API_TOKEN')}}"
headers = {{
    'Authorization': f'Bearer {{{{api_token}}}}',
    'Content-Type': 'application/json'
}}

# Execute {{operation}} operation
async with aiohttp.ClientSession() as session:
    # Implementation for {{operation}}
    pass
"""

    async def _create_pages(self, session, headers: dict, base_url: str, query_data: dict = None) -> dict:
        """Execute create_pages operation"""
        params = query_data.copy() if query_data else {}
        
        # Build URL
        endpoint = '/v1/pages'
        
        url = f'{base_url}{endpoint}'
        
        try:
            async with session.request(
                method='POST',
                url=url,
                headers=headers,
                json=params if 'POST' in ["POST", "PATCH", "PUT"] else None,
                params=params if 'POST' == "GET" else None
            ) as response:
                if response.status < 400:
                    data = await response.json()
                    return {
                        'success': True,
                        'operation': 'create_pages',
                        'data': data,
                        'status_code': response.status
                    }
                else:
                    error_text = await response.text()
                    return {
                        'success': False,
                        'error': f'create_pages failed: {error_text}',
                        'status_code': response.status
                    }
        except Exception as e:
            return {
                'success': False,
                'error': f'create_pages exception: {str(e)}',
                'operation': 'create_pages'
            }

    async def _create_query(self, session, headers: dict, base_url: str, query_data: dict = None) -> dict:
        """Execute create_query operation"""
        params = query_data.copy() if query_data else {}
        
        # Build URL
        endpoint = '/v1/databases/{database_id}/query'
        
        # Handle path parameters
        import re
        path_params = re.findall(r'\{(\w+)\}', endpoint)
        for param_key in path_params:
            if param_key in params:
                param_value = params.pop(param_key)
                endpoint = endpoint.replace(f'{{{param_key}}}', str(param_value))
        
        url = f'{base_url}{endpoint}'
        
        try:
            async with session.request(
                method='POST',
                url=url,
                headers=headers,
                json=params if 'POST' in ["POST", "PATCH", "PUT"] else None,
                params=params if 'POST' == "GET" else None
            ) as response:
                if response.status < 400:
                    data = await response.json()
                    return {
                        'success': True,
                        'operation': 'create_query',
                        'data': data,
                        'status_code': response.status
                    }
                else:
                    error_text = await response.text()
                    return {
                        'success': False,
                        'error': f'create_query failed: {error_text}',
                        'status_code': response.status
                    }
        except Exception as e:
            return {
                'success': False,
                'error': f'create_query exception: {str(e)}',
                'operation': 'create_query'
            }