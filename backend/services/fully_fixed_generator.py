"""
Master Claude Generator - FULLY FIXED VERSION
==============================================
Implements ALL 3 critical requirements:
1. Generates BOTH .py AND .json files with operation details
2. Validates NO duplicates before generation
3. Ensures uniform operation naming everywhere
"""

import os
import json
from typing import Dict, List, Any, Optional, Set
from datetime import datetime


class FullyFixedMasterGenerator:
    """
    Generator that creates BOTH code AND JSON documentation
    with validation and uniform naming
    """
    
    def __init__(self):
        self.duplicate_validator = set()
        self.operation_registry = {}
    
    def generate_integration(self, 
                            platform_name: str,
                            capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate integration with BOTH .py and .json files
        """
        print(f"🚀 Generating {platform_name} integration with JSON documentation...")
        
        # STEP 1: Validate and clean operations
        validated_operations = self._validate_and_clean_operations(capabilities, platform_name)
        
        if not validated_operations['valid']:
            return {
                'success': False,
                'error': f"Validation failed: {validated_operations['errors']}",
                'duplicates_found': validated_operations.get('duplicates', [])
            }
        
        clean_capabilities = validated_operations['operations']
        
        # STEP 2: Generate uniform operation registry
        operation_registry = self._create_uniform_operation_registry(clean_capabilities)
        
        # STEP 3: Generate BOTH files
        py_code = self._generate_python_code(platform_name, operation_registry)
        json_doc = self._generate_json_documentation(platform_name, operation_registry)
        
        # STEP 4: Final validation
        final_validation = self._final_validation(py_code, json_doc, operation_registry)
        
        if not final_validation['valid']:
            return {
                'success': False,
                'error': f"Final validation failed: {final_validation['errors']}"
            }
        
        return {
            'success': True,
            'platform': platform_name,
            'total_operations': len(operation_registry),
            'files': {
                f'{platform_name.lower()}.py': py_code,
                f'{platform_name.lower()}.json': json.dumps(json_doc, indent=2),
                'requirements.txt': 'aiohttp>=3.8.0\npython-dateutil>=2.8.0',
                'validation_report.json': json.dumps(final_validation, indent=2)
            },
            'validation': final_validation,
            'operation_registry': operation_registry
        }
    
    def _validate_and_clean_operations(self, capabilities: List[Dict], platform_name: str) -> Dict:
        """
        REQUIREMENT #2: Validate NO duplicates before generation
        """
        print("🔍 Validating operations for duplicates...")
        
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
                errors.append(f"Duplicate endpoint: {endpoint_key} used by {op_name} and {seen_endpoints[endpoint_key]}")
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
                'parameters': cap.get('parameters', []),
                'category': cap.get('category', 'General')
            })
        
        # Report validation results
        if duplicates:
            print(f"❌ Found {len(duplicates)} duplicates!")
            for dup in duplicates[:5]:
                print(f"   - {dup}")
        else:
            print(f"✅ No duplicates found! {len(clean_operations)} unique operations validated.")
        
        return {
            'valid': len(errors) == 0,
            'operations': clean_operations,
            'duplicates': duplicates,
            'errors': errors
        }
    
    def _create_uniform_operation_registry(self, operations: List[Dict]) -> Dict:
        """
        REQUIREMENT #3: Ensure uniform operation naming everywhere
        """
        print("📝 Creating uniform operation registry...")
        
        registry = {}
        
        for op in operations:
            op_name = op['operation']
            
            # Create uniform entry
            registry[op_name] = {
                'name': op_name,  # Uniform name used everywhere
                'method': op['method'],
                'endpoint': op['endpoint'],
                'description': op['description'],
                'parameters': self._extract_parameters(op),
                'category': op['category'],
                'request_body': op['method'] in ['POST', 'PUT', 'PATCH'],
                'response_type': 'json'
            }
        
        print(f"✅ Created registry with {len(registry)} uniform operations")
        return registry
    
    def _extract_parameters(self, operation: Dict) -> List[Dict]:
        """
        Extract and document all parameters for an operation
        """
        parameters = []
        
        # Extract from endpoint path
        import re
        endpoint = operation.get('endpoint', '')
        path_params = re.findall(r'\{(\w+)\}', endpoint)
        
        for param in path_params:
            parameters.append({
                'name': param,
                'type': 'string',
                'required': True,
                'in': 'path',
                'description': f'{param} identifier'
            })
        
        # Add common query parameters based on operation type
        if operation['method'] == 'GET' and 'list' in operation['operation']:
            parameters.extend([
                {
                    'name': 'page',
                    'type': 'integer',
                    'required': False,
                    'in': 'query',
                    'description': 'Page number for pagination'
                },
                {
                    'name': 'per_page',
                    'type': 'integer',
                    'required': False,
                    'in': 'query',
                    'description': 'Items per page'
                }
            ])
        
        # Add any existing parameters
        if 'parameters' in operation and isinstance(operation['parameters'], list):
            for param in operation['parameters']:
                if not any(p['name'] == param.get('name') for p in parameters):
                    parameters.append(param)
        
        return parameters
    
    def _generate_python_code(self, platform_name: str, registry: Dict) -> str:
        """
        Generate Python code with UNIFORM operation names
        """
        
        # Get operation names for enum
        operation_names = list(registry.keys())
        
        # Generate operation dispatcher - USING UNIFORM NAMES
        dispatcher_lines = []
        for op_name in operation_names:
            op_info = registry[op_name]
            dispatcher_lines.append(f"""        if operation == '{op_name}':
            return await self._execute_{op_name}(session, headers, query_data, body_data)""")
        
        dispatcher_code = '\n'.join(dispatcher_lines) if dispatcher_lines else "        pass"
        
        # Generate individual operation methods
        operation_methods = []
        for op_name, op_info in registry.items():
            method_code = f"""
    async def _execute_{op_name}(self, session, headers: Dict, query_data: Dict, body_data: Dict) -> Dict:
        \"\"\"{op_info['description']}\"\"\"
        endpoint = '{op_info['endpoint']}'
        method = '{op_info['method']}'
        
        # Handle path parameters
        import re
        path_params = re.findall(r'{{(\\w+)}}', endpoint)
        for param in path_params:
            if param in query_data:
                value = query_data.pop(param)
                endpoint = endpoint.replace('{{' + param + '}}', str(value))
        
        url = self.base_url + endpoint
        
        # Execute request
        kwargs = {{'headers': headers}}
        if method in ['POST', 'PUT', 'PATCH'] and body_data:
            kwargs['json'] = body_data
        elif method == 'GET' and query_data:
            kwargs['params'] = query_data
        
        async with session.request(method, url, **kwargs) as response:
            return await self._handle_response(response)"""
            operation_methods.append(method_code)
        
        methods_code = '\n'.join(operation_methods)
        
        # Generate complete code
        code = f'''"""
{platform_name} Integration - Auto-Generated
============================================
Generated with uniform operation naming and JSON documentation
"""

import json
import asyncio
import aiohttp
from typing import Dict, Any, List
from datetime import datetime


class {platform_name.title()}Integration:
    """
    {platform_name} integration with {len(registry)} operations
    See {platform_name.lower()}.json for complete operation documentation
    """
    
    # Available operations (validated for uniqueness)
    OPERATIONS = {json.dumps(operation_names, indent=8)}
    
    def __init__(self, config: Dict):
        self.config = config
        self.base_url = self._get_base_url()
    
    def _get_base_url(self) -> str:
        """Get base URL for {platform_name}"""
        # Add platform-specific URL logic here
        return self.config.get('base_url', 'https://api.{platform_name.lower()}.com')
    
    async def execute(self, operation: str, context: Dict) -> Dict:
        """
        Execute operation with validation
        Operation must be one of: {', '.join(operation_names[:5])}...
        """
        
        # VALIDATE operation name
        if operation not in self.OPERATIONS:
            return {{
                'success': False,
                'error': f'Invalid operation: {{operation}}. Must be one of: {{self.OPERATIONS}}'
            }}
        
        try:
            inputs = context.get('inputs', {{}})
            query_data = inputs.get('query_data', {{}})
            body_data = inputs.get('body_data', {{}})
            
            headers = self._get_auth_headers()
            headers['Content-Type'] = 'application/json'
            
            async with aiohttp.ClientSession() as session:
                # Dispatch to uniform operation name
                result = await self._dispatch_operation(
                    session, operation, headers, query_data, body_data
                )
                
                return {{
                    'success': True,
                    'operation': operation,
                    'result': result,
                    'timestamp': datetime.now().isoformat()
                }}
                
        except Exception as e:
            return {{
                'success': False,
                'operation': operation,
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }}
    
    async def _dispatch_operation(self, session, operation: str, headers: Dict, 
                                  query_data: Dict, body_data: Dict) -> Dict:
        """Dispatch to operation method - UNIFORM NAMES"""
{dispatcher_code}
        else:
            raise ValueError(f'Operation {{operation}} not implemented')
    
    def _get_auth_headers(self) -> Dict:
        """Get authentication headers"""
        # Platform-specific auth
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
    
    def _generate_json_documentation(self, platform_name: str, registry: Dict) -> Dict:
        """
        REQUIREMENT #1: Generate JSON file with descriptions & parameters
        """
        
        json_doc = {
            'platform': platform_name,
            'version': '1.0.0',
            'generated_at': datetime.now().isoformat(),
            'total_operations': len(registry),
            'operations': {}
        }
        
        # Document each operation
        for op_name, op_info in registry.items():
            json_doc['operations'][op_name] = {
                'name': op_name,
                'method': op_info['method'],
                'endpoint': op_info['endpoint'],
                'description': op_info['description'],
                'category': op_info['category'],
                'parameters': op_info['parameters'],
                'request_body': {
                    'required': op_info['request_body'],
                    'content_type': 'application/json' if op_info['request_body'] else None
                },
                'response': {
                    'type': op_info['response_type'],
                    'content_type': 'application/json'
                },
                'examples': {
                    'request': self._generate_example_request(op_info),
                    'response': self._generate_example_response(op_info)
                }
            }
        
        return json_doc
    
    def _generate_example_request(self, op_info: Dict) -> Dict:
        """Generate example request for documentation"""
        example = {
            'method': op_info['method'],
            'endpoint': op_info['endpoint']
        }
        
        # Add example parameters
        if op_info['parameters']:
            example['parameters'] = {}
            for param in op_info['parameters']:
                if param['in'] == 'path':
                    example['parameters'][param['name']] = f'example_{param["name"]}'
                elif param['in'] == 'query' and param.get('required'):
                    example['parameters'][param['name']] = 'example_value'
        
        # Add example body for POST/PUT/PATCH
        if op_info['request_body']:
            example['body'] = {
                'field1': 'value1',
                'field2': 'value2'
            }
        
        return example
    
    def _generate_example_response(self, op_info: Dict) -> Dict:
        """Generate example response for documentation"""
        return {
            'status': 200,
            'data': {
                'id': 'example_id',
                'result': 'success'
            }
        }
    
    def _final_validation(self, py_code: str, json_doc: Dict, registry: Dict) -> Dict:
        """
        Final validation to ensure everything is correct
        """
        validation = {
            'valid': True,
            'checks': {},
            'errors': []
        }
        
        # Check 1: All operations in registry are in code
        for op_name in registry.keys():
            if f"_execute_{op_name}" not in py_code:
                validation['valid'] = False
                validation['errors'].append(f"Operation {op_name} missing in code")
            if f"'{op_name}'" not in py_code:
                validation['valid'] = False
                validation['errors'].append(f"Operation {op_name} not in dispatcher")
        
        # Check 2: All operations in JSON match registry
        for op_name in json_doc['operations'].keys():
            if op_name not in registry:
                validation['valid'] = False
                validation['errors'].append(f"Operation {op_name} in JSON but not in registry")
        
        # Check 3: No duplicates in operation list
        ops_in_code = py_code.count("if operation == ")
        unique_ops = len(registry)
        if ops_in_code > unique_ops:
            validation['valid'] = False
            validation['errors'].append(f"Duplicate operations in dispatcher: {ops_in_code} > {unique_ops}")
        
        validation['checks'] = {
            'operations_in_registry': len(registry),
            'operations_in_json': len(json_doc['operations']),
            'operations_in_dispatcher': ops_in_code,
            'all_uniform': validation['valid']
        }
        
        return validation


# Test the fully fixed generator
if __name__ == "__main__":
    generator = FullyFixedMasterGenerator()
    
    # Test with sample operations (including duplicates to test validation)
    test_capabilities = [
        {'operation': 'list_invoices', 'method': 'GET', 'endpoint': '/invoices', 
         'description': 'List all invoices', 'parameters': []},
        
        {'operation': 'create_invoice', 'method': 'POST', 'endpoint': '/invoices',
         'description': 'Create a new invoice', 'parameters': []},
        
        {'operation': 'get_invoice', 'method': 'GET', 'endpoint': '/invoices/{invoice_id}',
         'description': 'Get invoice by ID', 'parameters': [{'name': 'invoice_id', 'in': 'path'}]},
        
        {'operation': 'update_invoice', 'method': 'PUT', 'endpoint': '/invoices/{invoice_id}',
         'description': 'Update an invoice', 'parameters': [{'name': 'invoice_id', 'in': 'path'}]},
        
        {'operation': 'delete_invoice', 'method': 'DELETE', 'endpoint': '/invoices/{invoice_id}',
         'description': 'Delete an invoice', 'parameters': [{'name': 'invoice_id', 'in': 'path'}]},
        
        # This is a duplicate - should be caught
        {'operation': 'list_invoices', 'method': 'GET', 'endpoint': '/invoices',
         'description': 'Duplicate operation', 'parameters': []}
    ]
    
    result = generator.generate_integration('ZohoBooks', test_capabilities)
    
    if result['success']:
        print(f"\n✅ SUCCESS! Generated {result['total_operations']} operations")
        print(f"📁 Files generated:")
        for filename in result['files'].keys():
            print(f"   - {filename}")
        
        # Save files
        for filename, content in result['files'].items():
            with open(filename, 'w') as f:
                f.write(content)
            print(f"💾 Saved: {filename}")
        
        print(f"\n✅ Validation passed: {result['validation']['valid']}")
        print(f"📊 Validation details: {json.dumps(result['validation']['checks'], indent=2)}")
    else:
        print(f"\n❌ FAILED: {result.get('error')}")
        if 'duplicates_found' in result:
            print(f"🔍 Duplicates: {result['duplicates_found']}")