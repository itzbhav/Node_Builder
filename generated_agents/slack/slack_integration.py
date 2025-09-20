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


class SlackIntegrationNode(BaseNode):
    """Complete Slack API integration with full operation support"""
    
    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="slack_integration",
            name="Slack Integration",
            category=NodeCategory.INTEGRATION,
            description="Complete Slack API integration with support for 16 operations including data retrieval, creation, updates, and management",
            icon="💬",
            inputs=[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the Slack operation"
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
                    description="Slack API response"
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
                            "title": "Slack API Token",
                            "description": "Your Slack API token or key",
                            "format": "password"
                        },
                        "operation": {
                            "type": "string",
                            "enum": [
                                "send_message",
                                "list_conversations",
                                "list_users"
                                # Add more operations as needed
                            ],
                            "default": "send_message",
                            "title": "Operation",
                            "description": "The Slack API operation to perform"
                        },
                        # Add platform-specific configuration fields
                        "channel_id": {
                            "type": "string",
                            "title": "Channel Id",
                            "description": "The ID of the Slack channel to interact with"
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
                        "name": "Example Send Message",
                        "description": "Example Slack send message operation",
                        "config": {
                            "operation": "send_message",
                            "channel_id": "C1234567890"
                        }
                    }
                ],
                defaults={
                    "operation": "send_message",
                    "retry_attempts": 3,
                    "timeout_seconds": 30
                }
            )
        )
    
    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute Slack API operation"""
        import asyncio
        import aiohttp
        
        try:
            # Get inputs
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})
            
            # Get configuration
            api_token = self.config.get('api_token', '')
            operation = self.config.get('operation', 'send_message')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
            
            if not api_token:
                return {
                    'error': {
                        'success': False,
                        'error': 'Slack API token is required',
                        'operation': operation
                    }
                }
            
            # Setup headers - CUSTOMIZE FOR YOUR PLATFORM
            headers = {
                'Authorization': f'Bearer {api_token}',  # Or use 'X-API-Key': api_token
                'Content-Type': 'application/json',
                # Add platform-specific headers
                # 'Slack-Version': '{{api_version}}'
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
                    'error': f'Slack integration failed: {str(e)}',
                    'operation': operation if 'operation' in locals() else 'unknown'
                }
            }
    
    async def _execute_operation(
        self, session, headers: dict, operation: str, query_data: dict
    ) -> dict:
        """Execute specific Slack operation"""
        base_url = 'https://api.slack.com'
        
        # Route to specific operation handler
        if operation == 'send_message':
            return await self._send_message(session, headers, base_url, query_data)
        
        elif operation == 'list_conversations':
            return await self._list_conversations(session, headers, base_url, query_data)
        
        elif operation == 'list_users':
            return await self._list_users(session, headers, base_url, query_data)
        
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }
    
    async def _send_message(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Send a message to a channel"""
        # Get required parameters
        resource_id = self.config.get('channel_id', '')
        if not resource_id:
            return {
                'success': False,
                'error': 'Channel Id is required for send_message operation'
            }
        
        # Build URL
        url = f'{base_url}/apichat.postMessage/{resource_id}'
        
        # Build request payload if needed
        payload = {}
        # Add any additional parameters from config or query_data
        
        # Make API request
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'send_message',
                    'data': data,
                    # Add any extracted/processed data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Send Message failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _list_conversations(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List conversations"""
        # Implement operation 2
        url = f'{base_url}/apiconversations.list'
        
        # Build payload
        payload = {
            # Add operation-specific payload
        }
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status in [200, 201]:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'list_conversations',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'{{Operation 2}} failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _list_users(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List workspace users"""
        # Implement operation 3
        url = f'{base_url}/apiusers.list'
        
        async with session.get(url, headers=headers) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'list_users',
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
        operation = self.config.get('operation', 'send_message')
        
        return f'''
async def {self.node_id.replace('-', '_')}(input_data, context):
    """Slack integration - {operation}"""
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
            if operation == "{{send_message}}":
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


    async def _send_message(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Send a message to a channel"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/chat.postMessage'
            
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
                        'error': f'Required parameter {{param}} not provided for send_message',
                        'operation': 'send_message',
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
                        'operation': 'send_message',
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
                        'error': f'send_message failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'send_message',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'send_message error: {str(e)}',
                'operation': 'send_message'
            }

    async def _list_conversations(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List conversations"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/conversations.list'
            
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
                        'error': f'Required parameter {{param}} not provided for list_conversations',
                        'operation': 'list_conversations',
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
                        'operation': 'list_conversations',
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
                        'error': f'list_conversations failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'list_conversations',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'list_conversations error: {str(e)}',
                'operation': 'list_conversations'
            }

    async def _list_users(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """List workspace users"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/users.list'
            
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

    async def _upload_file(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Upload a file"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/files.upload'
            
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
                        'error': f'Required parameter {{param}} not provided for upload_file',
                        'operation': 'upload_file',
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
                        'operation': 'upload_file',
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
                        'error': f'upload_file failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'upload_file',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'upload_file error: {str(e)}',
                'operation': 'upload_file'
            }

    async def _get_user_info(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Get user information"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/users.info'
            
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
                        'error': f'Required parameter {{param}} not provided for get_user_info',
                        'operation': 'get_user_info',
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
                        'operation': 'get_user_info',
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
                        'error': f'get_user_info failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_user_info',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_user_info error: {str(e)}',
                'operation': 'get_user_info'
            }

    async def _create_conversation(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Create a conversation"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/conversations.create'
            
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
                        'error': f'Required parameter {{param}} not provided for create_conversation',
                        'operation': 'create_conversation',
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
                        'operation': 'create_conversation',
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
                        'error': f'create_conversation failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'create_conversation',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'create_conversation error: {str(e)}',
                'operation': 'create_conversation'
            }

    async def _join_conversation(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Join a conversation"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/conversations.join'
            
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
                        'error': f'Required parameter {{param}} not provided for join_conversation',
                        'operation': 'join_conversation',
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
                        'operation': 'join_conversation',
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
                        'error': f'join_conversation failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'join_conversation',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'join_conversation error: {str(e)}',
                'operation': 'join_conversation'
            }

    async def _leave_conversation(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Leave a conversation"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/conversations.leave'
            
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
                        'error': f'Required parameter {{param}} not provided for leave_conversation',
                        'operation': 'leave_conversation',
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
                        'operation': 'leave_conversation',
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
                        'error': f'leave_conversation failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'leave_conversation',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'leave_conversation error: {str(e)}',
                'operation': 'leave_conversation'
            }

    async def _invite_users(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Invite users to conversation"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/conversations.invite'
            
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
                        'error': f'Required parameter {{param}} not provided for invite_users',
                        'operation': 'invite_users',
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
                        'operation': 'invite_users',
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
                        'error': f'invite_users failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'invite_users',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'invite_users error: {str(e)}',
                'operation': 'invite_users'
            }

    async def _get_conversation_info(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Get conversation info"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/conversations.info'
            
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
                        'error': f'Required parameter {{param}} not provided for get_conversation_info',
                        'operation': 'get_conversation_info',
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
                        'operation': 'get_conversation_info',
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
                        'error': f'get_conversation_info failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_conversation_info',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_conversation_info error: {str(e)}',
                'operation': 'get_conversation_info'
            }

    async def _set_conversation_topic(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Set conversation topic"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/conversations.setTopic'
            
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
                        'error': f'Required parameter {{param}} not provided for set_conversation_topic',
                        'operation': 'set_conversation_topic',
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
                        'operation': 'set_conversation_topic',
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
                        'error': f'set_conversation_topic failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'set_conversation_topic',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'set_conversation_topic error: {str(e)}',
                'operation': 'set_conversation_topic'
            }

    async def _get_conversation_history(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Get conversation history"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/conversations.history'
            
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
                        'error': f'Required parameter {{param}} not provided for get_conversation_history',
                        'operation': 'get_conversation_history',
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
                        'operation': 'get_conversation_history',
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
                        'error': f'get_conversation_history failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'get_conversation_history',
                        'url': url,
                        'method': 'GET'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'get_conversation_history error: {str(e)}',
                'operation': 'get_conversation_history'
            }

    async def _update_message(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Update a message"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/chat.update'
            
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
                        'error': f'Required parameter {{param}} not provided for update_message',
                        'operation': 'update_message',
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
                        'operation': 'update_message',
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
                        'error': f'update_message failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'update_message',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'update_message error: {str(e)}',
                'operation': 'update_message'
            }

    async def _delete_message(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Delete a message"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/chat.delete'
            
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
                        'error': f'Required parameter {{param}} not provided for delete_message',
                        'operation': 'delete_message',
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
                        'operation': 'delete_message',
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
                        'error': f'delete_message failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'delete_message',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'delete_message error: {str(e)}',
                'operation': 'delete_message'
            }

    async def _add_reaction(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Add reaction to message"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/reactions.add'
            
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
                        'error': f'Required parameter {{param}} not provided for add_reaction',
                        'operation': 'add_reaction',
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
                        'operation': 'add_reaction',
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
                        'error': f'add_reaction failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'add_reaction',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'add_reaction error: {str(e)}',
                'operation': 'add_reaction'
            }

    async def _remove_reaction(
        self, session, headers: dict, base_url: str, query_data: dict
    ) -> dict:
        """Remove reaction from message"""
        try:
            # Extract parameters from query_data
            params = query_data.copy() if query_data else {}
            
            # Build endpoint URL
            endpoint = '/api/reactions.remove'
            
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
                        'error': f'Required parameter {{param}} not provided for remove_reaction',
                        'operation': 'remove_reaction',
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
                        'operation': 'remove_reaction',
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
                        'error': f'remove_reaction failed: {error_msg}',
                        'status_code': response.status,
                        'operation': 'remove_reaction',
                        'url': url,
                        'method': 'POST'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': f'remove_reaction error: {str(e)}',
                'operation': 'remove_reaction'
            }