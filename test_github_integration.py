"""
GitHub Integration Node
=======================
Comprehensive GitHub API integration for API operations including meta, security-advisories, apps, and more.
"""

from typing import Dict, Any, List, Optional, TYPE_CHECKING
import json
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

if TYPE_CHECKING:
    import aiohttp


class GithubIntegrationNode(BaseNode):
    """Comprehensive GitHub API integration node"""
    
    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="github_integration",
            name="GitHub Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with GitHub API operations including meta, security-advisories, apps, and more",
            icon="🐙",
            inputs=[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the GitHub operation"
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
                    description="GitHub API response"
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
                            "title": "GitHub API Token",
                            "description": "Your GitHub API token or key",
                            "format": "password"
                        },
                        "operation": {
                            "type": "string",
                            "enum": [
                                "metaroot",
                                "security_advisorieslist_global_advisories",
                                "security_advisoriesget_global_advisory",
                                "appsget_authenticated",
                                "appscreate_from_manifest",
                                "appsget_webhook_config_for_app",
                                "appsupdate_webhook_config_for_app",
                                "appslist_webhook_deliveries",
                                "appsget_webhook_delivery",
                                "appsredeliver_webhook_delivery",
                                "appslist_installation_requests_for_authenticated_app",
                                "appslist_installations",
                                "appsget_installation",
                                "appsdelete_installation",
                                "appscreate_installation_access_token",
                                "appssuspend_installation",
                                "appsunsuspend_installation",
                                "appsdelete_authorization",
                                "appscheck_token",
                                "appsreset_token"
                            ],
                            "default": "meta/root",
                            "title": "Operation",
                            "description": "The GitHub API operation to perform"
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
                                        "name": "meta/root Example",
                                        "description": "GitHub API Root",
                                        "config": {
                                                            "operation": "metaroot"
                                        }
                    },
                    {
                                        "name": "security-advisories/list-global-advisories Example",
                                        "description": "List global security advisories",
                                        "config": {
                                                            "operation": "security_advisorieslist_global_advisories",
                                                            "ghsa_id": "example_ghsa_id",
                                                            "type": "example_type",
                                                            "cve_id": "example_cve_id"
                                        }
                    },
                    {
                                        "name": "security-advisories/get-global-advisory Example",
                                        "description": "Get a global security advisory",
                                        "config": {
                                                            "operation": "security_advisoriesget_global_advisory",
                                                            "ghsa_id": "example_ghsa_id"
                                        }
                    }
],
                defaults={
                    "operation": "meta/root",
                    "retry_attempts": 3,
                    "timeout_seconds": 30
}
            )
        )
    
    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute GitHub API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime
        
        try:
            # Get inputs
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})
            
            # Get configuration
            api_token = self.config.get('api_token', '')
            operation = self.config.get('operation', 'meta/root')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
            
            if not api_token:
                return {
                    'success': False,
                    'error': 'GitHub API token is required',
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
                'error': f'GitHub integration failed: {str(e)}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }
    
    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific GitHub operation"""
        base_url = 'https://api.github.com'
        
        if operation == 'metaroot':
            return await self._metaroot(session, headers, base_url)
        
        if operation == 'security_advisorieslist_global_advisories':
            return await self._security_advisorieslist_global_advisories(session, headers, base_url)
        
        if operation == 'security_advisoriesget_global_advisory':
            return await self._security_advisoriesget_global_advisory(session, headers, base_url)
        
        if operation == 'appsget_authenticated':
            return await self._appsget_authenticated(session, headers, base_url)
        
        if operation == 'appscreate_from_manifest':
            return await self._appscreate_from_manifest(session, headers, base_url)
        
        if operation == 'appsget_webhook_config_for_app':
            return await self._appsget_webhook_config_for_app(session, headers, base_url)
        
        if operation == 'appsupdate_webhook_config_for_app':
            return await self._appsupdate_webhook_config_for_app(session, headers, base_url)
        
        if operation == 'appslist_webhook_deliveries':
            return await self._appslist_webhook_deliveries(session, headers, base_url)
        
        if operation == 'appsget_webhook_delivery':
            return await self._appsget_webhook_delivery(session, headers, base_url)
        
        if operation == 'appsredeliver_webhook_delivery':
            return await self._appsredeliver_webhook_delivery(session, headers, base_url)
        
        
        else:
            return {
                'success': False,
                'error': f'Unsupported operation: {operation}',
                'operation': operation
            }
    
    async def _metaroot(self, session, headers: dict, base_url: str) -> dict:
        """GitHub API Root"""
        url = f'{base_url}/'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'metaroot',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'GitHub API Root failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _security_advisorieslist_global_advisories(self, session, headers: dict, base_url: str) -> dict:
        """List global security advisories"""
        url = f'{base_url}/advisories'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'security_advisorieslist_global_advisories',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'List global security advisories failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _security_advisoriesget_global_advisory(self, session, headers: dict, base_url: str) -> dict:
        """Get a global security advisory"""
        url = f'{base_url}/advisories/{ghsa_id}'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'security_advisoriesget_global_advisory',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Get a global security advisory failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _appsget_authenticated(self, session, headers: dict, base_url: str) -> dict:
        """Get the authenticated app"""
        url = f'{base_url}/app'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'appsget_authenticated',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Get the authenticated app failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _appscreate_from_manifest(self, session, headers: dict, base_url: str) -> dict:
        """Create a GitHub App from a manifest"""
        url = f'{base_url}/app-manifests/{code}/conversions'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'appscreate_from_manifest',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Create a GitHub App from a manifest failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _appsget_webhook_config_for_app(self, session, headers: dict, base_url: str) -> dict:
        """Get a webhook configuration for an app"""
        url = f'{base_url}/app/hook/config'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'appsget_webhook_config_for_app',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Get a webhook configuration for an app failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _appsupdate_webhook_config_for_app(self, session, headers: dict, base_url: str) -> dict:
        """Update a webhook configuration for an app"""
        url = f'{base_url}/app/hook/config'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.patch(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'appsupdate_webhook_config_for_app',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Update a webhook configuration for an app failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _appslist_webhook_deliveries(self, session, headers: dict, base_url: str) -> dict:
        """List deliveries for an app webhook"""
        url = f'{base_url}/app/hook/deliveries'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'appslist_webhook_deliveries',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'List deliveries for an app webhook failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _appsget_webhook_delivery(self, session, headers: dict, base_url: str) -> dict:
        """Get a delivery for an app webhook"""
        url = f'{base_url}/app/hook/deliveries/{delivery_id}'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.get(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'appsget_webhook_delivery',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Get a delivery for an app webhook failed: {error_text}',
                    'status_code': response.status
                }
    
    async def _appsredeliver_webhook_delivery(self, session, headers: dict, base_url: str) -> dict:
        """Redeliver a delivery for an app webhook"""
        url = f'{base_url}/app/hook/deliveries/{delivery_id}/attempts'
        
        payload = {}
        # Add operation-specific parameters here
        
        async with session.post(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {
                    'success': True,
                    'operation': 'appsredeliver_webhook_delivery',
                    'data': data
                }
            else:
                error_text = await response.text()
                return {
                    'success': False,
                    'error': f'Redeliver a delivery for an app webhook failed: {error_text}',
                    'status_code': response.status
                }
    
    
    def generate_code(self, language: str = "python") -> str:
        operation = self.config.get('operation', 'meta/root')
        
        return f'''
async def {self.node_id.replace('-', '_')}(input_data, context):
    """GitHub integration - {operation}"""
    import aiohttp
    import asyncio
    
    # Configuration
    api_token = "{self.config.get('api_token', 'YOUR_GITHUB_TOKEN')}"
    operation = "{operation}"
    
    headers = {{
        'Authorization': f'Bearer {{api_token}}',
        'Content-Type': 'application/json'
    }}
    
    base_url = 'https://api.github.com'
    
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
