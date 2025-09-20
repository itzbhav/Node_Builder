"""
Discord Integration Node
=======================
Comprehensive Discord API integration for general.
"""

from typing import Dict, Any, List, Optional, TYPE_CHECKING
import json
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

if TYPE_CHECKING:
    import aiohttp


class DiscordIntegrationNode(BaseNode):
    """Comprehensive Discord API integration node"""
    
    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="discord_integration",
            name="Discord Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with Discord general",
            icon="🎮",
            inputs=[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the Discord operation"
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
                    description="Discord API response"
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
                            "title": "Discord API Token",
                            "description": "Your Discord API token or key",
                            "format": "password"
                        },
                        "operation": {
                            "type": "string",
                            "enum": [
                                "_channels_channel_id_messages",
                                "_guilds_guild_id"
                            ],
                            "default": "_channels_channel_id_messages",
                            "title": "Operation",
                            "description": "The Discord API operation to perform"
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
                                        "name": "Messages Example",
                                        "description": "Send message",
                                        "config": {
                                                            "operation": "_channels_channel_id_messages"
                                        }
                    },
                    {
                                        "name": "{Guild Id} Example",
                                        "description": "Get guild info",
                                        "config": {
                                                            "operation": "_guilds_guild_id"
                                        }
                    }
],
                defaults={
                    "operation": "_channels_channel_id_messages",
                    "retry_attempts": 3,
                    "timeout_seconds": 30
}
            )
        )
    
    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute Discord API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime
        
        try:
            # Get inputs
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})
            
            # Get configuration
            api_token = self.config.get('api_token', '')
            operation = self.config.get('operation', '_channels_channel_id_messages')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
            
            if not api_token:
                return {
                    'success': False,
                    'error': 'Discord API token is required',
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
                'error': f'Discord integration failed: {str(e)}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }
    
    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific Discord operation"""
        base_url = 'https://discord.com/api/v10'
        
        if operation == '_channels_channel_id_messages':
            return await self.__channels_channel_id_messages(session, headers, base_url)
        
        if operation == '_guilds_guild_id':
            return await self.__guilds_guild_id(session, headers, base_url)
        
        
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }
    
    async def __channels_channel_id_messages(self, session, headers: dict, base_url: str) -> dict:
        """Send message"""
        url = f'{base_url}/channels/{channel_id}/messages'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': '_channels_channel_id_messages',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Send message failed: {error_text}',
                    'status_code': response.status
                }
    
    async def __guilds_guild_id(self, session, headers: dict, base_url: str) -> dict:
        """Get guild info"""
        url = f'{base_url}/guilds/{guild_id}'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': '_guilds_guild_id',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Get guild info failed: {error_text}',
                    'status_code': response.status
                }
    
    
    def generate_code(self, language: str = "python") -> str:
        operation = self.config.get('operation', '_channels_channel_id_messages')
        
        return f'''
async def {self.node_id.replace('-', '_')}(input_data, context):
    """Discord integration - {operation}"""
    import aiohttp
    import asyncio
    
    # Configuration
    api_token = "{self.config.get('api_token', 'YOUR_DISCORD_TOKEN')}"
    operation = "{operation}"
    
    headers = {{
        'Authorization': f'Bearer {{api_token}}',
        'Content-Type': 'application/json'
    }}
    
    base_url = 'https://discord.com/api/v10'
    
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
