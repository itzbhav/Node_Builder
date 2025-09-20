"""
Slack Integration Node
=======================
Comprehensive Slack API integration for general.
"""

from typing import Dict, Any, List, Optional, TYPE_CHECKING
import json
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

if TYPE_CHECKING:
    import aiohttp


class SlackIntegrationNode(BaseNode):
    """Comprehensive Slack API integration node"""
    
    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="slack_integration",
            name="Slack Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with Slack general",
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
                    "properties": 
                        "api_token": {
                            "type": "string",
                            "title": "Slack API Token",
                            "description": "Your Slack API token or key",
                            "format": "password"
                        },
                        "operation": {
                            "type": "string",
                            "enum": [
                                "conversations_list",
                                "chat_postmessage",
                                "users_info",
                                "conversations_create",
                                "files_upload"
                            ],
                            "default": "conversations_list",
                            "title": "Operation",
                            "description": "The Slack API operation to perform"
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
                        },
                    "required": ["api_token", "operation"],
                    "additionalProperties": False
                },
                examples=[
                    {
                                        "name": "Conversations List Example",
                                        "description": "List all conversations in the workspace",
                                        "config": {
                                                            "operation": "conversations_list"
                                        }
                    },
                    {
                                        "name": "Chat Postmessage Example",
                                        "description": "Send a message to a channel",
                                        "config": {
                                                            "operation": "chat_postmessage"
                                        }
                    },
                    {
                                        "name": "Users Info Example",
                                        "description": "Get information about a user",
                                        "config": {
                                                            "operation": "users_info"
                                        }
                    }
],
                defaults={
                    "operation": "conversations_list",
                    "retry_attempts": 3,
                    "timeout_seconds": 30
}
            )
        )
    
    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute Slack API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime
        
        try:
            # Get inputs
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})
            
            # Get configuration
            api_token = self.config.get('api_token', '')
            operation = self.config.get('operation', 'conversations_list')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
            
            if not api_token:
                return {
                    'success': False,
                    'error': 'Slack API token is required',
                    'operation': operation
                }
            
            # Setup headers
            headers = {
                'Authorization': f'Bearer {api_token}',
                'Content-Type': 'application/json'
            }
            
            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(session, headers, operation, query_data)
                        
                        # Set outputs properly
                        if result.get('success', False):
                            # Success output
                            return {
                                'result': result,
                                'status': 'success',
                                'execution_time': datetime.now().isoformat()
                            }
                        else:
                            # Error output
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
                'error': f'Slack integration failed: {str(e)}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }
    
    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific Slack operation"""
        base_url = 'https://slack.com/api'
        
        if operation == 'conversations_list':
            return await self._conversations_list(session, headers, base_url)
        
        if operation == 'chat_postmessage':
            return await self._chat_postmessage(session, headers, base_url)
        
        if operation == 'users_info':
            return await self._users_info(session, headers, base_url)
        
        if operation == 'conversations_create':
            return await self._conversations_create(session, headers, base_url)
        
        if operation == 'files_upload':
            return await self._files_upload(session, headers, base_url)
        
        
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }
    
    async def _conversations_list(self, session, headers: dict, base_url: str) -> dict:
        """List all conversations in the workspace"""
        url = f'{base_url}/conversations.list'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'conversations_list',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'List all conversations in the workspace failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _chat_postmessage(self, session, headers: dict, base_url: str) -> dict:
        """Send a message to a channel"""
        url = f'{base_url}/chat.postMessage'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'chat_postmessage',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Send a message to a channel failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _users_info(self, session, headers: dict, base_url: str) -> dict:
        """Get information about a user"""
        url = f'{base_url}/users.info'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'users_info',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Get information about a user failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _conversations_create(self, session, headers: dict, base_url: str) -> dict:
        """Create a new conversation"""
        url = f'{base_url}/conversations.create'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'conversations_create',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Create a new conversation failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _files_upload(self, session, headers: dict, base_url: str) -> dict:
        """Upload a file to Slack"""
        url = f'{base_url}/files.upload'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'files_upload',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Upload a file to Slack failed: {error_text}',
                    'status_code': response.status
                }
    
    
    def generate_code(self, language: str = "python") -> str:
        operation = self.config.get('operation', 'conversations_list')
        
        return f'''
async def {self.node_id.replace('-', '_')}(input_data, context):
    """Slack integration - {operation}"""
    import aiohttp
    import asyncio
    
    # Configuration
    api_token = "{self.config.get('api_token', 'YOUR_SLACK_TOKEN')}"
    operation = "{operation}"
    
    headers = {{
        'Authorization': f'Bearer {{api_token}}',
        'Content-Type': 'application/json'
    }}
    
    base_url = 'https://slack.com/api'
    
    try:
        async with aiohttp.ClientSession() as session:
            # Add operation-specific logic here
            url = f'{{base_url}}/{{operation}}'
            
            async with session.post(url, headers=headers, json=input_data) as response:
                if response.status == 200:
                    data = await response.json()
                    return {{
                        'success': True,
                        'data': data
                    }}
                else:
                    return {{'success': False, 'error': f'Request failed: {{response.status}}'}}
                    
    except Exception as e:
        return {{'success': False, 'error': str(e)}}
'''
