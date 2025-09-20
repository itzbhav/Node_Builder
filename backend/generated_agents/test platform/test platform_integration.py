"""
Test Platform Integration Node
=======================
Test Platform integration for AgentBuilder
Generated with 2 validated operations
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
import re
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class TestPlatformIntegrationNode(BaseNode):
    """Test Platform integration node"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.base_url = 'https://api.test platform.com'

    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="test platform_integration",
            name="Test Platform Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with Test Platform APIs",
            icon="🔗",
            inputs=[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the Test Platform operation"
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
                    description="Test Platform API response"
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
                            "title": "Test Platform API Token",
                            "description": "Your Test Platform API token",
                            "format": "password"
                        },
                        "operation": {
                            "type": "string",
                            "enum": [
                                                                     "list_items",
                                                                     "create_item"
                                 ],
                            "default": "list_items",
                            "title": "Operation",
                            "description": "The Test Platform API operation to perform"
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
                        "name": "Example list_items",
                        "description": "Example Test Platform operation",
                        "config": {
                            "operation": "list_items"
                        }
                    }
                ],
                defaults={
                    "operation": "list_items",
                    "retry_attempts": 3,
                    "timeout_seconds": 30
                }
            )
        )

    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute Test Platform API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime

        try:
            # Get inputs
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})

            # Get configuration
            api_token = self.config.get('api_token', '')
            
            # Smart operation routing - check trigger input first (dynamic routing)
            trigger_data = inputs.get('trigger', {})
            if isinstance(trigger_data, dict):
                # Check for operation in different possible locations
                if 'tool_name' in trigger_data:
                    operation = trigger_data['tool_name']
                elif 'operation' in trigger_data:
                    operation = trigger_data['operation']
                elif 'parameters' in trigger_data and 'operation' in trigger_data['parameters']:
                    operation = trigger_data['parameters']['operation']
                else:
                    # Fallback to config
                    operation = self.config.get('operation', 'list_items')
            else:
                # Fallback to config
                operation = self.config.get('operation', 'list_items')
            
            # If trigger contains parameters, merge them with query_data
            if isinstance(trigger_data, dict) and 'parameters' in trigger_data:
                trigger_params = trigger_data.get('parameters', {})
                query_data = {**query_data, **trigger_params}
            
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)

            if not api_token:
                return {
                    'success': False,
                    'error': 'Test Platform API token is required',
                    'operation': operation
                }

            # Setup headers with proper authentication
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
                'error': f'Test Platform integration failed: {str(e)}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific Test Platform operation"""
        base_url = 'https://api.test platform.com'

        if operation == 'list_items':
            return await self._execute_list_items(session, headers, query_data)
        elif operation == 'create_item':
            return await self._execute_create_item(session, headers, query_data)
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }

    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node with smart examples"""
        operation = self.config.get('operation', 'list_items')
        
        # Generate smart examples based on operation type
        
        return f"""
# Test Platform Integration - {operation} (with Smart Business Logic)
import aiohttp

api_token = "{self.config.get('api_token', 'YOUR_API_TOKEN')}"
headers = {
                'Authorization': f'Bearer {api_token}',
                'Content-Type': 'application/json',
                'Notion-Version': '2022-06-28'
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

    async def _execute_list_items(self, session, headers: Dict, query_data: Dict) -> Dict:
        """List all items"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = '/items'
            method = 'GET'
            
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
                        'error': f'Required parameter {param} not provided for list_items',
                        'operation': 'list_items',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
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
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'list_items',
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
                        'error': f'list_items failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_items',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_items error: {str(e)}',
                'operation': 'list_items'
            }

    async def _execute_create_item(self, session, headers: Dict, query_data: Dict) -> Dict:
        """Create new item"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = '/items'
            method = 'POST'
            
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
                        'error': f'Required parameter {param} not provided for create_item',
                        'operation': 'create_item',
                        'required_parameters': path_params
                    }
            
            url = f'{self.base_url if hasattr(self, "base_url") else "https://api.notion.com/v1"}{endpoint}'
            
            # Make API request
            request_kwargs = {'url': url, 'headers': headers}
            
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
                    
                    # Add success logging for important operations
                    print(f"[{op_name}] ✅ Operation completed successfully")
                    
                    return {
                        'success': True,
                        'operation': 'create_item',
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
                        'error': f'create_item failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_item',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_item error: {str(e)}',
                'operation': 'create_item'
            }