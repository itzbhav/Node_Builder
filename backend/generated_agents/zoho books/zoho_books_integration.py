"""
Zoho Books Integration Node
=======================
Zoho Books integration for AgentBuilder  
Generated with 11 operations
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
import re
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class ZohoBooksIntegrationNode(BaseNode):
    """Zoho Books integration node"""
    
    # OPERATIONS mapping for Agent Builder
    OPERATIONS = {
        "list_users": "list_users",
        "get_users": "get_users",
        "get_activate": "get_activate",
        "get_deactivate": "get_deactivate",
        "list_organizations": "list_organizations",
        "get_organizations": "get_organizations",
        "list_projects": "list_projects",
        "get_projects": "get_projects",
        "get_clone": "get_clone",
        "list_teams": "list_teams",
        "get_teams": "get_teams"
    }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.base_url = 'https://books.zoho.com/api'

    @classmethod
    def get_definition(cls) -> NodeDefinition:
        return NodeDefinition(
            id="zoho_books_integration",
            name="Zoho Books Integration",
            category=NodeCategory.INTEGRATION,
            node_type="integration",
            description="Interact with Zoho Books APIs",
            icon="🔗",
            inputs=[
                NodePort(id="trigger", name="Trigger", type="any", required=True),
                NodePort(id="query_data", name="Query Data", type="object", required=False)
            ],
            outputs=[
                NodePort(id="result", name="Result", type="object"),
                NodePort(id="error", name="Error", type="object")
            ],
            config=NodeConfig(
                schema={
                    "type": "object",
                    "properties": {
                        "api_credentials": {
                            "type": "string",
                            "title": "Zoho Books API Credentials",
                            "format": "password"
                        },
                        "operation": {
                            "type": "string",
                            "enum": ["list_users", "get_users", "get_activate", "get_deactivate", "list_organizations", "get_organizations", "list_projects", "get_projects", "get_clone", "list_teams", "get_teams"],
                            "default": "list_users"
                        },
                        "retry_attempts": {"type": "integer", "default": 3},
                        "timeout_seconds": {"type": "integer", "default": 30}
                    },
                    "required": ["api_credentials", "operation"]
                }
            ),
            config_schema={
                "type": "object",
                "properties": {
                    "api_credentials": {
                        "type": "string",
                        "title": "Zoho Books API Credentials",
                        "format": "password"
                    },
                    "operation": {
                        "type": "string",
                        "enum": [
    "list_users",
    "get_users",
    "get_activate",
    "get_deactivate",
    "list_organizations",
    "get_organizations",
    "list_projects",
    "get_projects",
    "get_clone",
    "list_teams",
    "get_teams"
],
                        "default": "list_users"
                    },
                    "retry_attempts": {"type": "integer", "default": 3},
                    "timeout_seconds": {"type": "integer", "default": 30}
                },
                "required": ["api_credentials", "operation"]
            }
        )

    async def execute(self, context: Dict[str, Any]) -> Any:
        try:
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})
            params = query_data.get('parameters', {})
            
            operation = query_data.get('tool_name') or self.config.get('operation', 'list_users')
            api_credentials = self.config.get('api_credentials', '')
            api_token = self.config.get('api_token', '')  # Backwards compatibility
            
            if not api_credentials and not api_token:
                return {'success': False, 'error': 'API credentials required'}

            # Setup headers
            auth_token = api_credentials or api_token
            headers = {
                'Authorization': f'Zoho-oauthtoken {auth_token}',
                'Content-Type': 'application/json'
            }

            async with aiohttp.ClientSession() as session:
                return await self._execute_operation(session, headers, operation, query_data, params)

        except Exception as e:
            return {'success': False, 'error': f'Integration failed: {str(e)}'}

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
        base_url = self.base_url
        
        if operation == 'list_users':\n            return await self._list_users(session, headers, base_url, query_data, params)\n        elif operation == 'get_users':\n            return await self._get_users(session, headers, base_url, query_data, params)\n        elif operation == 'get_activate':\n            return await self._get_activate(session, headers, base_url, query_data, params)\n        elif operation == 'get_deactivate':\n            return await self._get_deactivate(session, headers, base_url, query_data, params)\n        elif operation == 'list_organizations':\n            return await self._list_organizations(session, headers, base_url, query_data, params)\n        elif operation == 'get_organizations':\n            return await self._get_organizations(session, headers, base_url, query_data, params)\n        elif operation == 'list_projects':\n            return await self._list_projects(session, headers, base_url, query_data, params)\n        elif operation == 'get_projects':\n            return await self._get_projects(session, headers, base_url, query_data, params)\n        elif operation == 'get_clone':\n            return await self._get_clone(session, headers, base_url, query_data, params)\n        elif operation == 'list_teams':\n            return await self._list_teams(session, headers, base_url, query_data, params)\n        elif operation == 'get_teams':\n            return await self._get_teams(session, headers, base_url, query_data, params)
        else:
            return {'success': False, 'error': f'Unsupported operation: {operation}'}

    async def _list_users(self, session, headers: dict, base_url: str, query_data: dict, params: dict) -> dict:
        """Execute List Users operation"""
        try:
            endpoint = '/api/v1/users'
            url = base_url + endpoint
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                async with session.get(url, headers=headers, json=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'list_users', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'list_users failed: {error_msg}', 'status_code': response.status}
            else:
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'list_users', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'list_users failed: {error_msg}', 'status_code': response.status}
        except Exception as e:
            return {'success': False, 'error': f'list_users error: {str(e)}'}\n\n    async def _get_users(self, session, headers: dict, base_url: str, query_data: dict, params: dict) -> dict:
        """Execute Get Users operation"""
        try:
            endpoint = '/api/v1/users/{id}'
            url = base_url + endpoint
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                async with session.get(url, headers=headers, json=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_users', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_users failed: {error_msg}', 'status_code': response.status}
            else:
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_users', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_users failed: {error_msg}', 'status_code': response.status}
        except Exception as e:
            return {'success': False, 'error': f'get_users error: {str(e)}'}\n\n    async def _get_activate(self, session, headers: dict, base_url: str, query_data: dict, params: dict) -> dict:
        """Execute Get Activate operation"""
        try:
            endpoint = '/api/v1/users/{id}/activate'
            url = base_url + endpoint
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                async with session.get(url, headers=headers, json=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_activate', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_activate failed: {error_msg}', 'status_code': response.status}
            else:
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_activate', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_activate failed: {error_msg}', 'status_code': response.status}
        except Exception as e:
            return {'success': False, 'error': f'get_activate error: {str(e)}'}\n\n    async def _get_deactivate(self, session, headers: dict, base_url: str, query_data: dict, params: dict) -> dict:
        """Execute Get Deactivate operation"""
        try:
            endpoint = '/api/v1/users/{id}/deactivate'
            url = base_url + endpoint
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                async with session.get(url, headers=headers, json=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_deactivate', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_deactivate failed: {error_msg}', 'status_code': response.status}
            else:
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_deactivate', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_deactivate failed: {error_msg}', 'status_code': response.status}
        except Exception as e:
            return {'success': False, 'error': f'get_deactivate error: {str(e)}'}\n\n    async def _list_organizations(self, session, headers: dict, base_url: str, query_data: dict, params: dict) -> dict:
        """Execute List Organizations operation"""
        try:
            endpoint = '/api/v1/organizations'
            url = base_url + endpoint
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                async with session.get(url, headers=headers, json=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'list_organizations', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'list_organizations failed: {error_msg}', 'status_code': response.status}
            else:
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'list_organizations', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'list_organizations failed: {error_msg}', 'status_code': response.status}
        except Exception as e:
            return {'success': False, 'error': f'list_organizations error: {str(e)}'}\n\n    async def _get_organizations(self, session, headers: dict, base_url: str, query_data: dict, params: dict) -> dict:
        """Execute Get Organizations operation"""
        try:
            endpoint = '/api/v1/organizations/{id}'
            url = base_url + endpoint
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                async with session.get(url, headers=headers, json=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_organizations', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_organizations failed: {error_msg}', 'status_code': response.status}
            else:
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_organizations', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_organizations failed: {error_msg}', 'status_code': response.status}
        except Exception as e:
            return {'success': False, 'error': f'get_organizations error: {str(e)}'}\n\n    async def _list_projects(self, session, headers: dict, base_url: str, query_data: dict, params: dict) -> dict:
        """Execute List Projects operation"""
        try:
            endpoint = '/api/v1/projects'
            url = base_url + endpoint
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                async with session.get(url, headers=headers, json=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'list_projects', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'list_projects failed: {error_msg}', 'status_code': response.status}
            else:
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'list_projects', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'list_projects failed: {error_msg}', 'status_code': response.status}
        except Exception as e:
            return {'success': False, 'error': f'list_projects error: {str(e)}'}\n\n    async def _get_projects(self, session, headers: dict, base_url: str, query_data: dict, params: dict) -> dict:
        """Execute Get Projects operation"""
        try:
            endpoint = '/api/v1/projects/{id}'
            url = base_url + endpoint
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                async with session.get(url, headers=headers, json=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_projects', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_projects failed: {error_msg}', 'status_code': response.status}
            else:
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_projects', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_projects failed: {error_msg}', 'status_code': response.status}
        except Exception as e:
            return {'success': False, 'error': f'get_projects error: {str(e)}'}\n\n    async def _get_clone(self, session, headers: dict, base_url: str, query_data: dict, params: dict) -> dict:
        """Execute Get Clone operation"""
        try:
            endpoint = '/api/v1/projects/{id}/clone'
            url = base_url + endpoint
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                async with session.get(url, headers=headers, json=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_clone', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_clone failed: {error_msg}', 'status_code': response.status}
            else:
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_clone', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_clone failed: {error_msg}', 'status_code': response.status}
        except Exception as e:
            return {'success': False, 'error': f'get_clone error: {str(e)}'}\n\n    async def _list_teams(self, session, headers: dict, base_url: str, query_data: dict, params: dict) -> dict:
        """Execute List Teams operation"""
        try:
            endpoint = '/api/v1/teams'
            url = base_url + endpoint
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                async with session.get(url, headers=headers, json=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'list_teams', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'list_teams failed: {error_msg}', 'status_code': response.status}
            else:
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'list_teams', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'list_teams failed: {error_msg}', 'status_code': response.status}
        except Exception as e:
            return {'success': False, 'error': f'list_teams error: {str(e)}'}\n\n    async def _get_teams(self, session, headers: dict, base_url: str, query_data: dict, params: dict) -> dict:
        """Execute Get Teams operation"""
        try:
            endpoint = '/api/v1/teams/{id}'
            url = base_url + endpoint
            
            if 'GET' in ['POST', 'PUT', 'PATCH']:
                async with session.get(url, headers=headers, json=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_teams', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_teams failed: {error_msg}', 'status_code': response.status}
            else:
                async with session.get(url, headers=headers, params=params) as response:
                    if response.status < 400:
                        data = await response.json() if response.content_type == 'application/json' else {'response': await response.text()}
                        return {'success': True, 'operation': 'get_teams', 'data': data, 'status_code': response.status}
                    else:
                        error_msg = await response.text()
                        return {'success': False, 'error': f'get_teams failed: {error_msg}', 'status_code': response.status}
        except Exception as e:
            return {'success': False, 'error': f'get_teams error: {str(e)}'}