"""
Notion Integration Node
=======================
Notion integration for AgentBuilder - Enhanced Version
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class NotionIntegrationNode(BaseNode):
    """Notion integration node with enhanced error handling"""

    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="notion_integration",
            name="Notion Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with Notion APIs with comprehensive error handling",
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
                    description="Additional query parameters and data"
                )
            ],
            outputs=[
                NodePort(
                    id="result",
                    name="Result",
                    type="object",
                    description="Notion API response with detailed information"
                ),
                NodePort(
                    id="error",
                    name="Error",
                    type="object",
                    description="Comprehensive error information if operation fails"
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
                    "get_pages",
                    "update_pages",
                    "create_query"
],
                            "default": "create_pages",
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
        """Execute Notion API operation with enhanced error handling"""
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
                    'operation': operation,
                    'execution_time': datetime.now().isoformat()
                }

            # Setup headers with platform-specific requirements
            headers = {
                'Authorization': f'Bearer {api_token}',
                'Content-Type': 'application/json',
                'Notion-Version': '2022-06-28'
            }

            # Execute operation with exponential backoff retry
            for attempt in range(retry_attempts + 1):
                try:
                    timeout_config = aiohttp.ClientTimeout(total=timeout_seconds)
                    async with aiohttp.ClientSession(timeout=timeout_config) as session:
                        result = await self._execute_operation(session, headers, operation, query_data)

                        if result.get('success', False):
                            return {
                                'result': result,
                                'status': 'success',
                                'execution_time': datetime.now().isoformat(),
                                'attempt': attempt + 1,
                                'total_attempts': retry_attempts + 1
                            }
                        else:
                            # If it's a client error (4xx), don't retry
                            if result.get('status_code', 0) >= 400 and result.get('status_code', 0) < 500:
                                return {
                                    'error': result,
                                    'status': 'error',
                                    'execution_time': datetime.now().isoformat(),
                                    'attempt': attempt + 1,
                                    'no_retry_reason': 'Client error (4xx status code)'
                                }
                            
                            # For server errors (5xx) or other issues, continue retrying
                            if attempt < retry_attempts:
                                wait_time = 2 ** attempt
                                await asyncio.sleep(wait_time)
                                continue
                            else:
                                return {
                                    'error': result,
                                    'status': 'error',
                                    'execution_time': datetime.now().isoformat(),
                                    'attempt': attempt + 1,
                                    'total_attempts': retry_attempts + 1,
                                    'retry_exhausted': True
                                }

                except asyncio.TimeoutError:
                    if attempt < retry_attempts:
                        wait_time = 2 ** attempt
                        await asyncio.sleep(wait_time)
                        continue
                    return {
                        'success': False,
                        'error': f'Request timeout after {timeout_seconds} seconds',
                        'operation': operation,
                        'execution_time': datetime.now().isoformat(),
                        'total_attempts': retry_attempts + 1,
                        'timeout_seconds': timeout_seconds
                    }
                except Exception as e:
                    if attempt < retry_attempts:
                        wait_time = 2 ** attempt
                        await asyncio.sleep(wait_time)
                        continue
                    return {
                        'success': False,
                        'error': f'Operation failed after {retry_attempts + 1} attempts: {str(e)}',
                        'operation': operation,
                        'execution_time': datetime.now().isoformat(),
                        'total_attempts': retry_attempts + 1
                    }

        except Exception as e:
            return {
                'success': False,
                'error': f'Notion integration failed: {str(e)}',
                'operation': operation if 'operation' in locals() else 'unknown',
                'execution_time': datetime.now().isoformat()
            }

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific Notion operation with comprehensive error handling"""
        base_url = 'https://api.notion.com'

        if operation == "create_pages":\n            return await self._create_pages(session, headers, base_url, query_data)\n        if operation == "get_pages":\n            return await self._get_pages(session, headers, base_url, query_data)\n        if operation == "update_pages":\n            return await self._update_pages(session, headers, base_url, query_data)\n        if operation == "create_query":\n            return await self._create_query(session, headers, base_url, query_data)
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation,
                'supported_operations': ["create_pages", "get_pages", "update_pages", "create_query"],
                'execution_time': datetime.now().isoformat()
            }

    def generate_code(self, language: str = "python") -> str:
        """Generate code for this node"""
        operation = self.config.get('operation', 'create_pages')
        return f"""
# Notion Integration - {operation}
import aiohttp
import asyncio
from datetime import datetime

api_token = "{self.config.get('api_token', 'YOUR_API_TOKEN')}"
headers = {
    'Authorization': f'Bearer {{api_token}}',
    'Content-Type': 'application/json',
                'Notion-Version': '2022-06-28'
}

async def execute_create_pages():
    async with aiohttp.ClientSession() as session:
        # Enhanced implementation for {operation}
        try:
            # Your Notion API call here
            async with session.request(
                method='GET',
                url='https://api.notion.com/api/endpoint',
                headers=headers
            ) as response:
                if response.status < 400:
                    return await response.json()
                else:
                    raise Exception(f'API error: {response.status}')
        except Exception as e:
            print(f'Error: {e}')
            return None

# Execute the operation
result = asyncio.run(execute_create_pages())
print(result)
"""

    async def _create_pages(self, session, headers: dict, base_url: str, query_data: dict = None) -> dict:
        """Execute create_pages operation - Create a new page in Notion"""
        import asyncio
        import aiohttp
        import re
        
        try:
            params = query_data.copy() if query_data else {}
            endpoint = '/v1/pages'
            
            # Handle path parameters
            path_params = re.findall(r'\{(\w+)\}', endpoint)
            for param_key in path_params:
                if param_key in params:
                    param_value = params.pop(param_key)
                    endpoint = endpoint.replace(f'{{{{param_key}}}}', str(param_value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param_key} not provided for create_pages',
                        'operation': 'create_pages',
                        'required_params': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make request with appropriate method
            request_kwargs = {
                'method': 'POST',
                'url': url,
                'headers': headers
            }
            
            if 'POST' in ['POST', 'PATCH', 'PUT'] and params:
                request_kwargs['json'] = params
            elif 'POST' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.request(**request_kwargs) as response:
                # Handle response
                if response.status < 400:
                    try:
                        data = await response.json()
                        return {
                            'success': True,
                            'operation': 'create_pages',
                            'data': data,
                            'status_code': response.status,
                            'url': url,
                            'method': 'POST',
                            'execution_time': datetime.now().isoformat()
                        }
                    except ValueError:
                        # Handle non-JSON responses
                        text = await response.text()
                        return {
                            'success': True,
                            'operation': 'create_pages',
                            'data': {'response': text},
                            'status_code': response.status,
                            'url': url,
                            'method': 'POST',
                            'execution_time': datetime.now().isoformat()
                        }
                else:
                    # Handle error responses
                    try:
                        error_data = await response.json()
                        error_message = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_message = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_pages failed: {error_message}',
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST',
                        'operation': 'create_pages',
                        'execution_time': datetime.now().isoformat()
                    }
                    
        except asyncio.TimeoutError:
            return {
                'success': False,
                'error': f'create_pages request timed out',
                'operation': 'create_pages',
                'url': url if 'url' in locals() else 'unknown',
                'method': 'POST',
                'execution_time': datetime.now().isoformat()
            }
        except aiohttp.ClientError as e:
            return {
                'success': False,
                'error': f'create_pages client error: {str(e)}',
                'operation': 'create_pages',
                'url': url if 'url' in locals() else 'unknown',
                'method': 'POST',
                'execution_time': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'success': False,
                'error': f'create_pages unexpected error: {str(e)}',
                'operation': 'create_pages',
                'url': url if 'url' in locals() else 'unknown',
                'method': 'POST',
                'execution_time': datetime.now().isoformat()
            }\n\n    async def _get_pages(self, session, headers: dict, base_url: str, query_data: dict = None) -> dict:
        """Execute get_pages operation - Retrieve a page by ID"""
        import asyncio
        import aiohttp
        import re
        
        try:
            params = query_data.copy() if query_data else {}
            endpoint = '/v1/pages/{page_id}'
            
            # Handle path parameters
            path_params = re.findall(r'\{(\w+)\}', endpoint)
            for param_key in path_params:
                if param_key in params:
                    param_value = params.pop(param_key)
                    endpoint = endpoint.replace(f'{{{{param_key}}}}', str(param_value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param_key} not provided for get_pages',
                        'operation': 'get_pages',
                        'required_params': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make request with appropriate method
            request_kwargs = {
                'method': 'GET',
                'url': url,
                'headers': headers
            }
            
            if 'GET' in ['POST', 'PATCH', 'PUT'] and params:
                request_kwargs['json'] = params
            elif 'GET' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.request(**request_kwargs) as response:
                # Handle response
                if response.status < 400:
                    try:
                        data = await response.json()
                        return {
                            'success': True,
                            'operation': 'get_pages',
                            'data': data,
                            'status_code': response.status,
                            'url': url,
                            'method': 'GET',
                            'execution_time': datetime.now().isoformat()
                        }
                    except ValueError:
                        # Handle non-JSON responses
                        text = await response.text()
                        return {
                            'success': True,
                            'operation': 'get_pages',
                            'data': {'response': text},
                            'status_code': response.status,
                            'url': url,
                            'method': 'GET',
                            'execution_time': datetime.now().isoformat()
                        }
                else:
                    # Handle error responses
                    try:
                        error_data = await response.json()
                        error_message = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_message = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'get_pages failed: {error_message}',
                        'status_code': response.status,
                        'url': url,
                        'method': 'GET',
                        'operation': 'get_pages',
                        'execution_time': datetime.now().isoformat()
                    }
                    
        except asyncio.TimeoutError:
            return {
                'success': False,
                'error': f'get_pages request timed out',
                'operation': 'get_pages',
                'url': url if 'url' in locals() else 'unknown',
                'method': 'GET',
                'execution_time': datetime.now().isoformat()
            }
        except aiohttp.ClientError as e:
            return {
                'success': False,
                'error': f'get_pages client error: {str(e)}',
                'operation': 'get_pages',
                'url': url if 'url' in locals() else 'unknown',
                'method': 'GET',
                'execution_time': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'success': False,
                'error': f'get_pages unexpected error: {str(e)}',
                'operation': 'get_pages',
                'url': url if 'url' in locals() else 'unknown',
                'method': 'GET',
                'execution_time': datetime.now().isoformat()
            }\n\n    async def _update_pages(self, session, headers: dict, base_url: str, query_data: dict = None) -> dict:
        """Execute update_pages operation - Update an existing page"""
        import asyncio
        import aiohttp
        import re
        
        try:
            params = query_data.copy() if query_data else {}
            endpoint = '/v1/pages/{page_id}'
            
            # Handle path parameters
            path_params = re.findall(r'\{(\w+)\}', endpoint)
            for param_key in path_params:
                if param_key in params:
                    param_value = params.pop(param_key)
                    endpoint = endpoint.replace(f'{{{{param_key}}}}', str(param_value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param_key} not provided for update_pages',
                        'operation': 'update_pages',
                        'required_params': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make request with appropriate method
            request_kwargs = {
                'method': 'PATCH',
                'url': url,
                'headers': headers
            }
            
            if 'PATCH' in ['POST', 'PATCH', 'PUT'] and params:
                request_kwargs['json'] = params
            elif 'PATCH' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.request(**request_kwargs) as response:
                # Handle response
                if response.status < 400:
                    try:
                        data = await response.json()
                        return {
                            'success': True,
                            'operation': 'update_pages',
                            'data': data,
                            'status_code': response.status,
                            'url': url,
                            'method': 'PATCH',
                            'execution_time': datetime.now().isoformat()
                        }
                    except ValueError:
                        # Handle non-JSON responses
                        text = await response.text()
                        return {
                            'success': True,
                            'operation': 'update_pages',
                            'data': {'response': text},
                            'status_code': response.status,
                            'url': url,
                            'method': 'PATCH',
                            'execution_time': datetime.now().isoformat()
                        }
                else:
                    # Handle error responses
                    try:
                        error_data = await response.json()
                        error_message = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_message = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'update_pages failed: {error_message}',
                        'status_code': response.status,
                        'url': url,
                        'method': 'PATCH',
                        'operation': 'update_pages',
                        'execution_time': datetime.now().isoformat()
                    }
                    
        except asyncio.TimeoutError:
            return {
                'success': False,
                'error': f'update_pages request timed out',
                'operation': 'update_pages',
                'url': url if 'url' in locals() else 'unknown',
                'method': 'PATCH',
                'execution_time': datetime.now().isoformat()
            }
        except aiohttp.ClientError as e:
            return {
                'success': False,
                'error': f'update_pages client error: {str(e)}',
                'operation': 'update_pages',
                'url': url if 'url' in locals() else 'unknown',
                'method': 'PATCH',
                'execution_time': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'success': False,
                'error': f'update_pages unexpected error: {str(e)}',
                'operation': 'update_pages',
                'url': url if 'url' in locals() else 'unknown',
                'method': 'PATCH',
                'execution_time': datetime.now().isoformat()
            }\n\n    async def _create_query(self, session, headers: dict, base_url: str, query_data: dict = None) -> dict:
        """Execute create_query operation - Query a database"""
        import asyncio
        import aiohttp
        import re
        
        try:
            params = query_data.copy() if query_data else {}
            endpoint = '/v1/databases/{database_id}/query'
            
            # Handle path parameters
            path_params = re.findall(r'\{(\w+)\}', endpoint)
            for param_key in path_params:
                if param_key in params:
                    param_value = params.pop(param_key)
                    endpoint = endpoint.replace(f'{{{{param_key}}}}', str(param_value))
                else:
                    return {
                        'success': False,
                        'error': f'Required parameter {param_key} not provided for create_query',
                        'operation': 'create_query',
                        'required_params': path_params
                    }
            
            url = f'{base_url}{endpoint}'
            
            # Make request with appropriate method
            request_kwargs = {
                'method': 'POST',
                'url': url,
                'headers': headers
            }
            
            if 'POST' in ['POST', 'PATCH', 'PUT'] and params:
                request_kwargs['json'] = params
            elif 'POST' == 'GET' and params:
                request_kwargs['params'] = params
            
            async with session.request(**request_kwargs) as response:
                # Handle response
                if response.status < 400:
                    try:
                        data = await response.json()
                        return {
                            'success': True,
                            'operation': 'create_query',
                            'data': data,
                            'status_code': response.status,
                            'url': url,
                            'method': 'POST',
                            'execution_time': datetime.now().isoformat()
                        }
                    except ValueError:
                        # Handle non-JSON responses
                        text = await response.text()
                        return {
                            'success': True,
                            'operation': 'create_query',
                            'data': {'response': text},
                            'status_code': response.status,
                            'url': url,
                            'method': 'POST',
                            'execution_time': datetime.now().isoformat()
                        }
                else:
                    # Handle error responses
                    try:
                        error_data = await response.json()
                        error_message = error_data.get('message', error_data.get('error', str(error_data)))
                    except:
                        error_message = await response.text()
                    
                    return {
                        'success': False,
                        'error': f'create_query failed: {error_message}',
                        'status_code': response.status,
                        'url': url,
                        'method': 'POST',
                        'operation': 'create_query',
                        'execution_time': datetime.now().isoformat()
                    }
                    
        except asyncio.TimeoutError:
            return {
                'success': False,
                'error': f'create_query request timed out',
                'operation': 'create_query',
                'url': url if 'url' in locals() else 'unknown',
                'method': 'POST',
                'execution_time': datetime.now().isoformat()
            }
        except aiohttp.ClientError as e:
            return {
                'success': False,
                'error': f'create_query client error: {str(e)}',
                'operation': 'create_query',
                'url': url if 'url' in locals() else 'unknown',
                'method': 'POST',
                'execution_time': datetime.now().isoformat()
            }
        except Exception as e:
            return {
                'success': False,
                'error': f'create_query unexpected error: {str(e)}',
                'operation': 'create_query',
                'url': url if 'url' in locals() else 'unknown',
                'method': 'POST',
                'execution_time': datetime.now().isoformat()
            }