"""
Master Claude Generator - IMPROVED VERSION
===========================================
Fixed version with proper deduplication, URL handling, and CRUD completeness
"""

import os
import sys
import json
from typing import Dict, List, Any, Optional
from datetime import datetime
import re

try:
    from .claude_api_extractor import ClaudeAPIExtractor
    from .api_documentation_parser import APIDocumentationParser
except ImportError:
    try:
        from claude_api_extractor import ClaudeAPIExtractor
        from api_documentation_parser import APIDocumentationParser
    except:
        import sys
        import os
        sys.path.insert(0, os.path.dirname(__file__))
        from claude_api_extractor import ClaudeAPIExtractor
        from api_documentation_parser import APIDocumentationParser

# Import CompleteIntegrationBuilder separately as it has its own issues
try:
    from .complete_integration_builder import CompleteIntegrationBuilder
except ImportError:
    # Skip CompleteIntegrationBuilder if it has import issues
    CompleteIntegrationBuilder = None


class ImprovedMasterClaudeGenerator:
    """
    Improved master generator with fixes for:
    1. Duplicate operation prevention
    2. Proper URL construction
    3. Correct parameter substitution
    4. CRUD completeness
    5. Better error handling
    """

    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        self.client = None

        if self.api_key:
            try:
                import anthropic
                self.client = anthropic.Anthropic(api_key=self.api_key)
                print("🤖 Claude API enabled - Improved generator ready")
            except Exception as e:
                print(f"⚠️ Claude API setup failed: {e}")
                self.client = None

        self.api_extractor = ClaudeAPIExtractor()
        self.api_parser = APIDocumentationParser()
        self.complete_builder = CompleteIntegrationBuilder() if CompleteIntegrationBuilder else None

    def is_claude_available(self) -> bool:
        """Check if Claude API is available"""
        return self.client is not None

    async def generate_integration(self, platform_name: str, documentation_url: Optional[str] = None, 
                                  selected_capabilities: List[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Generate integration with improved accuracy"""
        print(f"🚀 Generating IMPROVED {platform_name} integration...")
        
        if selected_capabilities and len(selected_capabilities) > 0:
            print(f"📋 Using {len(selected_capabilities)} provided capabilities")
            return self._generate_with_improved_validation(platform_name, selected_capabilities)
        
        print(f"🔍 Discovering capabilities for {platform_name}...")
        return await self._generate_with_smart_discovery(platform_name, documentation_url)

    def _generate_with_improved_validation(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate with improved validation and deduplication"""
        print(f"🎯 Generating {platform_name} integration with IMPROVED validation...")
        
        try:
            # STEP 1: Enhanced validation and deduplication
            validated = self._improved_validate_and_clean(capabilities)
            
            if not validated['valid']:
                return {
                    'success': False,
                    'error': f"Validation failed: {validated['errors']}",
                    'duplicates_found': validated.get('duplicates', [])
                }
            
            clean_capabilities = validated['operations']
            
            # STEP 2: Check for CRUD completeness
            crud_analysis = self._analyze_crud_completeness(clean_capabilities)
            print(f"📊 CRUD Analysis: {crud_analysis['summary']}")
            
            # STEP 3: Create operation registry with unique names
            operation_registry = self._create_improved_registry(clean_capabilities)
            
            # STEP 4: Generate code with fixed URL handling
            py_code = self._build_improved_python_code(platform_name, operation_registry)
            json_doc = self._generate_improved_json_doc(operation_registry)
            
            # STEP 5: Final validation
            final_validation = self._final_validation_check(py_code, json_doc, operation_registry)
            
            if not final_validation['valid']:
                return {
                    'success': False,
                    'error': f"Final validation failed: {final_validation['issues']}"
                }
            
            # Save files
            output_dir = f"backend/generated_agents/{platform_name.lower()}"
            os.makedirs(output_dir, exist_ok=True)
            
            files = {
                f"{platform_name.lower()}_integration.py": py_code,
                f"{platform_name.lower()}.json": json_doc,
                "requirements.txt": self._generate_requirements(),
                "README.md": self._generate_readme(platform_name, operation_registry),
                "config.example.json": self._generate_config_example(platform_name),
                "test_integration.py": self._generate_test_file(platform_name, operation_registry)
            }
            
            for filename, content in files.items():
                filepath = os.path.join(output_dir, filename)
                with open(filepath, 'w') as f:
                    f.write(content)
                print(f"💾 Saved: {filepath}")
            
            return {
                'success': True,
                'platform': platform_name,
                'total_operations': len(operation_registry),
                'crud_analysis': crud_analysis,
                'files': files,
                'output_path': output_dir,
                'validation': final_validation,
                'generated_at': datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"❌ Error in generation: {str(e)}")
            import traceback
            traceback.print_exc()
            return {
                'success': False,
                'error': f"Generation error: {str(e)}"
            }

    def _improved_validate_and_clean(self, capabilities: List[Dict]) -> Dict:
        """Improved validation with better deduplication"""
        operation_registry = {}
        duplicates = []
        errors = []
        
        for i, cap in enumerate(capabilities):
            if not isinstance(cap, dict):
                errors.append(f"Invalid capability at index {i}")
                continue
            
            # Extract key fields
            method = cap.get('method', 'GET').upper()
            endpoint = cap.get('endpoint', cap.get('path', '')).strip()
            name = cap.get('name', '').strip()
            operation = cap.get('operation', '').strip()
            
            if not endpoint:
                errors.append(f"Missing endpoint for capability {i}")
                continue
            
            # Create unique key based on method + endpoint
            unique_key = f"{method}:{endpoint}"
            
            # Check for duplicates
            if unique_key in operation_registry:
                duplicates.append({
                    'new': f"{operation or name}",
                    'existing': operation_registry[unique_key]['operation'],
                    'endpoint': endpoint,
                    'method': method
                })
                continue
            
            # Generate operation name if missing
            if not operation:
                operation = self._generate_operation_name(method, endpoint, name)
            
            # Ensure operation name is unique
            base_operation = operation
            counter = 1
            used_operations = {op['operation'] for op in operation_registry.values()}
            while operation in used_operations:
                operation = f"{base_operation}_{counter}"
                counter += 1
            
            # Add to registry
            operation_registry[unique_key] = {
                'operation': operation,
                'method': method,
                'endpoint': endpoint,
                'description': cap.get('description', f'{operation} operation'),
                'parameters': cap.get('parameters', {}),
                'category': cap.get('category', 'General'),
                'name': name or operation
            }
        
        clean_operations = list(operation_registry.values())
        
        print(f"✅ Validation complete: {len(clean_operations)} unique operations")
        if duplicates:
            print(f"⚠️ Removed {len(duplicates)} duplicates")
        
        return {
            'valid': len(errors) == 0,
            'operations': clean_operations,
            'duplicates': duplicates,
            'errors': errors
        }

    def _generate_operation_name(self, method: str, endpoint: str, name: str = '') -> str:
        """Generate a meaningful operation name"""
        if name:
            # Clean the provided name
            return re.sub(r'[^a-z0-9_]', '_', name.lower())
        
        # Parse endpoint to create operation name
        parts = endpoint.strip('/').split('/')
        clean_parts = [p for p in parts if not p.startswith('{')]
        
        if not clean_parts:
            return f"{method.lower()}_operation"
        
        resource = clean_parts[-1] if clean_parts else 'resource'
        
        # Detect operation type based on method and endpoint pattern
        if method == 'GET':
            if '{' in endpoint and endpoint.count('/') > 1:
                return f"get_{resource}"
            else:
                return f"list_{resource}"
        elif method == 'POST':
            return f"create_{resource}"
        elif method == 'PUT':
            return f"update_{resource}"
        elif method == 'PATCH':
            return f"patch_{resource}"
        elif method == 'DELETE':
            return f"delete_{resource}"
        else:
            return f"{method.lower()}_{resource}"

    def _analyze_crud_completeness(self, operations: List[Dict]) -> Dict:
        """Analyze CRUD completeness for resources"""
        resources = {}
        
        for op in operations:
            endpoint = op['endpoint']
            method = op['method']
            
            # Extract resource from endpoint
            parts = endpoint.strip('/').split('/')
            resource_parts = [p for p in parts if not p.startswith('{')]
            if resource_parts:
                resource = resource_parts[-1]
                
                if resource not in resources:
                    resources[resource] = {
                        'create': False,
                        'read': False,
                        'update': False,
                        'delete': False,
                        'list': False
                    }
                
                # Map methods to CRUD operations
                if method == 'POST':
                    resources[resource]['create'] = True
                elif method == 'GET':
                    if '{' in endpoint:
                        resources[resource]['read'] = True
                    else:
                        resources[resource]['list'] = True
                elif method in ['PUT', 'PATCH']:
                    resources[resource]['update'] = True
                elif method == 'DELETE':
                    resources[resource]['delete'] = True
        
        # Calculate completeness
        total_resources = len(resources)
        complete_resources = sum(1 for r in resources.values() if all(r.values()))
        partial_resources = total_resources - complete_resources
        
        return {
            'resources': resources,
            'total_resources': total_resources,
            'complete_resources': complete_resources,
            'partial_resources': partial_resources,
            'summary': f"{complete_resources}/{total_resources} resources have full CRUD"
        }

    def _create_improved_registry(self, operations: List[Dict]) -> Dict:
        """Create improved operation registry"""
        registry = {}
        
        for op in operations:
            op_name = op['operation']
            registry[op_name] = {
                'name': op_name,
                'method': op['method'],
                'endpoint': op['endpoint'],
                'description': op['description'],
                'parameters': self._extract_and_validate_params(op),
                'category': op['category']
            }
        
        return registry

    def _extract_and_validate_params(self, operation: Dict) -> Dict:
        """Extract and validate parameters"""
        params_dict = {}
        
        # Extract path parameters
        endpoint = operation.get('endpoint', '')
        path_params = re.findall(r'\{(\w+)\}', endpoint)
        
        for param in path_params:
            params_dict[param] = f"string - {param.replace('_', ' ').title()} (required)"
        
        # Add existing parameters
        if 'parameters' in operation:
            if isinstance(operation['parameters'], dict):
                params_dict.update(operation['parameters'])
            elif isinstance(operation['parameters'], list):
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
            params_dict.setdefault('page', "number - Page number for pagination")
            params_dict.setdefault('per_page', "number - Items per page")
        
        return params_dict

    def _build_improved_python_code(self, platform_name: str, operation_registry: Dict) -> str:
        """Build Python code with all improvements"""
        platform_class = platform_name.replace(' ', '').replace('-', '')
        platform_id = platform_name.lower().replace(' ', '_').replace('-', '_')
        
        # Get operations list
        operations = list(operation_registry.keys())
        operations_list = json.dumps(operations)
        first_operation = operations[0] if operations else 'default_operation'
        
        # Generate operation methods
        operation_methods = self._generate_improved_methods(operation_registry)
        
        # Generate operation dispatcher with NO DUPLICATES
        operation_dispatcher = self._generate_improved_dispatcher(operations)
        
        code = f'''"""
{platform_name} Integration Node
=======================
{platform_name} integration for AgentBuilder - IMPROVED VERSION
Generated: {datetime.now().isoformat()}
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
from datetime import datetime

class {platform_class}IntegrationNode:
    """{platform_name} integration node with improved accuracy"""

    def __init__(self):
        self.platform = "{platform_name}"
        self.base_url = self._get_base_url()
    
    def _get_base_url(self) -> str:
        """Get the correct base URL for {platform_name}"""
        # Regional URL support
        import os
        region = os.getenv("{platform_id.upper()}_REGION", "US").upper()
        urls = {{
            "US": "{self._get_platform_base_url(platform_name, 'US')}",
            "EU": "{self._get_platform_base_url(platform_name, 'EU')}",
            "IN": "{self._get_platform_base_url(platform_name, 'IN')}",
            "AU": "{self._get_platform_base_url(platform_name, 'AU')}"
        }}
        return urls.get(region, urls["US"])
    
    async def process(self, inputs: dict) -> dict:
        """Process the {platform_name} operation"""
        api_token = inputs.get('api_token')
        if not api_token:
            return {{'error': 'API token is required'}}
        
        operation = inputs.get('operation', '{first_operation}')
        query_data = inputs.get('query_data', {{}})
        
        # Setup headers with correct authentication
        headers = self._get_auth_headers(api_token)
        
        # Execute operation
        async with aiohttp.ClientSession() as session:
            try:
{operation_dispatcher}
                else:
                    return {{
                        'error': f'Unknown operation: {{operation}}',
                        'available_operations': {operations_list}
                    }}
            except Exception as e:
                return {{
                    'error': f'Operation failed: {{str(e)}}',
                    'operation': operation,
                    'platform': '{platform_name}'
                }}
    
    def _get_auth_headers(self, api_token: str) -> dict:
        """Get platform-specific authentication headers"""
        platform_lower = "{platform_id}"
        
        # Platform-specific auth patterns
        if "zoho" in platform_lower:
            return {{
                'Authorization': f'Zoho-oauthtoken {{api_token}}',
                'Content-Type': 'application/json'
            }}
        elif "razorpay" in platform_lower:
            import base64
            auth = base64.b64encode(f'{{api_token}}:'.encode()).decode()
            return {{
                'Authorization': f'Basic {{auth}}',
                'Content-Type': 'application/json'
            }}
        else:
            # Default Bearer token
            return {{
                'Authorization': f'Bearer {{api_token}}',
                'Content-Type': 'application/json'
            }}

{operation_methods}
'''
        return code

    def _get_platform_base_url(self, platform_name: str, region: str) -> str:
        """Get platform-specific base URL for region"""
        platform_lower = platform_name.lower()
        
        if 'zoho desk' in platform_lower:
            region_urls = {
                'US': 'https://desk.zoho.com/api/v1',
                'EU': 'https://desk.zoho.eu/api/v1',
                'IN': 'https://desk.zoho.in/api/v1',
                'AU': 'https://desk.zoho.com.au/api/v1'
            }
            return region_urls.get(region, region_urls['US'])
        elif 'zoho books' in platform_lower:
            region_urls = {
                'US': 'https://books.zoho.com/api/v3',
                'EU': 'https://books.zoho.eu/api/v3',
                'IN': 'https://books.zoho.in/api/v3',
                'AU': 'https://books.zoho.com.au/api/v3'
            }
            return region_urls.get(region, region_urls['US'])
        else:
            # Default URL pattern
            return f"https://api.{platform_lower.replace(' ', '')}.com"

    def _generate_improved_methods(self, operation_registry: Dict) -> str:
        """Generate operation methods with fixed URL handling"""
        methods = []
        
        for op_name, op_data in operation_registry.items():
            method = op_data['method']
            endpoint = op_data['endpoint']
            
            # Check for path parameters
            has_params = '{' in endpoint
            
            method_code = f'''    async def _{op_name}(self, session, headers: dict, base_url: str, query_data: dict = None) -> dict:
        """Execute {op_name} operation"""
        params = query_data.copy() if query_data else {{}}
        
        # Build endpoint
        endpoint = '{endpoint}'
        '''
            
            if has_params:
                method_code += '''
        # Handle path parameters correctly
        import re
        path_params = re.findall(r'\\{(\\w+)\\}', endpoint)
        for param in path_params:
            if param in params:
                value = params.pop(param)
                # FIXED: Correct parameter substitution
                endpoint = endpoint.replace('{' + param + '}', str(value))
            else:
                return {'error': f'Required parameter {param} missing'}
        '''
            
            method_code += f'''
        # FIXED: Proper URL construction
        url = f'{{base_url}}{{endpoint}}'
        
        # Separate body and query parameters
        body_data = None
        query_params = None
        
        if '{method}' in ['POST', 'PUT', 'PATCH']:
            body_data = params
        elif '{method}' == 'GET':
            query_params = params
        elif '{method}' == 'DELETE':
            query_params = params  # DELETE can have query params
        
        try:
            async with session.request(
                method='{method}',
                url=url,
                headers=headers,
                json=body_data,
                params=query_params
            ) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                        return {{
                            'success': True,
                            'operation': '{op_name}',
                            'data': data,
                            'status_code': response.status
                        }}
                    except ValueError:
                        text = await response.text()
                        return {{
                            'success': True,
                            'operation': '{op_name}',
                            'data': {{'response': text}},
                            'status_code': response.status
                        }}
                else:
                    error_text = await response.text()
                    return {{
                        'success': False,
                        'error': f'{op_name} failed: {{error_text}}',
                        'status_code': response.status
                    }}
        except Exception as e:
            return {{
                'success': False,
                'error': f'{op_name} error: {{str(e)}}'
            }}
'''
            methods.append(method_code)
        
        return '\n'.join(methods)

    def _generate_improved_dispatcher(self, operations: List[str]) -> str:
        """Generate dispatcher with NO duplicates"""
        if not operations:
            return "                return {'error': 'No operations available'}"
        
        dispatcher_lines = []
        for i, op in enumerate(operations):
            if i == 0:
                dispatcher_lines.append(f"                if operation == '{op}':")
            else:
                dispatcher_lines.append(f"                elif operation == '{op}':")
            dispatcher_lines.append(f"                    return await self._{op}(session, headers, self.base_url, query_data)")
        
        return '\n'.join(dispatcher_lines)

    def _generate_improved_json_doc(self, operation_registry: Dict) -> str:
        """Generate JSON documentation"""
        json_operations = []
        
        for op_name, op_data in operation_registry.items():
            json_operations.append({
                'name': op_name,
                'method': op_data['method'],
                'endpoint': op_data['endpoint'],
                'description': op_data['description'],
                'category': op_data['category'],
                'parameters': op_data['parameters']
            })
        
        return json.dumps(json_operations, indent=2)

    def _final_validation_check(self, py_code: str, json_doc: str, registry: Dict) -> Dict:
        """Final validation of generated code"""
        issues = []
        
        # Check for duplicate operations in code
        operation_counts = {}
        for line in py_code.split('\n'):
            if 'elif operation ==' in line or 'if operation ==' in line:
                match = re.search(r"operation == '(\w+)'", line)
                if match:
                    op = match.group(1)
                    operation_counts[op] = operation_counts.get(op, 0) + 1
        
        duplicates = [op for op, count in operation_counts.items() if count > 1]
        if duplicates:
            issues.append(f"Duplicate operations found: {duplicates}")
        
        # Check for f-string issues
        if '{{base_url}}{{endpoint}}' in py_code:
            issues.append("Found incorrect f-string formatting")
        
        # Check for parameter substitution issues
        if '{{{{' in py_code or '}}}}' in py_code:
            issues.append("Found incorrect parameter substitution")
        
        return {
            'valid': len(issues) == 0,
            'issues': issues,
            'stats': {
                'total_operations': len(registry),
                'unique_operations': len(operation_counts),
                'code_lines': len(py_code.split('\n'))
            }
        }

    def _generate_requirements(self) -> str:
        """Generate requirements.txt"""
        return """aiohttp>=3.8.0
python-dotenv>=0.19.0
pydantic>=1.9.0"""

    def _generate_readme(self, platform_name: str, registry: Dict) -> str:
        """Generate README"""
        operations_list = '\n'.join([f"- `{op}`: {data['description']}" 
                                     for op, data in registry.items()])
        
        return f"""# {platform_name} Integration

## Overview
This integration provides access to {platform_name} APIs with {len(registry)} operations.

## Available Operations
{operations_list}

## Setup
1. Install requirements: `pip install -r requirements.txt`
2. Configure your API token in config.json
3. Run tests: `python test_integration.py`

## Usage
```python
from {platform_name.lower()}_integration import {platform_name.replace(' ', '')}IntegrationNode

node = {platform_name.replace(' ', '')}IntegrationNode()
result = await node.process({{
    'api_token': 'your_token',
    'operation': 'list_tickets',
    'query_data': {{'page': 1}}
}})
```

Generated: {datetime.now().isoformat()}
"""

    def _generate_config_example(self, platform_name: str) -> str:
        """Generate config example"""
        return json.dumps({
            "api_token": f"your_{platform_name.lower()}_api_token",
            "region": "US",
            "timeout": 30,
            "retry_attempts": 3
        }, indent=2)

    def _generate_test_file(self, platform_name: str, registry: Dict) -> str:
        """Generate test file"""
        first_op = list(registry.keys())[0] if registry else 'test_operation'
        
        return f"""import asyncio
import json
from {platform_name.lower()}_integration import {platform_name.replace(' ', '')}IntegrationNode

async def test_integration():
    # Load config
    with open('config.json', 'r') as f:
        config = json.load(f)
    
    node = {platform_name.replace(' ', '')}IntegrationNode()
    
    # Test first operation
    result = await node.process({{
        'api_token': config['api_token'],
        'operation': '{first_op}',
        'query_data': {{}}
    }})
    
    print(f"Test result: {{result}}")
    return result

if __name__ == "__main__":
    asyncio.run(test_integration())
"""

    async def _generate_with_smart_discovery(self, platform_name: str, documentation_url: Optional[str]) -> Dict[str, Any]:
        """Generate using smart discovery"""
        print(f"🔍 Smart discovery for {platform_name}...")
        
        # Use the API parser for discovery
        if documentation_url:
            result = await self.api_parser.parse_api_documentation(platform_name, documentation_url)
        else:
            # Auto-detect documentation URL
            doc_urls = {
                'zoho desk': 'https://desk.zoho.com/DeskAPIDocument',
                'zoho books': 'https://www.zoho.com/books/api/v3/',
                'notion': 'https://developers.notion.com/reference',
                'github': 'https://docs.github.com/en/rest',
                'stripe': 'https://stripe.com/docs/api',
                'slack': 'https://api.slack.com/methods'
            }
            documentation_url = doc_urls.get(platform_name.lower())
            
            if documentation_url:
                print(f"📚 Using documentation: {documentation_url}")
                result = await self.api_parser.parse_api_documentation(platform_name, documentation_url)
            else:
                # Use Claude extractor as fallback
                result = self.api_extractor.extract_api_endpoints(platform_name)
        
        if result.get('success') and result.get('endpoints'):
            # Convert endpoints to capabilities format
            capabilities = []
            for endpoint in result['endpoints']:
                capabilities.append({
                    'operation': endpoint.get('operation_id', ''),
                    'name': endpoint.get('name', ''),
                    'method': endpoint.get('method', 'GET'),
                    'endpoint': endpoint.get('path', endpoint.get('endpoint', '')),
                    'description': endpoint.get('description', ''),
                    'parameters': endpoint.get('parameters', {}),
                    'category': endpoint.get('category', 'General')
                })
            
            print(f"✅ Discovered {len(capabilities)} endpoints")
            return self._generate_with_improved_validation(platform_name, capabilities)
        else:
            return {
                'success': False,
                'error': 'Failed to discover endpoints',
                'platform': platform_name
            }


# Make it compatible with existing code
MasterClaudeGenerator = ImprovedMasterClaudeGenerator