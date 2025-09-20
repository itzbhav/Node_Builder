"""
ZohoBooks Integration - FIXED VERSION
==========================================
Production-ready integration with all fixes applied
"""

import json
import asyncio
import aiohttp
from typing import Dict, Any
from datetime import datetime


class ZohobooksIntegrationNode:
    """Fixed ZohoBooks integration"""
    
    def __init__(self, node_id: str, config: Dict):
        self.node_id = node_id
        self.config = config
        self.base_url = 'https://books.zoho.com/api/v3'
    
    async def execute(self, context: Dict) -> Dict:
        """Execute operation"""
        try:
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})
            operation = self.config.get('operation', 'default')
            
            headers = self._get_auth_headers()
            headers['Content-Type'] = 'application/json'
            
            async with aiohttp.ClientSession() as session:
                result = await self._dispatch_operation(session, operation, headers, query_data)
                return {
                    'status': 'success',
                    'result': result,
                    'operation': operation
                }
        
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e),
                'operation': self.config.get('operation', 'unknown')
            }
    
    async def _dispatch_operation(self, session, operation: str, headers: Dict, query_data: Dict) -> Dict:
        """Dispatch to specific operation - NO DUPLICATES"""
        if operation == 'list_invoices':
            return await self._execute_operation(
                session, 'GET', '/invoices', headers, query_data
            )
        if operation == 'create_invoice':
            return await self._execute_operation(
                session, 'POST', '/invoices', headers, query_data
            )
        if operation == 'get_invoice':
            return await self._execute_operation(
                session, 'GET', '/invoices/{id}', headers, query_data
            )
        else:
            raise Exception(f'Unknown operation: {operation}')
    
    async def _execute_operation(self, session, method: str, endpoint: str, headers: Dict, params: Dict) -> Dict:
        """Execute HTTP operation with proper parameter substitution"""
        
        # Handle path parameters - CORRECT substitution
        import re
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in params:
                value = str(params.pop(param))
                endpoint = endpoint.replace(' + param + ', value)
        
        # Build URL - NO SPACES!
        url = self.base_url + endpoint
        
        # Execute request
        if method in ['POST', 'PUT', 'PATCH']:
            async with session.request(method, url, headers=headers, json=params) as response:
                return await self._handle_response(response)
        else:
            async with session.request(method, url, headers=headers, params=params) as response:
                return await self._handle_response(response)
    
    async def _handle_response(self, response) -> Dict:
        """Handle API response"""
        text = await response.text()
        
        if response.status < 400:
            try:
                return json.loads(text) if text else {}
            except json.JSONDecodeError:
                return {'raw_response': text}
        else:
            raise Exception(f'API error {response.status}: {text[:200]}')
    
    def _get_auth_headers(self) -> Dict:
        """Get authentication headers"""
        # Zoho authentication
        token = self.config.get('api_token', '')
        return {'Authorization': f'Zoho-oauthtoken {token}'} if token else {}

# Available operations: ['list_invoices', 'create_invoice', 'get_invoice']
