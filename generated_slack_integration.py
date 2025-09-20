"""
Slack Integration Node
=======================
Comprehensive Slack API integration for API operations including admin.apps, admin.apps.approved, admin.apps.requests, and more.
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
            description="Interact with Slack API operations including admin.apps, admin.apps.approved, admin.apps.requests, and more",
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
                                "admin_apps_approve",
                                "admin_apps_approved_list",
                                "admin_apps_requests_list",
                                "admin_apps_restrict",
                                "admin_apps_restricted_list",
                                "admin_conversations_archive",
                                "admin_conversations_converttoprivate",
                                "admin_conversations_create",
                                "admin_conversations_delete",
                                "admin_conversations_disconnectshared",
                                "admin_conversations_ekm_listoriginalconnectedchannelinfo",
                                "admin_conversations_getconversationprefs",
                                "admin_conversations_getteams",
                                "admin_conversations_invite",
                                "admin_conversations_rename",
                                "admin_conversations_restrictaccess_addgroup",
                                "admin_conversations_restrictaccess_listgroups",
                                "admin_conversations_restrictaccess_removegroup",
                                "admin_conversations_search",
                                "admin_conversations_setconversationprefs"
                            ],
                            "default": "admin_apps_approve",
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
                                        "name": "admin_apps_approve Example",
                                        "description": "Approve an app for installation on a workspace.",
                                        "config": {
                                                            "operation": "admin_apps_approve",
                                                            "token": "example_token",
                                                            "app_id": "example_app_id",
                                                            "request_id": "example_request_id"
                                        }
                    },
                    {
                                        "name": "admin_apps_approved_list Example",
                                        "description": "List approved apps for an org or workspace.",
                                        "config": {
                                                            "operation": "admin_apps_approved_list",
                                                            "token": "example_token",
                                                            "limit": "example_limit",
                                                            "cursor": "example_cursor"
                                        }
                    },
                    {
                                        "name": "admin_apps_requests_list Example",
                                        "description": "List app requests for a team/workspace.",
                                        "config": {
                                                            "operation": "admin_apps_requests_list",
                                                            "token": "example_token",
                                                            "limit": "example_limit",
                                                            "cursor": "example_cursor"
                                        }
                    }
],
                defaults={
                    "operation": "admin_apps_approve",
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
            operation = self.config.get('operation', 'admin_apps_approve')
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
        
        if operation == 'admin_apps_approve':
            return await self._admin_apps_approve(session, headers, base_url)
        
        if operation == 'admin_apps_approved_list':
            return await self._admin_apps_approved_list(session, headers, base_url)
        
        if operation == 'admin_apps_requests_list':
            return await self._admin_apps_requests_list(session, headers, base_url)
        
        if operation == 'admin_apps_restrict':
            return await self._admin_apps_restrict(session, headers, base_url)
        
        if operation == 'admin_apps_restricted_list':
            return await self._admin_apps_restricted_list(session, headers, base_url)
        
        if operation == 'admin_conversations_archive':
            return await self._admin_conversations_archive(session, headers, base_url)
        
        if operation == 'admin_conversations_converttoprivate':
            return await self._admin_conversations_converttoprivate(session, headers, base_url)
        
        if operation == 'admin_conversations_create':
            return await self._admin_conversations_create(session, headers, base_url)
        
        if operation == 'admin_conversations_delete':
            return await self._admin_conversations_delete(session, headers, base_url)
        
        if operation == 'admin_conversations_disconnectshared':
            return await self._admin_conversations_disconnectshared(session, headers, base_url)
        
        
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }
    
    async def _admin_apps_approve(self, session, headers: dict, base_url: str) -> dict:
        """Approve an app for installation on a workspace."""
        url = f'{base_url}/admin.apps.approve'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'admin_apps_approve',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Approve an app for installation on a workspace. failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _admin_apps_approved_list(self, session, headers: dict, base_url: str) -> dict:
        """List approved apps for an org or workspace."""
        url = f'{base_url}/admin.apps.approved.list'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'admin_apps_approved_list',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'List approved apps for an org or workspace. failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _admin_apps_requests_list(self, session, headers: dict, base_url: str) -> dict:
        """List app requests for a team/workspace."""
        url = f'{base_url}/admin.apps.requests.list'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'admin_apps_requests_list',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'List app requests for a team/workspace. failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _admin_apps_restrict(self, session, headers: dict, base_url: str) -> dict:
        """Restrict an app for installation on a workspace."""
        url = f'{base_url}/admin.apps.restrict'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'admin_apps_restrict',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Restrict an app for installation on a workspace. failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _admin_apps_restricted_list(self, session, headers: dict, base_url: str) -> dict:
        """List restricted apps for an org or workspace."""
        url = f'{base_url}/admin.apps.restricted.list'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'admin_apps_restricted_list',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'List restricted apps for an org or workspace. failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _admin_conversations_archive(self, session, headers: dict, base_url: str) -> dict:
        """Archive a public or private channel."""
        url = f'{base_url}/admin.conversations.archive'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'admin_conversations_archive',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Archive a public or private channel. failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _admin_conversations_converttoprivate(self, session, headers: dict, base_url: str) -> dict:
        """Convert a public channel to a private channel."""
        url = f'{base_url}/admin.conversations.convertToPrivate'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'admin_conversations_converttoprivate',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Convert a public channel to a private channel. failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _admin_conversations_create(self, session, headers: dict, base_url: str) -> dict:
        """Create a public or private channel-based conversation."""
        url = f'{base_url}/admin.conversations.create'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'admin_conversations_create',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Create a public or private channel-based conversation. failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _admin_conversations_delete(self, session, headers: dict, base_url: str) -> dict:
        """Delete a public or private channel."""
        url = f'{base_url}/admin.conversations.delete'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'admin_conversations_delete',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Delete a public or private channel. failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _admin_conversations_disconnectshared(self, session, headers: dict, base_url: str) -> dict:
        """Disconnect a connected channel from one or more workspaces."""
        url = f'{base_url}/admin.conversations.disconnectShared'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'admin_conversations_disconnectshared',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Disconnect a connected channel from one or more workspaces. failed: {error_text}',
                    'status_code': response.status
                }
    
    
    def generate_code(self, language: str = "python") -> str:
        operation = self.config.get('operation', 'admin_apps_approve')
        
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
