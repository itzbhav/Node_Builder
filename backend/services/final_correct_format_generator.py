"""
Master Generator - EXACT JSON FORMAT
=====================================
Generates JSON in the EXACT format required:
- Array of operations (not nested object)
- Parameters as object with descriptions as values
- Clean, simple structure
"""

import os
import json
import re
from typing import Dict, List, Any, Optional
from datetime import datetime


class FinalCorrectFormatGenerator:
    """
    Generator that creates BOTH .py and .json files
    with JSON in EXACT required format
    """
    
    def generate_integration(self, 
                            platform_name: str,
                            capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate integration with CORRECT JSON format
        """
        print(f"🚀 Generating {platform_name} integration with CORRECT JSON format...")
        
        # STEP 1: Validate and clean operations
        validated_operations = self._validate_and_clean_operations(capabilities)
        
        if not validated_operations['valid']:
            return {
                'success': False,
                'error': f"Validation failed: {validated_operations['errors']}",
                'duplicates_found': validated_operations.get('duplicates', [])
            }
        
        clean_capabilities = validated_operations['operations']
        
        # STEP 2: Generate uniform operation registry
        operation_registry = self._create_uniform_operation_registry(clean_capabilities)
        
        # STEP 3: Generate BOTH files with CORRECT formats
        py_code = self._generate_python_code(platform_name, operation_registry)
        json_doc = self._generate_correct_json_format(platform_name, operation_registry)
        
        # STEP 4: Final validation
        final_validation = self._final_validation(py_code, json_doc, operation_registry)
        
        return {
            'success': True,
            'platform': platform_name,
            'total_operations': len(operation_registry),
            'files': {
                f'{platform_name.lower()}.py': py_code,
                f'{platform_name.lower()}.json': json.dumps(json_doc, indent=2),
                'requirements.txt': 'aiohttp>=3.8.0\npython-dateutil>=2.8.0'
            },
            'validation': final_validation
        }
    
    def _validate_and_clean_operations(self, capabilities: List[Dict]) -> Dict:
        """Validate NO duplicates before generation"""
        seen_operations = set()
        seen_endpoints = {}
        duplicates = []
        clean_operations = []
        errors = []
        
        for cap in capabilities:
            # Extract operation name
            op_name = cap.get('operation') or cap.get('name', '').lower().replace(' ', '_')
            method = cap.get('method', 'GET')
            endpoint = cap.get('endpoint', cap.get('path', ''))
            
            # Check for duplicate operation names
            if op_name in seen_operations:
                duplicates.append({
                    'operation': op_name,
                    'type': 'duplicate_name'
                })
                errors.append(f"Duplicate operation name: {op_name}")
                continue
            
            # Check for duplicate method+endpoint combinations
            endpoint_key = f"{method}:{endpoint}"
            if endpoint_key in seen_endpoints:
                duplicates.append({
                    'operation': op_name,
                    'conflicts_with': seen_endpoints[endpoint_key],
                    'type': 'duplicate_endpoint'
                })
                continue
            
            # Add to seen sets
            seen_operations.add(op_name)
            seen_endpoints[endpoint_key] = op_name
            
            # Add to clean list
            clean_operations.append({
                'operation': op_name,
                'method': method,
                'endpoint': endpoint,
                'description': cap.get('description', f'{op_name} operation'),
                'parameters': cap.get('parameters', {}),
                'category': cap.get('category', 'General')
            })
        
        if duplicates:
            print(f"❌ Found {len(duplicates)} duplicates!")
        else:
            print(f"✅ No duplicates found! {len(clean_operations)} unique operations.")
        
        return {
            'valid': len(errors) == 0,
            'operations': clean_operations,
            'duplicates': duplicates,
            'errors': errors
        }
    
    def _create_uniform_operation_registry(self, operations: List[Dict]) -> Dict:
        """Ensure uniform operation naming everywhere"""
        registry = {}
        
        for op in operations:
            op_name = op['operation']
            registry[op_name] = {
                'name': op_name,
                'method': op['method'],
                'endpoint': op['endpoint'],
                'description': op['description'],
                'parameters': self._extract_parameters_for_json(op),
                'category': op['category']
            }
        
        return registry
    
    def _extract_parameters_for_json(self, operation: Dict) -> Dict:
        """
        Extract parameters in the EXACT format needed:
        "param_name": "type - description"
        """
        params_dict = {}
        
        # Extract from endpoint path
        endpoint = operation.get('endpoint', '')
        path_params = re.findall(r'\{(\w+)\}', endpoint)
        
        for param in path_params:
            params_dict[param] = f"string - {param.replace('_', ' ').title()} ID (required)"
        
        # Add from existing parameters if provided in correct format
        if 'parameters' in operation:
            if isinstance(operation['parameters'], dict):
                # Already in correct format
                params_dict.update(operation['parameters'])
            elif isinstance(operation['parameters'], list):
                # Convert from list format
                for param in operation['parameters']:
                    if isinstance(param, dict):
                        name = param.get('name', '')
                        param_type = param.get('type', 'string')
                        required = param.get('required', False)
                        desc = param.get('description', name)
                        req_text = " (required)" if required else ""
                        params_dict[name] = f"{param_type} - {desc}{req_text}"
        
        # Add common parameters based on operation type
        if operation['method'] == 'GET' and 'list' in operation['operation']:
            if 'page_size' not in params_dict:
                params_dict['page_size'] = "number - Number of items to retrieve"
            if 'start_cursor' not in params_dict:
                params_dict['start_cursor'] = "string - Pagination cursor"
        
        if operation['method'] in ['POST', 'PUT', 'PATCH']:
            # Add body parameters based on operation name
            if 'create' in operation['operation']:
                if 'properties' not in params_dict:
                    params_dict['properties'] = "object - Properties to set"
            elif 'update' in operation['operation']:
                if 'properties' not in params_dict:
                    params_dict['properties'] = "object - Properties to update"
        
        return params_dict
    
    def _generate_correct_json_format(self, platform_name: str, registry: Dict) -> List[Dict]:
        """
        Generate JSON in EXACT required format - Array of operations
        """
        json_array = []
        
        for op_name, op_info in registry.items():
            json_array.append({
                "name": op_name,
                "description": op_info['description'],
                "parameters": op_info['parameters']
            })
        
        return json_array
    
    def _generate_python_code(self, platform_name: str, registry: Dict) -> str:
        """Generate Python code with uniform operation names"""
        
        # Get operation names for enum
        operation_names = list(registry.keys())
        
        # Generate operation dispatcher
        dispatcher_lines = []
        for op_name in operation_names:
            dispatcher_lines.append(f"""        if operation == '{op_name}':
            return await self._execute_{op_name}(session, headers, params)""")
        
        dispatcher_code = '\n'.join(dispatcher_lines)
        
        # Generate operation methods
        operation_methods = []
        for op_name, op_info in registry.items():
            method_code = f"""
    async def _execute_{op_name}(self, session, headers: Dict, params: Dict) -> Dict:
        \"\"\"{op_info['description']}\"\"\"
        endpoint = '{op_info['endpoint']}'
        method = '{op_info['method']}'
        
        # Handle path parameters
        path_params = re.findall(r'{{(\\w+)}}', endpoint)
        for param in path_params:
            if param in params:
                value = params.pop(param)
                endpoint = endpoint.replace('{{' + param + '}}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {{'headers': headers}}
        if method in ['POST', 'PUT', 'PATCH']:
            kwargs['json'] = params
        elif method == 'GET':
            kwargs['params'] = params
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)"""
            operation_methods.append(method_code)
        
        methods_code = '\n'.join(operation_methods)
        
        # Generate complete code
        code = f'''"""
{platform_name} Integration
===========================
Auto-generated with {len(registry)} operations
See {platform_name.lower()}.json for operation details
"""

import json
import re
import asyncio
import aiohttp
from typing import Dict, Any, List
from datetime import datetime


class {platform_name.title().replace(" ", "")}Integration:
    """
    {platform_name} integration
    Operations defined in {platform_name.lower()}.json
    """
    
    # Available operations (validated for uniqueness)
    OPERATIONS = {json.dumps(operation_names, indent=8)}
    
    def __init__(self, config: Dict):
        self.config = config
        self.base_url = self._get_base_url()
    
    def _get_base_url(self) -> str:
        """Get base URL for {platform_name}"""
        platform_lower = '{platform_name.lower()}'
        
        # Platform-specific URLs
        if 'notion' in platform_lower:
            return 'https://api.notion.com/v1'
        elif 'zoho' in platform_lower or 'books' in platform_lower:
            return 'https://books.zoho.com/api/v3'
        elif 'razorpay' in platform_lower:
            return 'https://api.razorpay.com/v1'
        else:
            return self.config.get('base_url', f'https://api.{{platform_lower}}.com')
    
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
            return {{
                'success': False,
                'error': f'Invalid operation: {{operation}}'
            }}
        
        try:
            params = params or {{}}
            headers = self._get_auth_headers()
            headers['Content-Type'] = 'application/json'
            
            async with aiohttp.ClientSession() as session:
                result = await self._dispatch_operation(
                    session, operation, headers, params
                )
                
                return {{
                    'success': True,
                    'operation': operation,
                    'result': result
                }}
                
        except Exception as e:
            return {{
                'success': False,
                'operation': operation,
                'error': str(e)
            }}
    
    async def _dispatch_operation(self, session, operation: str, headers: Dict, params: Dict) -> Dict:
        """Dispatch to operation method"""
{dispatcher_code}
        else:
            raise ValueError(f'Operation {{operation}} not implemented')
    
    def _get_auth_headers(self) -> Dict:
        """Get authentication headers"""
        platform_lower = '{platform_name.lower()}'
        
        if 'zoho' in platform_lower:
            token = self.config.get('api_token', '')
            return {{'Authorization': f'Zoho-oauthtoken {{token}}'}} if token else {{}}
        elif 'razorpay' in platform_lower:
            import base64
            key = self.config.get('api_key', '')
            secret = self.config.get('api_secret', '')
            if key and secret:
                auth = base64.b64encode(f'{{key}}:{{secret}}'.encode()).decode()
                return {{'Authorization': f'Basic {{auth}}'}}
            return {{}}
        else:
            token = self.config.get('api_token', '')
            return {{'Authorization': f'Bearer {{token}}'}} if token else {{}}
    
    async def _handle_response(self, response) -> Dict:
        """Handle HTTP response"""
        text = await response.text()
        
        if response.status < 400:
            try:
                return json.loads(text) if text else {{}}
            except json.JSONDecodeError:
                return {{'raw': text}}
        else:
            raise Exception(f'API error {{response.status}}: {{text[:200]}}')
{methods_code}
'''
        
        return code
    
    def _final_validation(self, py_code: str, json_doc: List, registry: Dict) -> Dict:
        """Final validation to ensure everything is correct"""
        validation = {
            'valid': True,
            'checks': {},
            'errors': []
        }
        
        # Check all operations are in code
        for op_name in registry.keys():
            if f"_execute_{op_name}" not in py_code:
                validation['valid'] = False
                validation['errors'].append(f"Operation {op_name} missing in code")
        
        # Check JSON has all operations
        json_ops = [op['name'] for op in json_doc]
        for op_name in registry.keys():
            if op_name not in json_ops:
                validation['valid'] = False
                validation['errors'].append(f"Operation {op_name} missing in JSON")
        
        validation['checks'] = {
            'operations_in_registry': len(registry),
            'operations_in_json': len(json_doc),
            'operations_in_code': py_code.count("async def _execute_"),
            'all_uniform': validation['valid']
        }
        
        return validation


# Test the generator
if __name__ == "__main__":
    generator = FinalCorrectFormatGenerator()
    
    # Test with Notion-like operations
    test_capabilities = [
        {
            'operation': 'create_pages',
            'method': 'POST',
            'endpoint': '/pages',
            'description': 'Create new pages or tasks in Notion workspace',
            'parameters': {
                'parent': 'object - Parent page or database reference (required)',
                'properties': 'object - Page properties to set',
                'children': 'array - Content blocks for the page',
                'icon': 'object - Page icon',
                'cover': 'object - Page cover image'
            }
        },
        {
            'operation': 'get_pages',
            'method': 'GET',
            'endpoint': '/pages/{page_id}',
            'description': 'Retrieve a specific Notion page by ID',
            'parameters': {
                'page_id': 'string - ID of the page to retrieve (required)'
            }
        },
        {
            'operation': 'update_pages',
            'method': 'PATCH',
            'endpoint': '/pages/{page_id}',
            'description': 'Update existing Notion pages and properties',
            'parameters': {
                'page_id': 'string - ID of page to update (required)',
                'properties': 'object - Properties to update',
                'archived': 'boolean - Archive status',
                'icon': 'object - Page icon',
                'cover': 'object - Page cover'
            }
        }
    ]
    
    result = generator.generate_integration('Notion', test_capabilities)
    
    if result['success']:
        print(f"\n✅ SUCCESS! Generated with CORRECT JSON format")
        print(f"📊 Total operations: {result['total_operations']}")
        
        # Save files
        for filename, content in result['files'].items():
            with open(f'sample_{filename}', 'w') as f:
                f.write(content)
            print(f"💾 Saved: sample_{filename}")
        
        # Show JSON format
        json_content = json.loads(result['files']['notion.json'])
        print(f"\n📋 JSON Format (EXACTLY as required):")
        print(json.dumps(json_content[0], indent=2))
        
    else:
        print(f"❌ FAILED: {result.get('error')}")