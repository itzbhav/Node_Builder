"""
Universal Node Generator
========================
Generates complete integration code for any platform in the node format.
"""

import json
from typing import Dict, List, Any, Optional
from datetime import datetime
from dataclasses import dataclass
import re


@dataclass
class GeneratedIntegration:
    """Generated integration package"""
    platform_name: str
    class_name: str
    code: str
    config: Dict[str, Any]
    examples: List[Dict[str, Any]]
    test_code: str
    readme: str
    requirements: List[str]


class UniversalNodeGenerator:
    """
    Generates complete integration code for any platform
    """
    
    def __init__(self):
        self.indent = "    "
        self.required_imports = [
            "from typing import Dict, Any, List, Optional, TYPE_CHECKING",
            "import json",
            "from datetime import datetime",
            "from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig",
            "",
            "if TYPE_CHECKING:",
            "    import aiohttp"
        ]
    
    def generate_integration(self, 
                           platform_info: Dict[str, Any],
                           classification: Any,
                           extracted_api: Any) -> GeneratedIntegration:
        """
        Generate complete integration code
        """
        platform_name = platform_info['name']
        class_name = f"{platform_name.title()}IntegrationNode"
        
        # Generate all components
        imports = self._generate_imports()
        class_def = self._generate_class_definition(class_name, platform_name)
        get_definition = self._generate_get_definition(
            platform_name,
            platform_info.get('display_name', platform_name.title()),
            classification,
            extracted_api
        )
        execute_method = self._generate_execute_method(
            platform_info,
            classification,
            extracted_api
        )
        helper_methods = self._generate_helper_methods(
            extracted_api.endpoints[:10]  # Limit to 10 main operations
        )
        utility_methods = self._generate_utility_methods(platform_info)
        
        # Combine all parts
        code = f'''"""
{platform_name.title()} Integration Node
{'=' * (len(platform_name) + 17)}
Comprehensive {platform_name.title()} API integration for automated operations.
Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

{imports}


{class_def}
    
{get_definition}
    
{execute_method}
    
{helper_methods}
    
{utility_methods}
'''
        
        # Generate additional files
        config = self._generate_config(platform_info, classification)
        examples = self._generate_examples(platform_name, extracted_api)
        test_code = self._generate_test_code(class_name, platform_name)
        readme = self._generate_readme(platform_info, classification, extracted_api)
        requirements = self._generate_requirements()
        
        return GeneratedIntegration(
            platform_name=platform_name,
            class_name=class_name,
            code=code,
            config=config,
            examples=examples,
            test_code=test_code,
            readme=readme,
            requirements=requirements
        )
    
    def _generate_imports(self) -> str:
        """Generate import statements"""
        return "\n".join(self.required_imports)
    
    def _generate_class_definition(self, class_name: str, platform_name: str) -> str:
        """Generate class definition"""
        return f'''class {class_name}(BaseNode):
    """Comprehensive {platform_name.title()} API integration node"""'''
    
    def _generate_get_definition(self, platform_name: str, display_name: str,
                                classification: Any, extracted_api: Any) -> str:
        """Generate get_definition method"""
        # Determine icon based on platform type
        icon_map = {
            'messaging': '💬',
            'project_management': '🎯',
            'database': '📊',
            'payment': '💳',
            'storage': '📁',
            'email': '📧',
            'calendar': '📅',
            'crm': '👥',
            'social_media': '📱',
            'generic': '🔗'
        }
        
        icon = icon_map.get(classification.platform_type.value, '🔗')
        
        # Generate input ports
        inputs = f'''[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the {display_name} operation"
                ),
                NodePort(
                    id="{classification.input_port_name}",
                    name="{classification.input_display_name}",
                    type="object",
                    required=False,
                    description="Operation data and parameters"
                )
            ]'''
        
        # Generate output ports
        outputs = '''[
                NodePort(
                    id="result",
                    name="Result",
                    type="object",
                    description="Operation result"
                ),
                NodePort(
                    id="error",
                    name="Error",
                    type="object",
                    description="Error information if operation fails"
                )
            ]'''
        
        # Generate operations enum
        operations = classification.primary_operations[:15]  # Limit to 15
        operations_str = ',\n                                '.join([f'"{op}"' for op in operations])
        
        # Generate config schema
        config_schema = self._generate_config_schema(
            platform_name,
            operations,
            classification.config_requirements,
            extracted_api.authentication
        )
        
        return f'''def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="{platform_name}_integration",
            name="{display_name} Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with {display_name} API",
            icon="{icon}",
            inputs={inputs},
            outputs={outputs},
            config=NodeConfig(
                schema={config_schema}
            )
        )'''
    
    def _generate_config_schema(self, platform_name: str, operations: List[str],
                               config_requirements: Dict, auth_info: Dict) -> str:
        """Generate configuration schema"""
        properties = {}
        
        # Add operation selector
        properties['operation'] = {
            "type": "string",
            "title": "Operation",
            "enum": operations,
            "default": operations[0] if operations else "list",
            "description": f"The {platform_name.title()} API operation to perform"
        }
        
        # Add authentication fields
        auth_type = auth_info.get('type', 'unknown')
        
        if auth_type == 'bearer':
            properties['api_token'] = {
                "type": "string",
                "title": "API Token",
                "format": "password",
                "description": f"Your {platform_name.title()} API token"
            }
        elif auth_type == 'api_key':
            properties['api_key'] = {
                "type": "string",
                "title": "API Key",
                "format": "password",
                "description": f"Your {platform_name.title()} API key"
            }
        elif auth_type == 'oauth2':
            properties['client_id'] = {
                "type": "string",
                "title": "Client ID",
                "description": "OAuth2 Client ID"
            }
            properties['client_secret'] = {
                "type": "string",
                "title": "Client Secret",
                "format": "password",
                "description": "OAuth2 Client Secret"
            }
        
        # Add platform-specific config
        for field_name, field_config in config_requirements.items():
            if field_name not in properties:
                properties[field_name] = field_config
        
        # Add common fields
        properties['timeout_seconds'] = {
            "type": "integer",
            "title": "Request Timeout",
            "description": "Request timeout in seconds",
            "minimum": 1,
            "maximum": 300,
            "default": 30
        }
        
        properties['retry_attempts'] = {
            "type": "integer",
            "title": "Retry Attempts",
            "description": "Number of retry attempts for failed requests",
            "minimum": 0,
            "maximum": 5,
            "default": 3
        }
        
        # Determine required fields
        required = ["operation"]
        if auth_type == 'bearer':
            required.append("api_token")
        elif auth_type == 'api_key':
            required.append("api_key")
        
        schema = {
            "type": "object",
            "properties": properties,
            "required": required,
            "additionalProperties": False
        }
        
        return json.dumps(schema, indent=16).replace('\n', '\n                ')
    
    def _generate_execute_method(self, platform_info: Dict, 
                                classification: Any,
                                extracted_api: Any) -> str:
        """Generate execute method"""
        base_url = platform_info.get('base_url', f"https://api.{platform_info['name']}.com")
        auth_type = extracted_api.authentication.get('type', 'unknown')
        
        # Generate authentication setup
        auth_setup = self._generate_auth_setup(auth_type)
        
        # Generate operation routing
        operation_routing = self._generate_operation_routing(
            classification.primary_operations[:10]
        )
        
        return f'''async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute {platform_info['name'].title()} API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime
        
        try:
            # Get inputs
            inputs = context.get('inputs', {{}})
            trigger = inputs.get('trigger')
            {classification.input_port_name} = inputs.get('{classification.input_port_name}', {{}})
            
            # Get configuration
            operation = self.config.get('operation', '{classification.primary_operations[0] if classification.primary_operations else "list"}')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
            
            {auth_setup}
            
            # Setup base URL
            base_url = '{base_url}'
            
            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(
                            session, headers, operation, {classification.input_port_name}, base_url
                        )
                        
                        if result.get('success', False):
                            return {{
                                'result': result,
                                'status': 'success',
                                'execution_time': datetime.now().isoformat()
                            }}
                        else:
                            return {{
                                'error': result,
                                'status': 'error',
                                'execution_time': datetime.now().isoformat()
                            }}
                        
                except asyncio.TimeoutError:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)  # Exponential backoff
                        continue
                    return {{
                        'success': False,
                        'error': f'Request timeout after {{timeout_seconds}} seconds',
                        'operation': operation
                    }}
                except Exception as e:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {{
                        'success': False,
                        'error': f'Operation failed: {{str(e)}}',
                        'operation': operation
                    }}
            
        except Exception as e:
            return {{
                'success': False,
                'error': f'{platform_info['name'].title()} integration failed: {{str(e)}}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }}'''
    
    def _generate_auth_setup(self, auth_type: str) -> str:
        """Generate authentication setup code"""
        if auth_type == 'bearer':
            return '''# Setup authentication
            api_token = self.config.get('api_token', '')
            
            if not api_token:
                return {
                    'success': False,
                    'error': 'API token is required'
                }
            
            headers = {
                'Authorization': f'Bearer {api_token}',
                'Content-Type': 'application/json'
            }'''
        
        elif auth_type == 'api_key':
            return '''# Setup authentication
            api_key = self.config.get('api_key', '')
            
            if not api_key:
                return {
                    'success': False,
                    'error': 'API key is required'
                }
            
            headers = {
                'X-API-Key': api_key,
                'Content-Type': 'application/json'
            }'''
        
        elif auth_type == 'basic':
            return '''# Setup authentication
            username = self.config.get('username', '')
            password = self.config.get('password', '')
            
            if not username or not password:
                return {
                    'success': False,
                    'error': 'Username and password are required'
                }
            
            import base64
            credentials = base64.b64encode(f'{username}:{password}'.encode()).decode()
            
            headers = {
                'Authorization': f'Basic {credentials}',
                'Content-Type': 'application/json'
            }'''
        
        else:
            return '''# Setup headers (no auth detected)
            headers = {
                'Content-Type': 'application/json'
            }'''
    
    def _generate_operation_routing(self, operations: List[str]) -> str:
        """Generate operation routing code"""
        routing = '''async def _execute_operation(self, session, headers: dict, operation: str, 
                                         data: dict, base_url: str) -> dict:
        """Execute specific operation"""
        '''
        
        # Generate if-elif chain for operations
        conditions = []
        for i, op in enumerate(operations):
            if i == 0:
                conditions.append(f"if operation == '{op}':")
            else:
                conditions.append(f"elif operation == '{op}':")
            conditions.append(f"            return await self._{op}(session, headers, data, base_url)")
        
        # Add else clause
        conditions.append("else:")
        conditions.append("            return {")
        conditions.append("                'success': False,")
        conditions.append("                'error': f'Unsupported operation: {operation}'")
        conditions.append("            }")
        
        return routing + '\n        '.join(conditions)
    
    def _generate_helper_methods(self, endpoints: List[Any]) -> str:
        """Generate helper methods for each operation"""
        methods = []
        
        for endpoint in endpoints:
            method_name = self._endpoint_to_method_name(endpoint)
            method_code = self._generate_endpoint_method(endpoint)
            methods.append(method_code)
        
        return '\n    \n    '.join(methods)
    
    def _endpoint_to_method_name(self, endpoint: Any) -> str:
        """Convert endpoint to method name"""
        if hasattr(endpoint, 'operation_id') and endpoint.operation_id:
            return f"_{endpoint.operation_id}"
        
        # Generate from path and method
        path = endpoint.path.replace('/', '_').replace('{', '').replace('}', '')
        method = endpoint.method.lower()
        
        # Clean up
        path = re.sub(r'[^a-z0-9_]', '', path.lower())
        
        return f"_{method}{path}"
    
    def _generate_endpoint_method(self, endpoint: Any) -> str:
        """Generate method for a specific endpoint"""
        method_name = self._endpoint_to_method_name(endpoint)
        
        # Generate parameter extraction
        param_extraction = []
        for param in endpoint.parameters[:5]:  # Limit parameters
            if param.location == 'path':
                param_extraction.append(f"        {param.name} = data.get('{param.name}', '')")
            elif param.location == 'query':
                param_extraction.append(f"        {param.name} = data.get('{param.name}')")
        
        params_code = '\n'.join(param_extraction) if param_extraction else "        # No parameters"
        
        # Generate URL construction
        url_construction = f"url = f'{{base_url}}{endpoint.path}'"
        
        # Replace path parameters
        for param in endpoint.parameters:
            if param.location == 'path':
                url_construction = url_construction.replace(
                    f'{{{param.name}}}',
                    f'{{{param.name}}}'
                )
        
        # Generate request body
        if endpoint.method in ['POST', 'PUT', 'PATCH']:
            body_code = '''
        # Build request body
        body = {}
        for key, value in data.items():
            if value is not None:
                body[key] = value'''
        else:
            body_code = ""
        
        # Generate HTTP call
        if endpoint.method == 'GET':
            http_call = "response = await session.get(url, headers=headers)"
        elif endpoint.method == 'DELETE':
            http_call = "response = await session.delete(url, headers=headers)"
        else:
            http_call = "response = await session.post(url, headers=headers, json=body)"
        
        return f'''async def {method_name}(self, session, headers: dict, data: dict, base_url: str) -> dict:
        """{endpoint.summary or 'Execute operation'}"""
{params_code}
        
        {url_construction}{body_code}
        
        async with session.{endpoint.method.lower()}(url, headers=headers{', json=body' if endpoint.method in ['POST', 'PUT', 'PATCH'] else ''}) as response:
            if response.status == 200:
                result = await response.json()
                return {{
                    'success': True,
                    'data': result
                }}
            else:
                error_text = await response.text()
                return {{
                    'success': False,
                    'error': f'Request failed: {{error_text}}',
                    'status_code': response.status
                }}'''
    
    def _generate_utility_methods(self, platform_info: Dict) -> str:
        """Generate utility methods"""
        return '''def generate_code(self, language: str = "python") -> str:
        """Generate code for this node"""
        operation = self.config.get('operation', 'list')
        
        return f\'\'\'
# Generated code for {operation}
import requests

def execute_{operation}(data):
    # Implementation here
    pass
\'\'\'
    
    def validate_config(self) -> bool:
        """Validate node configuration"""
        required = self.get_definition().config.schema.get('required', [])
        
        for field in required:
            if field not in self.config or not self.config[field]:
                return False
        
        return True'''
    
    def _generate_config(self, platform_info: Dict, classification: Any) -> Dict[str, Any]:
        """Generate configuration file"""
        return {
            "platform": platform_info['name'],
            "display_name": platform_info.get('display_name', platform_info['name'].title()),
            "platform_type": classification.platform_type.value,
            "base_url": platform_info.get('base_url'),
            "auth_type": platform_info.get('auth_method', {}).get('type'),
            "discovery_quality": platform_info.get('discovery_quality', 'unknown'),
            "generated_at": datetime.now().isoformat()
        }
    
    def _generate_examples(self, platform_name: str, extracted_api: Any) -> List[Dict[str, Any]]:
        """Generate usage examples"""
        examples = []
        
        # Generate example for first 3 operations
        for endpoint in extracted_api.endpoints[:3]:
            example = {
                "name": f"{endpoint.method} {endpoint.path}",
                "description": endpoint.summary or "Execute operation",
                "config": {
                    "operation": endpoint.operation_id or "custom",
                    "api_token": "your_api_token_here"
                },
                "input_data": {}
            }
            
            # Add sample parameters
            for param in endpoint.parameters[:3]:
                if param.required:
                    example["input_data"][param.name] = param.example or f"sample_{param.name}"
            
            examples.append(example)
        
        return examples
    
    def _generate_test_code(self, class_name: str, platform_name: str) -> str:
        """Generate test code"""
        return f'''"""
Test {platform_name.title()} Integration
"""

import pytest
import asyncio
from {platform_name}_integration_node import {class_name}


@pytest.fixture
def node():
    """Create test node instance"""
    return {class_name}()


@pytest.fixture
def test_config():
    """Test configuration"""
    return {{
        "api_token": "test_token",
        "operation": "list"
    }}


def test_node_definition(node):
    """Test node definition"""
    definition = node.get_definition()
    
    assert definition.id == "{platform_name}_integration"
    assert definition.name == "{platform_name.title()} Integration"
    assert len(definition.inputs) == 2
    assert len(definition.outputs) == 2


def test_config_validation(node, test_config):
    """Test configuration validation"""
    node.config = test_config
    assert node.validate_config() == True
    
    # Test missing required field
    node.config = {{}}
    assert node.validate_config() == False


@pytest.mark.asyncio
async def test_execute(node, test_config):
    """Test execute method"""
    node.config = test_config
    
    context = {{
        'inputs': {{
            'trigger': {{}},
            'data': {{}}
        }}
    }}
    
    # This will fail without real API token
    result = await node.execute(context)
    
    assert 'error' in result or 'result' in result
    assert 'execution_time' in result
'''
    
    def _generate_readme(self, platform_info: Dict, classification: Any, 
                        extracted_api: Any) -> str:
        """Generate README documentation"""
        return f'''# {platform_info['name'].title()} Integration Node

## Overview
This integration provides comprehensive access to the {platform_info['name'].title()} API.

- **Platform Type**: {classification.platform_type.value}
- **Authentication**: {extracted_api.authentication.get('type', 'Unknown')}
- **Base URL**: {platform_info.get('base_url', 'N/A')}
- **Discovery Quality**: {platform_info.get('discovery_quality', 'Unknown')}

## Configuration

### Required Fields
- `api_token` or `api_key`: Your {platform_info['name'].title()} authentication credential
- `operation`: The operation to perform

### Optional Fields
- `timeout_seconds`: Request timeout (default: 30)
- `retry_attempts`: Number of retries (default: 3)

## Available Operations
{chr(10).join(['- ' + op for op in classification.primary_operations[:10]])}

## Usage Example

```python
from {platform_info['name']}_integration_node import {platform_info['name'].title()}IntegrationNode

# Create node instance
node = {platform_info['name'].title()}IntegrationNode()

# Configure
node.config = {{
    "api_token": "your_token_here",
    "operation": "list"
}}

# Execute
context = {{
    'inputs': {{
        'trigger': {{}},
        '{classification.input_port_name}': {{
            # Your data here
        }}
    }}
}}

result = await node.execute(context)
```

## Error Handling
The integration includes automatic retry logic with exponential backoff for failed requests.

## Rate Limiting
Please refer to {platform_info['name'].title()} API documentation for rate limiting details.

---
Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
'''
    
    def _generate_requirements(self) -> List[str]:
        """Generate requirements list"""
        return [
            "aiohttp>=3.8.0",
            "python-dateutil>=2.8.0",
            "typing-extensions>=4.0.0"
        ]


