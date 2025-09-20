"""
ZohoBooks Integration - Auto-Generated
============================================
Generated with uniform operation naming and JSON documentation
"""

import json
import asyncio
import aiohttp
from typing import Dict, Any, List
from datetime import datetime


class ZohobooksIntegration:
    """
    ZohoBooks integration with 10 operations
    See zohobooks.json for complete operation documentation
    """
    
    # Available operations (validated for uniqueness)
    OPERATIONS = [
        "list_invoices",
        "create_invoice",
        "get_invoice",
        "update_invoice",
        "delete_invoice",
        "list_contacts",
        "create_contact",
        "get_contact",
        "send_invoice",
        "mark_paid"
]
    
    def __init__(self, config: Dict):
        self.config = config
        self.base_url = self._get_base_url()
    
    def _get_base_url(self) -> str:
        """Get base URL for ZohoBooks"""
        # Add platform-specific URL logic here
        return self.config.get('base_url', 'https://api.zohobooks.com')
    
    async def execute(self, operation: str, context: Dict) -> Dict:
        """
        Execute operation with validation
        Operation must be one of: list_invoices, create_invoice, get_invoice, update_invoice, delete_invoice...
        """
        
        # VALIDATE operation name
        if operation not in self.OPERATIONS:
            return {
                'success': False,
                'error': f'Invalid operation: {operation}. Must be one of: {self.OPERATIONS}'
            }
        
        try:
            inputs = context.get('inputs', {})
            query_data = inputs.get('query_data', {})
            body_data = inputs.get('body_data', {})
            
            headers = self._get_auth_headers()
            headers['Content-Type'] = 'application/json'
            
            async with aiohttp.ClientSession() as session:
                # Dispatch to uniform operation name
                result = await self._dispatch_operation(
                    session, operation, headers, query_data, body_data
                )
                
                return {
                    'success': True,
                    'operation': operation,
                    'result': result,
                    'timestamp': datetime.now().isoformat()
                }
                
        except Exception as e:
            return {
                'success': False,
                'operation': operation,
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
    
    async def _dispatch_operation(self, session, operation: str, headers: Dict, 
                                  query_data: Dict, body_data: Dict) -> Dict:
        """Dispatch to operation method - UNIFORM NAMES"""
        if operation == 'list_invoices':
            return await self._execute_list_invoices(session, headers, query_data, body_data)
        if operation == 'create_invoice':
            return await self._execute_create_invoice(session, headers, query_data, body_data)
        if operation == 'get_invoice':
            return await self._execute_get_invoice(session, headers, query_data, body_data)
        if operation == 'update_invoice':
            return await self._execute_update_invoice(session, headers, query_data, body_data)
        if operation == 'delete_invoice':
            return await self._execute_delete_invoice(session, headers, query_data, body_data)
        if operation == 'list_contacts':
            return await self._execute_list_contacts(session, headers, query_data, body_data)
        if operation == 'create_contact':
            return await self._execute_create_contact(session, headers, query_data, body_data)
        if operation == 'get_contact':
            return await self._execute_get_contact(session, headers, query_data, body_data)
        if operation == 'send_invoice':
            return await self._execute_send_invoice(session, headers, query_data, body_data)
        if operation == 'mark_paid':
            return await self._execute_mark_paid(session, headers, query_data, body_data)
        else:
            raise ValueError(f'Operation {operation} not implemented')
    
    def _get_auth_headers(self) -> Dict:
        """Get authentication headers"""
        # Platform-specific auth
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

    async def _execute_list_invoices(self, session, headers: Dict, query_data: Dict, body_data: Dict) -> Dict:
        """List all invoices"""
        endpoint = '/invoices'
        method = 'GET'
        
        # Handle path parameters
        import re
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in query_data:
                value = query_data.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH'] and body_data:
            kwargs['json'] = body_data
        elif method == 'GET' and query_data:
            kwargs['params'] = query_data
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)

    async def _execute_create_invoice(self, session, headers: Dict, query_data: Dict, body_data: Dict) -> Dict:
        """Create a new invoice"""
        endpoint = '/invoices'
        method = 'POST'
        
        # Handle path parameters
        import re
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in query_data:
                value = query_data.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH'] and body_data:
            kwargs['json'] = body_data
        elif method == 'GET' and query_data:
            kwargs['params'] = query_data
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)

    async def _execute_get_invoice(self, session, headers: Dict, query_data: Dict, body_data: Dict) -> Dict:
        """Get invoice by ID"""
        endpoint = '/invoices/{invoice_id}'
        method = 'GET'
        
        # Handle path parameters
        import re
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in query_data:
                value = query_data.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH'] and body_data:
            kwargs['json'] = body_data
        elif method == 'GET' and query_data:
            kwargs['params'] = query_data
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)

    async def _execute_update_invoice(self, session, headers: Dict, query_data: Dict, body_data: Dict) -> Dict:
        """Update an invoice"""
        endpoint = '/invoices/{invoice_id}'
        method = 'PUT'
        
        # Handle path parameters
        import re
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in query_data:
                value = query_data.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH'] and body_data:
            kwargs['json'] = body_data
        elif method == 'GET' and query_data:
            kwargs['params'] = query_data
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)

    async def _execute_delete_invoice(self, session, headers: Dict, query_data: Dict, body_data: Dict) -> Dict:
        """Delete an invoice"""
        endpoint = '/invoices/{invoice_id}'
        method = 'DELETE'
        
        # Handle path parameters
        import re
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in query_data:
                value = query_data.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH'] and body_data:
            kwargs['json'] = body_data
        elif method == 'GET' and query_data:
            kwargs['params'] = query_data
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)

    async def _execute_list_contacts(self, session, headers: Dict, query_data: Dict, body_data: Dict) -> Dict:
        """List all contacts"""
        endpoint = '/contacts'
        method = 'GET'
        
        # Handle path parameters
        import re
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in query_data:
                value = query_data.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH'] and body_data:
            kwargs['json'] = body_data
        elif method == 'GET' and query_data:
            kwargs['params'] = query_data
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)

    async def _execute_create_contact(self, session, headers: Dict, query_data: Dict, body_data: Dict) -> Dict:
        """Create a new contact"""
        endpoint = '/contacts'
        method = 'POST'
        
        # Handle path parameters
        import re
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in query_data:
                value = query_data.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH'] and body_data:
            kwargs['json'] = body_data
        elif method == 'GET' and query_data:
            kwargs['params'] = query_data
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)

    async def _execute_get_contact(self, session, headers: Dict, query_data: Dict, body_data: Dict) -> Dict:
        """Get contact by ID"""
        endpoint = '/contacts/{contact_id}'
        method = 'GET'
        
        # Handle path parameters
        import re
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in query_data:
                value = query_data.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH'] and body_data:
            kwargs['json'] = body_data
        elif method == 'GET' and query_data:
            kwargs['params'] = query_data
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)

    async def _execute_send_invoice(self, session, headers: Dict, query_data: Dict, body_data: Dict) -> Dict:
        """Send invoice to customer"""
        endpoint = '/invoices/{invoice_id}/send'
        method = 'POST'
        
        # Handle path parameters
        import re
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in query_data:
                value = query_data.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH'] and body_data:
            kwargs['json'] = body_data
        elif method == 'GET' and query_data:
            kwargs['params'] = query_data
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)

    async def _execute_mark_paid(self, session, headers: Dict, query_data: Dict, body_data: Dict) -> Dict:
        """Mark invoice as paid"""
        endpoint = '/invoices/{invoice_id}/status/paid'
        method = 'POST'
        
        # Handle path parameters
        import re
        path_params = re.findall(r'{(\w+)}', endpoint)
        for param in path_params:
            if param in query_data:
                value = query_data.pop(param)
                endpoint = endpoint.replace('{' + param + '}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {'headers': headers}
        if method in ['POST', 'PUT', 'PATCH'] and body_data:
            kwargs['json'] = body_data
        elif method == 'GET' and query_data:
            kwargs['params'] = query_data
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)
