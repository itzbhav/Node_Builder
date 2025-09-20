"""
Fixed Master Claude Generator - Simple Working Version
======================================================
Fixes the critical issues identified:
1. NO duplicate operations
2. Proper URL formatting
3. Correct parameter substitution
4. API-specific authentication
"""

import os
import json
from typing import Dict, List, Any, Optional
from datetime import datetime


class FixedMasterClaudeGenerator:
    """Simple but production-ready integration generator"""
    
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
    
    def generate_integration(self, 
                            platform_name: str,
                            capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate production-ready integration code"""
        
        print(f"🔧 Generating FIXED {platform_name} integration...")
        
        # Remove duplicates
        clean_capabilities = self._remove_duplicates(capabilities)
        
        # Generate code
        code = self._generate_clean_code(platform_name, clean_capabilities)
        
        return {
            'success': True,
            'platform': platform_name,
            'total_capabilities': len(clean_capabilities),
            'files': {
                f'{platform_name.lower()}_integration.py': code,
                'requirements.txt': 'aiohttp>=3.8.0\naiofiles',
                'README.md': f'# {platform_name} Integration\n\nProduction-ready integration.'
            }
        }
    
    def _remove_duplicates(self, capabilities: List[Dict]) -> List[Dict]:
        """Remove duplicate operations"""
        seen_operations = set()
        clean = []
        
        for cap in capabilities:
            operation = cap.get('operation', cap.get('name', 'unknown'))
            if operation not in seen_operations:
                seen_operations.add(operation)
                clean.append(cap)
        
        return clean
    
    def _generate_clean_code(self, platform_name: str, capabilities: List[Dict]) -> str:
        """Generate clean, working integration code"""
        
        # Create operation mapping
        operations = {}
        for cap in capabilities:
            op_name = cap.get('operation', cap.get('name', 'unknown'))
            operations[op_name] = {
                'method': cap.get('method', 'GET'),
                'endpoint': cap.get('endpoint', cap.get('path', '/api')),
                'description': cap.get('description', '')
            }
        
        # Generate auth headers based on platform
        if platform_name.lower() == 'zoho' or 'zoho' in platform_name.lower():
            auth_code = '''        # Zoho authentication
        token = self.config.get('api_token', '')
        return {'Authorization': f'Zoho-oauthtoken {token}'} if token else {}'''
        elif platform_name.lower() == 'razorpay':
            auth_code = '''        # Razorpay Basic Auth
        key = self.config.get('api_key', '')
        secret = self.config.get('api_secret', '')
        if key and secret:
            import base64
            auth_str = base64.b64encode(f'{key}:{secret}'.encode()).decode()
            return {'Authorization': f'Basic {auth_str}'}
        return {}'''
        else:
            auth_code = '''        # Bearer token authentication
        token = self.config.get('api_token', '')
        return {'Authorization': f'Bearer {token}'} if token else {}'''
        
        # Generate base URL
        if 'zoho' in platform_name.lower():
            base_url = 'https://books.zoho.com/api/v3'
        elif 'razorpay' in platform_name.lower():
            base_url = 'https://api.razorpay.com/v1'
        else:
            base_url = f'https://api.{platform_name.lower()}.com'
        
        # Generate operations dispatcher without duplicates
        dispatcher_lines = []
        for op_name, op_info in operations.items():
            dispatcher_lines.append(f'''        if operation == '{op_name}':
            return await self._execute_operation(
                session, '{op_info['method']}', '{op_info['endpoint']}', headers, query_data
            )''')
        
        dispatcher_code = '\n'.join(dispatcher_lines)
        
        # Generate the complete code
        code = f'''"""
{platform_name} Integration - FIXED VERSION
==========================================
Production-ready integration with all fixes applied
"""

import json
import asyncio
import aiohttp
from typing import Dict, Any
from datetime import datetime


class {platform_name.title()}IntegrationNode:
    """Fixed {platform_name} integration"""
    
    def __init__(self, node_id: str, config: Dict):
        self.node_id = node_id
        self.config = config
        self.base_url = '{base_url}'
    
    async def execute(self, context: Dict) -> Dict:
        """Execute operation"""
        try:
            inputs = context.get('inputs', {{}})
            query_data = inputs.get('query_data', {{}})
            operation = self.config.get('operation', 'default')
            
            headers = self._get_auth_headers()
            headers['Content-Type'] = 'application/json'
            
            async with aiohttp.ClientSession() as session:
                result = await self._dispatch_operation(session, operation, headers, query_data)
                return {{
                    'status': 'success',
                    'result': result,
                    'operation': operation
                }}
        
        except Exception as e:
            return {{
                'status': 'error',
                'error': str(e),
                'operation': self.config.get('operation', 'unknown')
            }}
    
    async def _dispatch_operation(self, session, operation: str, headers: Dict, query_data: Dict) -> Dict:
        """Dispatch to specific operation - NO DUPLICATES"""
{dispatcher_code}
        else:
            raise Exception(f'Unknown operation: {{operation}}')
    
    async def _execute_operation(self, session, method: str, endpoint: str, headers: Dict, params: Dict) -> Dict:
        """Execute HTTP operation with proper parameter substitution"""
        
        # Handle path parameters - CORRECT substitution
        import re
        path_params = re.findall(r'{{(\\w+)}}', endpoint)
        for param in path_params:
            if param in params:
                value = str(params.pop(param))
                endpoint = endpoint.replace('{' + param + '}', value)
        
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
                return json.loads(text) if text else {{}}
            except json.JSONDecodeError:
                return {{'raw_response': text}}
        else:
            raise Exception(f'API error {{response.status}}: {{text[:200]}}')
    
    def _get_auth_headers(self) -> Dict:
        """Get authentication headers"""
{auth_code}

# Available operations: {list(operations.keys())}
'''
        
        return code


# Test the fixed generator
if __name__ == "__main__":
    generator = FixedMasterClaudeGenerator()
    
    test_capabilities = [
        {'operation': 'list_invoices', 'method': 'GET', 'endpoint': '/invoices', 'description': 'List invoices'},
        {'operation': 'create_invoice', 'method': 'POST', 'endpoint': '/invoices', 'description': 'Create invoice'},
        {'operation': 'get_invoice', 'method': 'GET', 'endpoint': '/invoices/{id}', 'description': 'Get invoice by ID'},
        {'operation': 'list_invoices', 'method': 'GET', 'endpoint': '/invoices', 'description': 'Duplicate - should be removed'}
    ]
    
    result = generator.generate_integration('ZohoBooks', test_capabilities)
    
    print(f"✅ Generated with {result['total_capabilities']} operations")
    
    # Save the code
    with open('zohobooks_fixed_simple.py', 'w') as f:
        f.write(result['files']['zohobooks_integration.py'])
    
    print("💾 Saved to zohobooks_fixed_simple.py")