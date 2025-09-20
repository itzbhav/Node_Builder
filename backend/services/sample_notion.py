"""
Notion Integration
===========================
Auto-generated with 3 operations
See notion.json for operation details
"""

import json
import re
import asyncio
import aiohttp
from typing import Dict, Any, List
from datetime import datetime


class NotionIntegration:
    """
    Notion integration
    Operations defined in notion.json
    """
    
    # Available operations (validated for uniqueness)
    OPERATIONS = [
        "create_pages",
        "get_pages",
        "update_pages"
]
    
    def __init__(self, config: Dict):
        self.config = config
        self.base_url = self._get_base_url()
    
    def _get_base_url(self) -> str:
        """Get base URL for Notion"""
        platform_lower = 'notion'
        
        # Platform-specific URLs
        if 'notion' in platform_lower:
            return 'https://api.notion.com/v1'
        elif 'zoho' in platform_lower or 'books' in platform_lower:
            return 'https://books.zoho.com/api/v3'
        elif 'razorpay' in platform_lower:
            return 'https://api.razorpay.com/v1'
        else:
            return self.config.get('base_url', f'https://api.{platform_lower}.com')
    
    async def execute(self, operation: str, params: Dict = None) -> Dict:
        """
        Execute operation
        
        Args:
            operation: Operation name from OPERATIONS list
            params: Parameters for the operation (see JSON docs)
        
        Returns:
            API response or error
        """
        
        if operation not in self.OPERATIONS:
            return {
                'success': False,
                'error': f'Invalid operation: {operation}'
            }
        
        try:
            params = params or {}
            headers = self._get_auth_headers()
            headers['Content-Type'] = 'application/json'
            
            async with aiohttp.ClientSession() as session:
                result = await self._dispatch_operation(
                    session, operation, headers, params
                )
                
                return {
                    'success': True,
                    'operation': operation,
                    'result': result
                }
                
        except Exception as e:
            return {
                'success': False,
                'operation': operation,
                'error': str(e)
            }
    
    async def _dispatch_operation(self, session, operation: str, headers: Dict, params: Dict) -> Dict:
        """Dispatch to operation method"""
        if operation == 'create_pages':
            return await self._execute_create_pages(session, headers, params)
        if operation == 'get_pages':
            return await self._execute_get_pages(session, headers, params)
        if operation == 'update_pages':
            return await self._execute_update_pages(session, headers, params)
        else:
            raise ValueError(f'Operation {operation} not implemented')
    
    def _get_auth_headers(self) -> Dict:
        """Get authentication headers"""
        platform_lower = 'notion'
        
        if 'zoho' in platform_lower:
            token = self.config.get('api_token', '')
            return {'Authorization': f'Zoho-oauthtoken {token}'} if token else {}
        elif 'razorpay' in platform_lower:
            import base64
            key = self.config.get('api_key', '')
            secret = self.config.get('api_secret', '')
            if key and secret:
                auth = base64.b64encode(f'{key}:{secret}'.encode()).decode()
                return {'Authorization': f'Basic {auth}'}
            return {}
        else:
            token = self.config.get('api_token', '')
            return {'Authorization': f'Bearer {token}'} if token else {}
    
    async def _handle_response(self, response) -> Dict:
        """Handle HTTP response"""
        text = await response.text()
        
        if response.status < 400:
            try:
                return json.loads(text) if text else {}
            except json.JSONDecodeError:
                return {'raw': text}
        else:
            raise Exception(f'API error {response.status}: {text[:200]}')

    async def _execute_create_pages(self, session, headers: Dict, params: Dict) -> Dict:
        """Create new pages or tasks in Notion workspace"""
        endpoint = '/pages'
        method = 'POST'
        
        # Handle path parameters
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in params:
                value = params.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH']:
            kwargs['json'] = params
        elif method == 'GET':
            kwargs['params'] = params
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)

    async def _execute_get_pages(self, session, headers: Dict, params: Dict) -> Dict:
        """Retrieve a specific Notion page by ID"""
        endpoint = '/pages/{page_id}'
        method = 'GET'
        
        # Handle path parameters
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in params:
                value = params.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH']:
            kwargs['json'] = params
        elif method == 'GET':
            kwargs['params'] = params
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)

    async def _execute_update_pages(self, session, headers: Dict, params: Dict) -> Dict:
        """Update existing Notion pages and properties"""
        endpoint = '/pages/{page_id}'
        method = 'PATCH'
        
        # Handle path parameters
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in params:
                value = params.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH']:
            kwargs['json'] = params
        elif method == 'GET':
            kwargs['params'] = params
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)
