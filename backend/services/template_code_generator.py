"""
Template-Based Code Generator
=============================
Generates integration nodes in the exact format specified by the user's Notion template
"""

from typing import Dict, List, Any, Optional
import json
import re
from datetime import datetime


class TemplateCodeGenerator:
    """
    Generates integration nodes following the exact Notion template format
    """
    
    def __init__(self):
        self.base_template = self._get_base_template()
    
    def generate_integration_node(self, platform_data: Dict[str, Any]) -> str:
        """Generate complete integration node code following the template"""
        
        platform_name = platform_data.get('platform', 'Unknown')
        endpoints = platform_data.get('endpoints', [])
        capabilities = platform_data.get('capabilities', [])
        
        # Generate class name
        class_name = self._generate_class_name(platform_name)
        
        # Generate operations enum
        operations_enum = self._generate_operations_enum(capabilities)
        
        # Generate config schema
        config_schema = self._generate_config_schema(platform_name, capabilities)
        
        # Generate examples
        examples = self._generate_examples(platform_name, capabilities)
        
        # Generate execute methods
        execute_methods = self._generate_execute_methods(capabilities)
        
        # Generate helper methods
        helper_methods = self._generate_helper_methods(platform_name, capabilities)
        
        # Assemble the complete code
        platform_id = platform_name.lower().replace(' ', '_') + '_integration'
        
        # Generate default operation name from first capability
        if capabilities:
            first_cap = capabilities[0]
            endpoint = first_cap.get('endpoint', '')
            if endpoint and endpoint != '/api/operation':
                default_operation = endpoint.replace('/api/', '').replace('/', '_').replace('.', '_').replace('{', '').replace('}', '')
                default_operation = re.sub(r'[^a-z0-9_]', '', default_operation.lower())
            else:
                default_operation = first_cap.get('name', 'default_operation').lower().replace(' ', '_')
                default_operation = re.sub(r'[^a-z0-9_]', '', default_operation)
        else:
            default_operation = 'default_operation'
        
        code = self.base_template.format(
            platform_name=platform_name,
            platform_name_upper=platform_name.upper().replace(' ', '_'),
            platform_id=platform_id,
            class_name=class_name,
            platform_description=self._generate_description(platform_name, capabilities),
            platform_icon=self._get_platform_icon(platform_name),
            operations_enum=operations_enum,
            config_schema=config_schema,
            examples=examples,
            execute_methods=execute_methods,
            helper_methods=helper_methods,
            base_url=self._get_base_url(platform_name),
            api_version=platform_data.get('api_version', '1.0.0'),
            default_operation=default_operation,
            defaults=json.dumps({
                "operation": default_operation,
                "retry_attempts": 3,
                "timeout_seconds": 30
            }, indent=20),
            generated_date=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        )
        
        return code
    
    def _get_base_template(self) -> str:
        """Base template following the exact Notion format"""
        return '''"""
{platform_name} Integration Node
=======================
Comprehensive {platform_name} API integration for {platform_description}.
"""

from typing import Dict, Any, List, Optional, TYPE_CHECKING
import json
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

if TYPE_CHECKING:
    import aiohttp


class {class_name}(BaseNode):
    """Comprehensive {platform_name} API integration node"""
    
    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="{platform_id}",
            name="{platform_name} Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with {platform_name} {platform_description}",
            icon="{platform_icon}",
            inputs=[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the {platform_name} operation"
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
                    description="{platform_name} API response"
                ),
                NodePort(
                    id="error",
                    name="Error",
                    type="object",
                    description="Error information if operation fails"
                )
            ],
            config=NodeConfig(
                schema={{
                    "type": "object",
                    "properties": {config_schema},
                    "required": ["api_token", "operation"],
                    "additionalProperties": False
                }},
                examples={examples},
                defaults={defaults}
            )
        )
    
    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute {platform_name} API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime
        
        try:
            # Get inputs
            inputs = context.get('inputs', {{}})
            query_data = inputs.get('query_data', {{}})
            
            # Get configuration
            api_token = self.config.get('api_token', '')
            operation = self.config.get('operation', '{default_operation}')
            retry_attempts = self.config.get('retry_attempts', 3)
            timeout_seconds = self.config.get('timeout_seconds', 30)
            
            if not api_token:
                return {{
                    'success': False,
                    'error': '{platform_name} API token is required',
                    'operation': operation
                }}
            
            # Setup headers
            headers = {{
                'Authorization': f'Bearer {{api_token}}',
                'Content-Type': 'application/json'
            }}
            
            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(session, headers, operation, query_data)
                        
                        # Set outputs properly
                        if result.get('success', False):
                            # Success output
                            return {{
                                'result': result,
                                'status': 'success',
                                'execution_time': datetime.now().isoformat()
                            }}
                        else:
                            # Error output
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
                'error': f'{platform_name} integration failed: {{str(e)}}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }}
    
    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific {platform_name} operation"""
        base_url = '{base_url}'
        
{execute_methods}
        
        else:
            return {{
                'success': False,
                'error': f'Unsupported operation: {{operation}}',
                'operation': operation
            }}
    
{helper_methods}
    
    def generate_code(self, language: str = "python") -> str:
        operation = self.config.get('operation', '{default_operation}')
        
        return f\'''
async def {{self.node_id.replace('-', '_')}}(input_data, context):
    """{platform_name} integration - {{operation}}"""
    import aiohttp
    import asyncio
    
    # Configuration
    api_token = "{{self.config.get('api_token', 'YOUR_{platform_name_upper}_TOKEN')}}"
    operation = "{{operation}}"
    
    headers = {{{{
        'Authorization': f'Bearer {{{{api_token}}}}',
        'Content-Type': 'application/json'
    }}}}
    
    base_url = '{base_url}'
    
    try:
        async with aiohttp.ClientSession() as session:
            # Add operation-specific logic here
            url = f'{{{{base_url}}}}/{{{{operation}}}}'
            
            async with session.post(url, headers=headers, json=input_data) as response:
                if response.status == 200:
                    data = await response.json()
                    return {{{{
                        'success': True,
                        'data': data
                    }}}}
                else:
                    return {{{{'success': False, 'error': f'Request failed: {{{{response.status}}}}'}}}}
                    
    except Exception as e:
        return {{{{'success': False, 'error': str(e)}}}}
\'''
'''
    
    def _generate_class_name(self, platform_name: str) -> str:
        """Generate class name from platform name"""
        # Convert to PascalCase
        name = ''.join(word.capitalize() for word in re.findall(r'[a-zA-Z0-9]+', platform_name))
        return f"{name}IntegrationNode"
    
    def _generate_description(self, platform_name: str, capabilities: List[Dict]) -> str:
        """Generate platform description based on capabilities"""
        if not capabilities:
            return f"{platform_name} API operations"
        
        # Categorize capabilities
        categories = {}
        for cap in capabilities:
            category = cap.get('category', 'General')
            if category not in categories:
                categories[category] = 0
            categories[category] += 1
        
        if len(categories) == 1:
            return list(categories.keys())[0].lower()
        elif len(categories) <= 3:
            return ', '.join(categories.keys()).lower()
        else:
            return f"API operations including {', '.join(list(categories.keys())[:3]).lower()}, and more"
    
    def _get_platform_icon(self, platform_name: str) -> str:
        """Get appropriate icon for platform"""
        icons = {
            'slack': '💬',
            'notion': '📝',
            'github': '🐙',
            'gmail': '📧',
            'calendar': '📅',
            'drive': '📁',
            'sheets': '📊',
            'stripe': '💳',
            'twilio': '📱',
            'discord': '🎮',
            'twitter': '🐦',
            'facebook': '📘',
            'instagram': '📷',
            'linkedin': '💼',
            'youtube': '📺',
            'spotify': '🎵',
            'zoom': '🎥',
            'teams': '👥',
            'dropbox': '📦',
            'trello': '📋',
            'asana': '✅',
            'jira': '🎯'
        }
        
        platform_lower = platform_name.lower()
        for key, icon in icons.items():
            if key in platform_lower:
                return icon
        
        return '🔌'  # Default API icon
    
    def _generate_operations_enum(self, capabilities: List[Dict]) -> str:
        """Generate operations enum from capabilities"""
        if not capabilities:
            return '"default_operation"'
        
        operations = []
        seen_names = set()
        
        for cap in capabilities:
            # Generate clean operation name from endpoint or name
            endpoint = cap.get('endpoint', '')
            if endpoint and endpoint != '/api/operation':
                # Use endpoint to create operation name (e.g., /api/conversations.list -> conversations_list)
                name = endpoint.replace('/api/', '').replace('/', '_').replace('.', '_').replace('{', '').replace('}', '')
                name = re.sub(r'[^a-z0-9_]', '', name.lower())
            else:
                # Fallback to name field
                name = cap.get('name', '').lower().replace(' ', '_').replace('-', '_')
                name = re.sub(r'[^a-z0-9_]', '', name)
            
            if name and name not in seen_names:
                operations.append(f'"{name}"')
                seen_names.add(name)
        
        # Don't limit operations - include all of them
        # operations = operations[:20] if len(operations) > 20 else operations
        
        return ',\n                                '.join(operations)
    
    def _generate_config_schema(self, platform_name: str, capabilities: List[Dict]) -> str:
        """Generate configuration schema"""
        operations_enum = self._generate_operations_enum(capabilities)
        
        # Generate default operation name from first capability
        if capabilities:
            first_cap = capabilities[0]
            endpoint = first_cap.get('endpoint', '')
            if endpoint and endpoint != '/api/operation':
                default_operation = endpoint.replace('/api/', '').replace('/', '_').replace('.', '_').replace('{', '').replace('}', '')
                default_operation = re.sub(r'[^a-z0-9_]', '', default_operation.lower())
            else:
                default_operation = first_cap.get('name', 'default_operation').lower().replace(' ', '_')
                default_operation = re.sub(r'[^a-z0-9_]', '', default_operation)
        else:
            default_operation = 'default_operation'
        
        return f'''
                        "api_token": {{
                            "type": "string",
                            "title": "{platform_name} API Token",
                            "description": "Your {platform_name} API token or key",
                            "format": "password"
                        }},
                        "operation": {{
                            "type": "string",
                            "enum": [
                                {operations_enum}
                            ],
                            "default": "{default_operation}",
                            "title": "Operation",
                            "description": "The {platform_name} API operation to perform"
                        }},
                        "retry_attempts": {{
                            "type": "integer",
                            "title": "Retry Attempts",
                            "description": "Number of retry attempts for failed requests",
                            "minimum": 0,
                            "maximum": 5,
                            "default": 3
                        }},
                        "timeout_seconds": {{
                            "type": "integer",
                            "title": "Request Timeout",
                            "description": "Request timeout in seconds",
                            "minimum": 1,
                            "maximum": 300,
                            "default": 30
                        }}'''
    
    def _generate_examples(self, platform_name: str, capabilities: List[Dict]) -> str:
        """Generate configuration examples"""
        if not capabilities:
            return "[]"
        
        examples = []
        
        # Take first 3 capabilities as examples
        for i, cap in enumerate(capabilities[:3]):
            # Generate clean operation name from endpoint or name
            endpoint = cap.get('endpoint', '')
            if endpoint and endpoint != '/api/operation':
                # Use endpoint to create operation name
                operation_id = endpoint.replace('/api/', '').replace('/', '_').replace('.', '_').replace('{', '').replace('}', '')
                operation_id = re.sub(r'[^a-z0-9_]', '', operation_id.lower())
                # Create a readable name from endpoint
                name = endpoint.split('/')[-1].replace('.', ' ').replace('_', ' ').title()
            else:
                # Fallback to name field
                name = cap.get('name', f'operation_{i+1}')
                operation_id = name.lower().replace(' ', '_').replace('-', '_')
                operation_id = re.sub(r'[^a-z0-9_]', '', operation_id)
            
            description = cap.get('description', f'{name} operation for {platform_name}')
            method = cap.get('method', 'POST')
            
            example = {
                "name": f"{name} Example",
                "description": description,
                "config": {
                    "operation": operation_id,
                }
            }
            
            # Add operation-specific config
            if 'parameters' in cap and cap['parameters']:
                # Add common parameters
                for param in cap['parameters'][:3]:  # First 3 params
                    param_name = param.get('name', '')
                    if param_name and param_name not in ['api_token', 'operation']:
                        example['config'][param_name] = param.get('example', f'example_{param_name}')
            
            examples.append(example)
        
        return json.dumps(examples, indent=20)
    
    def _generate_execute_methods(self, capabilities: List[Dict]) -> str:
        """Generate execute methods for each operation"""
        if not capabilities:
            return '        # No operations available'
        
        methods = []
        
        for cap in capabilities:  # Include all operations
            # Generate clean operation name from endpoint or name
            endpoint = cap.get('endpoint', '')
            if endpoint and endpoint != '/api/operation':
                # Use endpoint to create operation name (e.g., /api/conversations.list -> conversations_list)
                name = endpoint.replace('/api/', '').replace('/', '_').replace('.', '_').replace('{', '').replace('}', '')
                name = re.sub(r'[^a-z0-9_]', '', name.lower())
            else:
                # Fallback to name field
                name = cap.get('name', '').lower().replace(' ', '_').replace('-', '_')
                name = re.sub(r'[^a-z0-9_]', '', name)
            
            if not name:
                continue
                
            method_code = f'''        if operation == '{name}':
            return await self._{name}(session, headers, base_url)
        '''
            methods.append(method_code)
        
        return '\n'.join(methods)
    
    def _generate_helper_methods(self, platform_name: str, capabilities: List[Dict]) -> str:
        """Generate helper methods for each operation"""
        if not capabilities:
            return '    # No helper methods needed'
        
        methods = []
        
        for cap in capabilities:  # Include all capabilities
            # Generate clean method name from endpoint or name
            endpoint = cap.get('endpoint', '')
            if endpoint and endpoint != '/api/operation':
                # Use endpoint to create method name (e.g., /api/conversations.list -> conversations_list)
                name = endpoint.replace('/api/', '').replace('/', '_').replace('.', '_').replace('{', '').replace('}', '')
                name = re.sub(r'[^a-z0-9_]', '', name.lower())
            else:
                # Fallback to name field
                name = cap.get('name', '').lower().replace(' ', '_').replace('-', '_')
                name = re.sub(r'[^a-z0-9_]', '', name)
            
            # Ensure we have a valid name
            if not name:
                name = f"operation_{methods.__len__() + 1}"
            
            method = cap.get('method', 'POST')
            description = cap.get('description', 'API operation')
            
            # Fix the URL construction - don't append /api if endpoint already contains it
            if endpoint.startswith('/api/'):
                url_template = f'{{base_url}}{endpoint}'
            elif endpoint.startswith('/'):
                url_template = f'{{base_url}}{endpoint}'
            else:
                # Generate endpoint from method name if missing
                if not endpoint:
                    method_name = cap.get('name', 'operation').lower().replace(' ', '_')
                    endpoint = f"api/{method_name}"
                url_template = f'{{base_url}}/{endpoint}'
            
            # For Slack specifically, fix the base URL usage
            if platform_name.lower() == 'slack' and endpoint.startswith('/api/'):
                # Slack uses https://slack.com/api as base, so remove /api from endpoint
                clean_endpoint = endpoint.replace('/api/', '')
                url_template = f'{{base_url}}/{clean_endpoint}'
            
            method_code = f'''    async def _{name}(self, session, headers: dict, base_url: str) -> dict:
        """{description}"""
        url = f'{url_template}'
        
        payload = {{}}
        # Add operation-specific parameters here
        
        async with session.{method.lower()}(url, headers=headers, json=payload) as response:
            if response.status == 200:
                data = await response.json()
                return {{
                    'success': True,
                    'operation': '{name}',
                    'data': data
                }}
            else:
                error_text = await response.text()
                return {{
                    'success': False,
                    'error': f'{description} failed: {{error_text}}',
                    'status_code': response.status
                }}
    '''
            methods.append(method_code)
        
        return '\n'.join(methods)
    
    def _get_base_url(self, platform_name: str) -> str:
        """Get base URL for platform"""
        urls = {
            'slack': 'https://slack.com/api',
            'notion': 'https://api.notion.com/v1',
            'github': 'https://api.github.com',
            'gmail': 'https://gmail.googleapis.com/gmail/v1',
            'calendar': 'https://www.googleapis.com/calendar/v3',
            'drive': 'https://www.googleapis.com/drive/v3',
            'sheets': 'https://sheets.googleapis.com/v4',
            'stripe': 'https://api.stripe.com/v1',
            'twilio': 'https://api.twilio.com/2010-04-01',
            'discord': 'https://discord.com/api/v10',
            'twitter': 'https://api.twitter.com/2',
            'dropbox': 'https://api.dropboxapi.com/2',
            'trello': 'https://api.trello.com/1'
        }
        
        platform_lower = platform_name.lower()
        for key, url in urls.items():
            if key in platform_lower:
                return url
        
        return f'https://api.{platform_lower}.com'
    
    def generate_integration_package(self, platform_data: Dict[str, Any]) -> Dict[str, str]:
        """Generate complete integration package with all files"""
        
        platform_name = platform_data.get('platform', 'Unknown')
        node_code = self.generate_integration_node(platform_data)
        
        # Generate additional files
        files = {
            f'{platform_name.lower()}_integration.py': node_code,
            'requirements.txt': self._generate_requirements(),
            'README.md': self._generate_readme(platform_name, platform_data),
            'test_integration.py': self._generate_tests(platform_name, platform_data),
            'config.example.json': self._generate_config_example(platform_name, platform_data)
        }
        
        return files
    
    def _generate_requirements(self) -> str:
        """Generate requirements.txt"""
        return '''aiohttp>=3.8.0
asyncio>=3.9.0
pydantic>=1.10.0
typing-extensions>=4.0.0
'''
    
    def _generate_readme(self, platform_name: str, platform_data: Dict) -> str:
        """Generate README.md"""
        generated_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        return f'''# {platform_name} Integration Node

Comprehensive {platform_name} API integration for workflow automation.

## Features

- **{len(platform_data.get('capabilities', []))} API Operations** - Full coverage of {platform_name} API
- **Automatic Retries** - Built-in retry logic with exponential backoff
- **Type Safety** - Full type hints and validation
- **Error Handling** - Comprehensive error handling and logging
- **Examples** - Ready-to-use configuration examples

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure your API token:
```python
config = {{
    "api_token": "your_{platform_name.lower()}_token",
    "operation": "your_operation",
    "timeout_seconds": 30
}}
```

3. Use in your workflow:
```python
from {platform_name.lower()}_integration import {self._generate_class_name(platform_name)}

node = {self._generate_class_name(platform_name)}(config)
result = await node.execute(context)
```

## API Coverage

This integration supports {len(platform_data.get('capabilities', []))} {platform_name} API operations:

{self._generate_api_list(platform_data.get('capabilities', []))}

## Configuration

See `config.example.json` for a complete configuration example.

## Testing

Run the test suite:
```bash
python test_integration.py
```

Generated on {generated_date}
'''
    
    def _generate_api_list(self, capabilities: List[Dict]) -> str:
        """Generate API operations list for README"""
        if not capabilities:
            return "- No operations available"
        
        items = []
        for cap in capabilities[:20]:  # First 20 operations
            name = cap.get('name', 'Unknown')
            method = cap.get('method', 'POST')
            endpoint = cap.get('endpoint', '/api/operation')
            items.append(f"- **{name}** - `{method} {endpoint}`")
        
        if len(capabilities) > 20:
            items.append(f"- And {len(capabilities) - 20} more operations...")
        
        return '\n'.join(items)
    
    def _generate_tests(self, platform_name: str, platform_data: Dict) -> str:
        """Generate test file"""
        return f'''"""
Test suite for {platform_name} Integration Node
"""

import asyncio
import pytest
from {platform_name.lower()}_integration import {self._generate_class_name(platform_name)}


class Test{self._generate_class_name(platform_name)}:
    
    def setup_method(self):
        self.config = {{
            "api_token": "test_token",
            "operation": "test_operation",
            "timeout_seconds": 10
        }}
        self.node = {self._generate_class_name(platform_name)}(self.config)
    
    @pytest.mark.asyncio
    async def test_node_creation(self):
        """Test node creation"""
        assert self.node is not None
        assert self.node.config["api_token"] == "test_token"
    
    @pytest.mark.asyncio
    async def test_definition(self):
        """Test node definition"""
        definition = self.node.get_definition()
        assert definition.name == "{platform_name} Integration"
        assert len(definition.inputs) == 2
        assert len(definition.outputs) == 2
    
    @pytest.mark.asyncio
    async def test_missing_token(self):
        """Test execution without API token"""
        config = {{"operation": "test_operation"}}
        node = {self._generate_class_name(platform_name)}(config)
        
        result = await node.execute({{"inputs": {{}}}})
        
        assert result["success"] is False
        assert "token" in result["error"].lower()


if __name__ == "__main__":
    pytest.main([__file__])
'''
    
    def _generate_config_example(self, platform_name: str, platform_data: Dict) -> str:
        """Generate example configuration"""
        capabilities = platform_data.get('capabilities', [])
        first_op = capabilities[0].get('name', 'default_operation').lower().replace(' ', '_') if capabilities else 'default_operation'
        
        config = {
            "api_token": f"your_{platform_name.lower()}_api_token",
            "operation": first_op,
            "retry_attempts": 3,
            "timeout_seconds": 30
        }
        
        return json.dumps(config, indent=2)


# Usage example
def generate_platform_integration(platform_data: Dict[str, Any]) -> Dict[str, str]:
    """Generate complete platform integration"""
    generator = TemplateCodeGenerator()
    return generator.generate_integration_package(platform_data)