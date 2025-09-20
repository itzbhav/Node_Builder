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
                                "conversations_create",
                                "conversations_info",
                                "conversations_members",
                                "conversations_join",
                                "chat_postmessage",
                                "chat_update",
                                "chat_delete",
                                "users_list",
                                "users_info",
                                "files_upload",
                                "files_list",
                                "reactions_add",
                                "team_info",
                                "auth_test"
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
                                        "description": "List conversations",
                                        "config": {
                                                            "operation": "conversations_list"
                                        }
                    },
                    {
                                        "name": "Conversations Create Example",
                                        "description": "Create conversation",
                                        "config": {
                                                            "operation": "conversations_create"
                                        }
                    },
                    {
                                        "name": "Conversations Info Example",
                                        "description": "Get conversation info",
                                        "config": {
                                                            "operation": "conversations_info"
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
        
        if operation == 'conversations_create':
            return await self._conversations_create(session, headers, base_url)
        
        if operation == 'conversations_info':
            return await self._conversations_info(session, headers, base_url)
        
        if operation == 'conversations_members':
            return await self._conversations_members(session, headers, base_url)
        
        if operation == 'conversations_join':
            return await self._conversations_join(session, headers, base_url)
        
        if operation == 'chat_postmessage':
            return await self._chat_postmessage(session, headers, base_url)
        
        if operation == 'chat_update':
            return await self._chat_update(session, headers, base_url)
        
        if operation == 'chat_delete':
            return await self._chat_delete(session, headers, base_url)
        
        if operation == 'users_list':
            return await self._users_list(session, headers, base_url)
        
        if operation == 'users_info':
            return await self._users_info(session, headers, base_url)
        
        
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }
    
    async def _conversations_list(self, session, headers: dict, base_url: str) -> dict:
        """List conversations"""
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
                    'error': f'List conversations failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _conversations_create(self, session, headers: dict, base_url: str) -> dict:
        """Create conversation"""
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
                    'error': f'Create conversation failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _conversations_info(self, session, headers: dict, base_url: str) -> dict:
        """Get conversation info"""
        url = f'{base_url}/conversations.info'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'conversations_info',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Get conversation info failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _conversations_members(self, session, headers: dict, base_url: str) -> dict:
        """List conversation members"""
        url = f'{base_url}/conversations.members'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'conversations_members',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'List conversation members failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _conversations_join(self, session, headers: dict, base_url: str) -> dict:
        """Join conversation"""
        url = f'{base_url}/conversations.join'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'conversations_join',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Join conversation failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _chat_postmessage(self, session, headers: dict, base_url: str) -> dict:
        """Send message"""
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
                    'error': f'Send message failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _chat_update(self, session, headers: dict, base_url: str) -> dict:
        """Update message"""
        url = f'{base_url}/chat.update'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'chat_update',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Update message failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _chat_delete(self, session, headers: dict, base_url: str) -> dict:
        """Delete message"""
        url = f'{base_url}/chat.delete'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'chat_delete',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Delete message failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _users_list(self, session, headers: dict, base_url: str) -> dict:
        """List users"""
        url = f'{base_url}/users.list'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'users_list',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'List users failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _users_info(self, session, headers: dict, base_url: str) -> dict:
        """Get user info"""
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
                    'error': f'Get user info failed: {error_text}',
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
