"""
CleanExample Integration Node
=======================
CleanExample integration for AgentBuilder
Generated with 4 validated operations
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
import re
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class CleanexampleIntegrationNode(BaseNode):
    """CleanExample integration node"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.base_url = 'https://api.cleanexample.com'

    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="cleanexample_integration",
            name="CleanExample Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with CleanExample APIs",
            icon="🔗",
            inputs=[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the CleanExample operation"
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
                    description="CleanExample API response"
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
                            "title": "CleanExample API Token",
                            "description": "Your CleanExample API token",
                            "format": "password"
                        },
                        "operation": {
                            "type": "string",
                            "enum": [
                                                                     "list_orders",
                                                                     "create_orders",
                                                                     "list_payments",
                                                                     "list_customers"
                                 ],
                            "default": "list_orders",
                            "title": "Operation",
                            "description": "The CleanExample API operation to perform"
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
                        "name": "Example list_orders",
                        "description": "Example CleanExample operation",
                        "config": {
                            "operation": "list_orders"
                        }
                    }
                ],
                defaults={
                    "operation": "list_orders",
                    "retry_attempts": 3,
                    "timeout_seconds": 30
                }
            )
        )

    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute CleanExample API operation"""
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
                operation = 'list_orders'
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
                    'error': 'CleanExample API token is required',
                    'operation': operation
                }
                
            # Validate operation is supported
            supported_operations = ['list_orders', 'create_orders', 'list_payments', 'list_customers']
            if operation not in supported_operations:
                return {
                    'success': False,
                    'error': f'Unsupported operation: {operation}. Supported operations: {list(supported_operations)}',
                    'operation': operation,
                    'supported_operations': list(supported_operations)
                }

            # Setup headers with proper authentication
            
            # Setup authentication headers - FALLBACK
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
                'error': f'CleanExample integration failed: {str(e)}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
        """Execute specific CleanExample operation"""
        base_url = 'https://api.cleanexample.com'

        if operation == 'list_orders':
            return await self._execute_list_orders(session, headers, base_url, query_data, params)
        elif operation == 'create_orders':
            return await self._execute_create_orders(session, headers, base_url, query_data, params)
        elif operation == 'list_payments':
            return await self._execute_list_payments(session, headers, base_url, query_data, params)
        elif operation == 'list_customers':
            return await self._execute_list_customers(session, headers, base_url, query_data, params)
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }

    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node with smart examples"""
        operation = self.config.get('operation', 'list_orders')
        
        # Generate smart examples based on operation type
        
        return f"""
# CleanExample Integration - {operation} (with Smart Business Logic)
import aiohttp

api_token = "{self.config.get('api_token', 'YOUR_API_TOKEN')}"

            # Setup authentication headers - FALLBACK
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

    async def _execute_list_orders(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """list_orders operation"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/v1/orders''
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
                        'error': f'Required parameter {param} not provided for list_orders',
                        'operation': 'list_orders',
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
                        'operation': 'list_orders',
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
                        'error': f'list_orders failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_orders',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_orders error: {str(e)}',
                'operation': 'list_orders'
            }

    async def _execute_create_orders(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """create_orders operation"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/v1/orders''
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
                        'error': f'Required parameter {param} not provided for create_orders',
                        'operation': 'create_orders',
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
                        'operation': 'create_orders',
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
                        'error': f'create_orders failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_orders',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_orders error: {str(e)}',
                'operation': 'create_orders'
            }

    async def _execute_list_payments(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """list_payments operation"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/v1/payments''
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
                        'error': f'Required parameter {param} not provided for list_payments',
                        'operation': 'list_payments',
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
                        'operation': 'list_payments',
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
                        'error': f'list_payments failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_payments',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_payments error: {str(e)}',
                'operation': 'list_payments'
            }

    async def _execute_list_customers(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """list_customers operation"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/v1/customers''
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
                        'error': f'Required parameter {param} not provided for list_customers',
                        'operation': 'list_customers',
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
                        'operation': 'list_customers',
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
                        'error': f'list_customers failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_customers',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_customers error: {str(e)}',
                'operation': 'list_customers'
            }