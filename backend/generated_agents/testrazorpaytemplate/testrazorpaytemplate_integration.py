"""
TestRazorpayTemplate Integration Node
=======================
TestRazorpayTemplate integration for AgentBuilder
Generated with 4 validated operations
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
import re
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class TestrazorpaytemplateIntegrationNode(BaseNode):
    """TestRazorpayTemplate integration node"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.base_url = 'https://api.razorpay.com/v1'

    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="testrazorpaytemplate_integration",
            name="TestRazorpayTemplate Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with TestRazorpayTemplate APIs",
            icon="🔗",
            inputs=[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the TestRazorpayTemplate operation"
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
                    description="TestRazorpayTemplate API response"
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
                        "api_credentials": {
                            "type": "string", 
                            "title": "TestRazorpayTemplate API Credentials",
                            "description": "Your TestRazorpayTemplate API credentials",
                            "format": "password"
                        },
                        "operation": {
                            "type": "string",
                            "enum": [
                                                                     "create_orders",
                                                                     "get_orders",
                                                                     "list_payments",
                                                                     "create_customers"
                                 ],
                            "default": "list_payments",
                            "title": "Operation",
                            "description": "The TestRazorpayTemplate API operation to perform"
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
                    "required": ["api_credentials", "operation"],
                    "additionalProperties": False
                },
                examples=[
                    {
                        "name": "Example list_payments",
                        "description": "Example TestRazorpayTemplate operation",
                        "config": {
                            "operation": "list_payments"
                        }
                    }
                ],
                defaults={
                    "operation": "list_payments",
                    "retry_attempts": 3,
                    "timeout_seconds": 30
                }
            )
        )

    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute TestRazorpayTemplate API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime

        try:
            # Get inputs
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})
            params = query_data.get('parameters', {})
            
            # Smart operation detection from user input or config (Razorpay pattern)
            operation = query_data.get('tool_name')
            if not operation:
                user_input = query_data.get('user_input', '').lower()
                # Platform-specific operation detection can be added here
                operation = self.config.get('operation', 'list_payments')

            # Get configuration  
            api_token = self.config.get('api_token', '')
            api_credentials = self.config.get('api_credentials', '')
            
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)

            # Validate inputs (support both formats for compatibility)
            if not api_token and not api_credentials:
                return {
                    'success': False,
                    'error': 'TestRazorpayTemplate API credentials are required',
                    'operation': operation
                }
                
            # Validate operation is supported
            supported_operations = ['create_orders', 'get_orders', 'list_payments', 'create_customers']
            if operation not in supported_operations:
                return {
                    'success': False,
                    'error': f'Unsupported operation: {operation}. Supported operations: {list(supported_operations)}',
                    'operation': operation,
                    'supported_operations': list(supported_operations)
                }

            # Setup headers with proper authentication
            
            # Setup authentication headers - BASIC AUTH
            import base64
            if ':' in api_token:
                api_key, api_secret = api_token.split(':', 1)
                auth_string = base64.b64encode(f"{api_key}:{api_secret}".encode()).decode()
                headers = {
                    'Authorization': f'Basic {auth_string}',
                    'Content-Type': 'application/json'
                }
            else:
                return {
                    'success': False,
                    'error': 'TestRazorpayTemplate requires API credentials in format: key:secret',
                    'operation': operation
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
                'error': f'TestRazorpayTemplate integration failed: {str(e)}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:


        """Execute specific TestRazorpayTemplate operation"""
        base_url = 'https://api.razorpay.com/v1'

        if operation == 'create_orders':
            return await self._execute_create_orders(session, headers, base_url, query_data, params)
        elif operation == 'get_orders':
            return await self._execute_get_orders(session, headers, base_url, query_data, params)
        elif operation == 'list_payments':
            return await self._execute_list_payments(session, headers, base_url, query_data, params)
        elif operation == 'create_customers':
            return await self._execute_create_customers(session, headers, base_url, query_data, params)
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }

    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node with smart examples"""
        operation = self.config.get('operation', 'create_orders')
        
        # Generate smart examples based on operation type
        
        return f"""
# TestRazorpayTemplate Integration - {operation} (with Smart Business Logic)
import aiohttp

api_token = "{self.config.get('api_token', 'YOUR_API_TOKEN')}"

            # Setup authentication headers - BASIC AUTH
            import base64
            if ':' in api_token:
                api_key, api_secret = api_token.split(':', 1)
                auth_string = base64.b64encode(f"{api_key}:{api_secret}".encode()).decode()
                headers = {
                    'Authorization': f'Basic {auth_string}',
                    'Content-Type': 'application/json'
                }
            else:
                return {
                    'success': False,
                    'error': 'TestRazorpayTemplate requires API credentials in format: key:secret',
                    'operation': operation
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

    async def _execute_create_orders(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """POST /v1/orders"""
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

    async def _execute_get_orders(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """GET /v1/orders/{order_id}"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/v1/orders/{order_id}''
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
                        'error': f'Required parameter {param} not provided for get_orders',
                        'operation': 'get_orders',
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
                        'operation': 'get_orders',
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
                        'error': f'get_orders failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_orders',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_orders error: {str(e)}',
                'operation': 'get_orders'
            }

    async def _execute_list_payments(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """GET /v1/payments"""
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

    async def _execute_create_customers(self, session, headers: Dict, base_url: str, query_data: Dict, params: Dict) -> Dict:
        """POST /v1/customers"""
        try:
            # Use clean params directly - no extraction needed
            # params already extracted in execute() method
            
            # Standard parameter processing
            print(f"[{op_name}] Processing {{len(params)}} parameters")
            
            # Build endpoint URL
            endpoint = f''/v1/customers''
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
                        'error': f'Required parameter {param} not provided for create_customers',
                        'operation': 'create_customers',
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
                        'operation': 'create_customers',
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
                        'error': f'create_customers failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_customers',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_customers error: {str(e)}',
                'operation': 'create_customers'
            }