# Test function
def test_generator():
    """Test the universal node generator"""
    from platform_intelligence import PlatformIntelligence, PlatformType
    from api_information_extractor import APIInformationExtractor, EndpointInfo, ParameterSchema, ExtractedAPIInfo
    
    generator = UniversalNodeGenerator()
    intelligence = PlatformIntelligence()
    
    # Sample platform info
    platform_info = {
        'name': 'testapi',
        'display_name': 'Test API',
        'base_url': 'https://api.testapi.com',
        'auth_method': {'type': 'bearer'},
        'discovery_quality': 'high'
    }
    
    # Get classification
    classification = intelligence.classify_platform(platform_info)
    
    # Create sample API info
    sample_endpoint = EndpointInfo(
        path='/items',
        method='GET',
        operation_id='list_items',
        summary='List all items',
        description='Retrieve a list of items',
        parameters=[],
        request_body=None,
        response_schemas={},
        error_codes={},
        examples=[],
        rate_limits=None,
        auth_required=True
    )
    
    extracted_api = ExtractedAPIInfo(
        endpoints=[sample_endpoint],
        global_parameters=[],
        authentication={'type': 'bearer'},
        base_headers={'Content-Type': 'application/json'},
        rate_limits={},
        error_patterns={},
        data_formats={}
    )
    
    # Generate integration
    integration = generator.generate_integration(
        platform_info,
        classification,
        extracted_api
    )
    
    print(f"\n✅ Generated Integration for {integration.platform_name}")
    print(f"  Class Name: {integration.class_name}")
    print(f"  Code Length: {len(integration.code)} characters")
    print(f"  Config Keys: {list(integration.config.keys())}")
    print(f"  Examples: {len(integration.examples)}")
    print(f"  Requirements: {integration.requirements}")
    
    # Save sample code
    with open(f"/tmp/{integration.platform_name}_integration.py", 'w') as f:
        f.write(integration.code)
    
    print(f"\n  Sample code saved to /tmp/{integration.platform_name}_integration.py")
    
    return integration


if __name__ == "__main__":
    test_generator()