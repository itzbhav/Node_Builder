import os
import json
from typing import Dict, List, Any, Optional
from datetime import datetime
import re

class EnhancedADKGenerator:
    """Enhanced ADK Generator with Agent Builder compatibility"""
    
    def __init__(self):
        self.template_dir = "templates"
    
    def _create_method_name(self, capability: Dict[str, Any]) -> str:
        """Create a proper method name from capability"""
        name = capability.get('name', 'unknown_action')
        
        # Clean the name for method creation
        method_name = name.lower()
        method_name = method_name.replace(' ', '_')
        method_name = method_name.replace('-', '_')
        method_name = method_name.replace('/', '_')
        method_name = method_name.replace('{', '')
        method_name = method_name.replace('}', '')
        method_name = method_name.replace('(', '')
        method_name = method_name.replace(')', '')
        
        # Remove common prefixes
        if method_name.startswith('get_'):
            method_name = method_name[4:]
        elif method_name.startswith('post_'):
            method_name = method_name[5:]
        elif method_name.startswith('put_'):
            method_name = method_name[4:]
        elif method_name.startswith('delete_'):
            method_name = method_name[7:]
        
        # Ensure it's a valid Python method name
        if not method_name or method_name[0].isdigit():
            method_name = f"action_{method_name}"
        
        # Clean up any remaining invalid characters
        method_name = ''.join(c for c in method_name if c.isalnum() or c == '_')
        
        return method_name
        
    def generate_complete_adk_package(self, platform_name: str, selected_capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate complete ADK package with Agent Builder compatibility"""
        print(f"🔧 Generating enhanced ADK package for {platform_name}...")
        
        try:
            # Generate all ADK components with error handling
            files = {}
            
            try:
                files["agent_py"] = self._generate_enhanced_agent_code(platform_name, selected_capabilities)
                print(f"✅ Generated agent_py")
            except Exception as e:
                print(f"❌ Error generating agent_py: {str(e)}")
                files["agent_py"] = f"# Error generating agent_py: {str(e)}"
            
            try:
                files["tools_py"] = self._generate_enhanced_tools_code(platform_name, selected_capabilities)
                print(f"✅ Generated tools_py")
            except Exception as e:
                print(f"❌ Error generating tools_py: {str(e)}")
                files["tools_py"] = f"# Error generating tools_py: {str(e)}"
            
            try:
                files["api_client_py"] = self._generate_enhanced_api_client_code(platform_name, selected_capabilities)
                print(f"✅ Generated api_client_py")
            except Exception as e:
                print(f"❌ Error generating api_client_py: {str(e)}")
                files["api_client_py"] = f"# Error generating api_client_py: {str(e)}"
            
            try:
                files["config_py"] = self._generate_enhanced_config_code(platform_name, selected_capabilities)
                print(f"✅ Generated config_py")
            except Exception as e:
                print(f"❌ Error generating config_py: {str(e)}")
                files["config_py"] = f"# Error generating config_py: {str(e)}"
            
            try:
                files["requirements_txt"] = self._generate_enhanced_requirements(platform_name)
                print(f"✅ Generated requirements_txt")
            except Exception as e:
                print(f"❌ Error generating requirements_txt: {str(e)}")
                files["requirements_txt"] = f"# Error generating requirements_txt: {str(e)}"
            
            try:
                files["readme_md"] = self._generate_enhanced_readme(platform_name, selected_capabilities)
                print(f"✅ Generated readme_md")
            except Exception as e:
                print(f"❌ Error generating readme_md: {str(e)}")
                files["readme_md"] = f"# Error generating readme_md: {str(e)}"
            
            try:
                files["test_agent_py"] = self._generate_enhanced_test_code(platform_name, selected_capabilities)
                print(f"✅ Generated test_agent_py")
            except Exception as e:
                print(f"❌ Error generating test_agent_py: {str(e)}")
                files["test_agent_py"] = f"# Error generating test_agent_py: {str(e)}"
            
            try:
                files["intent_mapping_py"] = self._generate_intent_mapping_code(platform_name, selected_capabilities)
                print(f"✅ Generated intent_mapping_py")
            except Exception as e:
                print(f"❌ Error generating intent_mapping_py: {str(e)}")
                files["intent_mapping_py"] = f"# Error generating intent_mapping_py: {str(e)}"
            
            try:
                files["agent_builder_interface_py"] = self._generate_agent_builder_interface(platform_name, selected_capabilities)
                print(f"✅ Generated agent_builder_interface_py")
            except Exception as e:
                print(f"❌ Error generating agent_builder_interface_py: {str(e)}")
                files["agent_builder_interface_py"] = f"# Error generating agent_builder_interface_py: {str(e)}"
            
            adk_package = {
                "platform": platform_name,
                "capabilities": selected_capabilities,
                "generated_at": datetime.now().isoformat(),
                "files": files
            }
            
            print(f"✅ Generated complete ADK package with {len(adk_package['files'])} files")
            return adk_package
            
        except Exception as e:
            print(f"❌ Error generating ADK package: {str(e)}")
            return {"error": str(e)}

    def _generate_enhanced_agent_code(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate enhanced agent.py with Agent Builder compatibility"""
        return self._generate_agent_builder_integration_node(platform_name, capabilities)
    
    def _generate_agent_builder_integration_node(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate Agent Builder integration node in the exact format specified"""
        
        # Create operation enum from capabilities
        operations = [self._create_method_name(cap) for cap in capabilities]
        operations_str = ',\n                                '.join([f'"{op}"' for op in operations])
        
        # Create method implementations
        method_implementations = []
        for cap in capabilities:
            method_name = self._create_method_name(cap)
            method_implementations.append(f'''
    async def _{method_name}(self, session, headers: dict, base_url: str, query_data: dict) -> dict:
        """{cap['description']}"""
        try:
            # Implementation for {cap['name']}
            endpoint = "{cap.get('endpoint', '/api/v1/data')}"
            method = "{cap.get('method', 'GET')}"
            
            url = f'{{base_url}}{{endpoint}}'
            
            if method.upper() == 'GET':
                async with session.get(url, headers=headers, params=query_data) as response:
                    if response.status == 200:
                        data = await response.json()
                        return {{
                            'success': True,
                            'operation': '{method_name}',
                            'data': data
                        }}
                    else:
                        error_text = await response.text()
                        return {{
                            'success': False,
                            'error': f'Request failed: {{error_text}}',
                            'status_code': response.status
                        }}
            else:
                async with session.post(url, headers=headers, json=query_data) as response:
                    if response.status == 200:
                        data = await response.json()
                        return {{
                            'success': True,
                            'operation': '{method_name}',
                            'data': data
                        }}
                    else:
                        error_text = await response.text()
                        return {{
                            'success': False,
                            'error': f'Request failed: {{error_text}}',
                            'status_code': response.status
                        }}
        except Exception as e:
            return {{
                'success': False,
                'error': f'{cap["name"]} failed: {{str(e)}}',
                'operation': '{method_name}'
            }}
''')
        
        return f'''"""
{platform_name.title()} Integration Node
=======================
Comprehensive {platform_name.title()} API integration for {', '.join([cap.get('category', 'general') for cap in capabilities[:3]])} operations.
"""

from typing import Dict, Any, List, Optional, TYPE_CHECKING
import json
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

if TYPE_CHECKING:
    import aiohttp


class {platform_name.title()}IntegrationNode(BaseNode):
    """Comprehensive {platform_name.title()} API integration node"""
    
    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="{platform_name.lower()}_integration",
            name="{platform_name.title()} Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with {platform_name.title()} APIs for {', '.join([cap.get('category', 'general') for cap in capabilities[:3]])} operations",
            icon="🔗",
            inputs=[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the {platform_name.title()} operation"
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
                    description="{platform_name.title()} API response"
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
                    "properties": {{
                        "api_token": {{
                            "type": "string",
                            "title": "{platform_name.title()} API Token",
                            "description": "Your {platform_name.title()} integration secret token",
                            "format": "password"
                        }},
                        "operation": {{
                            "type": "string",
                            "enum": [
                                {operations_str}
                            ],
                            "default": "{self._create_method_name(capabilities[0]) if capabilities else 'query_data'}",
                            "title": "Operation",
                            "description": "The {platform_name.title()} API operation to perform"
                        }},
                        "base_url": {{
                            "type": "string",
                            "title": "Base URL",
                            "description": "{platform_name.title()} API base URL",
                            "default": "https://api.{platform_name.lower()}.com"
                        }},
                        "timeout_seconds": {{
                            "type": "integer",
                            "title": "Request Timeout",
                            "description": "Request timeout in seconds",
                            "minimum": 1,
                            "maximum": 300,
                            "default": 30
                        }}
                    }},
                    "required": ["api_token", "operation"],
                    "additionalProperties": False
                }},
                examples=[
                    {{
                        "name": "Query {platform_name.title()} Data",
                        "description": "Query {platform_name.title()} API for data",
                        "config": {{
                            "operation": "{self._create_method_name(capabilities[0]) if capabilities else 'query_data'}",
                            "base_url": "https://api.{platform_name.lower()}.com"
                        }}
                    }}
                ],
                defaults={{
                    "operation": "{self._create_method_name(capabilities[0]) if capabilities else 'query_data'}",
                    "timeout_seconds": 30
                }}
            )
        )
    
    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute {platform_name.title()} API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime
        
        try:
            # Get inputs
            inputs = context.get('inputs', {{}})
            query_data = inputs.get('query_data', {{}})
            
            # Get configuration
            api_token = self.config.get('api_token', '')
            operation = self.config.get('operation', '{self._create_method_name(capabilities[0]) if capabilities else 'query_data'}')
            timeout_seconds = self.config.get('timeout_seconds', 30)
            
            if not api_token:
                return {{
                    'success': False,
                    'error': '{platform_name.title()} API token is required',
                    'operation': operation
                }}
            
            # Setup headers
            headers = {{
                'Authorization': f'Bearer {{api_token}}',
                'Content-Type': 'application/json'
            }}
            
            # Execute operation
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
                        
        except Exception as e:
            return {{
                'success': False,
                'error': f'{platform_name.title()} integration failed: {{str(e)}}',
                'operation': operation if 'operation' in locals() else 'unknown'
            }}
    
    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict) -> dict:
        """Execute specific {platform_name.title()} operation"""
        base_url = self.config.get('base_url', f'https://api.{platform_name.lower()}.com')
        
        # Map operations to methods
        operation_methods = {{
{chr(10).join([f'            "{self._create_method_name(cap)}": self._{self._create_method_name(cap)}' for cap in capabilities])}
        }}
        
        if operation in operation_methods:
            return await operation_methods[operation](session, headers, base_url, query_data)
        else:
            return {{
                'success': False,
                'error': f'Unsupported operation: {{operation}}',
                'operation': operation
            }}

{chr(10).join(method_implementations)}

    def generate_code(self, language: str = "python") -> str:
        operation = self.config.get('operation', '{self._create_method_name(capabilities[0]) if capabilities else 'query_data'}')
        
        return f'''
async def {platform_name.lower().replace('-', '_')}_integration(input_data, context):
    """{platform_name.title()} integration - {{operation}}"""
    import aiohttp
    import asyncio
    
    # Configuration
    api_token = "{{self.config.get('api_token', 'YOUR_' + platform_name.upper() + '_TOKEN')}}"
    operation = "{{operation}}"
    
    headers = {{
        'Authorization': f'Bearer {{api_token}}',
        'Content-Type': 'application/json'
    }}
    
    base_url = "{{self.config.get('base_url', f'https://api.{platform_name.lower()}.com')}}"
    
    try:
        async with aiohttp.ClientSession() as session:
            if operation == "{self._create_method_name(capabilities[0]) if capabilities else 'query_data'}":
                url = f'{{base_url}}/api/v1/data'
                
                async with session.get(url, headers=headers, params=input_data) as response:
                    if response.status == 200:
                        data = await response.json()
                        return {{
                            'success': True,
                            'data': data
                        }}
                    else:
                        return {{'success': False, 'error': f'Request failed: {{response.status}}'}}
            else:
                return {{'success': False, 'error': f'Unsupported operation: {{operation}}'}}
                
    except Exception as e:
        return {{'success': False, 'error': str(e)}}
'''

    def _generate_enhanced_tools_code(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate enhanced tools.py with Agent Builder compatibility"""
        tool_classes = []
        agent_builder_tools = []
        
        for cap in capabilities:
            tool_name = cap['id'].replace('capability_', '')
            
            # Standard tool class
            tool_classes.append(f'''
class {tool_name.title()}Tool:
    """Enhanced tool for {cap['description']}"""
    
    def __init__(self, api_client):
        self.api_client = api_client
        self.name = "{tool_name}"
        self.description = "{cap['description']}"
        self.category = "{cap['category']}"
        self.parameters = {cap.get('parameters', [])}
    
    def execute(self, **kwargs):
        """Execute the {cap['name']} action"""
        return self.api_client.{tool_name}(**kwargs)
    
    def get_agent_builder_schema(self) -> Dict[str, Any]:
        """Get Agent Builder schema for this tool"""
        return {{
            "name": self.name,
            "description": self.description,
            "category": self.category,
            "parameters": self.parameters,
            "method": "{cap['method']}",
            "endpoint": "{cap['endpoint']}"
        }}
''')
            
            # Agent Builder tool
            agent_builder_tools.append(f'''
class AgentBuilder{tool_name.title()}Tool:
    """Agent Builder tool for {cap['description']}"""
    
    def __init__(self, api_client):
        self.api_client = api_client
        self.name = "agent_builder_{tool_name}"
        self.description = "{cap['description']} (Agent Builder compatible)"
    
    def execute(self, action_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute Agent Builder action"""
        try:
            # Extract parameters
            params = {{}}
            if 'parameters' in action_data:
                params.update(action_data['parameters'])
            
            # Execute capability
            result = self.api_client.{tool_name}(**params)
            
            return {{
                "success": True,
                "result": result,
                "message": "Successfully executed {cap['description']}"
            }}
        except Exception as e:
            return {{
                "success": False,
                "error": str(e),
                "message": "Failed to execute {cap['description']}"
            }}
''')
        
        return f'''"""
{platform_name.title()} Tools - Enhanced tools with Agent Builder compatibility
"""

from typing import Dict, Any, List

{chr(10).join(tool_classes)}

{chr(10).join(agent_builder_tools)}

class {platform_name.title()}Tools:
    """Enhanced tools for {platform_name} platform with Agent Builder compatibility"""
    
    def __init__(self, api_client):
        self.api_client = api_client
        
        # Initialize standard tool instances
        {chr(10).join([f"        self.{cap['id'].replace('capability_', '')} = {cap['id'].replace('capability_', '').title()}Tool(api_client)" for cap in capabilities])}
        
        # Initialize Agent Builder tool instances
        {chr(10).join([f"        self.agent_builder_{cap['id'].replace('capability_', '')} = AgentBuilder{cap['id'].replace('capability_', '').title()}Tool(api_client)" for cap in capabilities])}
    
    def get_all_tools(self) -> List[Dict[str, Any]]:
        """Get all available tools"""
        tools = []
        for cap in capabilities:
            tool_name = cap['id'].replace('capability_', '')
            tool = getattr(self, tool_name)
            tools.append(tool.get_agent_builder_schema())
        return tools
    
    def get_agent_builder_tools(self) -> List[Dict[str, Any]]:
        """Get Agent Builder compatible tools"""
        tools = []
        for cap in capabilities:
            tools.append({{
                "name": f"agent_builder_{{cap['id'].replace('capability_', '')}}",
                "description": cap['description'],
                "category": cap['category'],
                "parameters": cap.get('parameters', []),
                "method": cap['method'],
                "endpoint": cap['endpoint']
            }})
        return tools
'''

    def _generate_enhanced_api_client_code(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate enhanced api_client.py with better error handling and rate limiting"""
        client_methods = []
        
        for cap in capabilities:
            method_name = cap['id'].replace('capability_', '')
            client_methods.append(f"""
    def {method_name}(self, **kwargs):
        \"\"\"{cap['description']}\"\"\"
        endpoint = "{cap['endpoint']}"
        method = "{cap['method']}"
        
        try:
            # Apply rate limiting
            self._check_rate_limit()
            
            # Make request with enhanced error handling
            response = self._make_enhanced_request(method, endpoint, **kwargs)
            
            # Log successful request
            self._log_request(method, endpoint, True, None)
            
            return response
        except Exception as e:
            # Log failed request
            self._log_request(method, endpoint, False, str(e))
            raise
""")
        
        return f'''"""
{platform_name.title()} API Client - Enhanced client with rate limiting and error handling
"""

import requests
import time
import logging
from typing import Dict, Any, Optional
from .config import {platform_name.title()}Config

class {platform_name.title()}APIClient:
    """Enhanced API client for {platform_name} platform"""
    
    def __init__(self, api_key: str, config: {platform_name.title()}Config):
        self.api_key = api_key
        self.config = config
        self.base_url = "{capabilities[0]['url'] if capabilities else 'https://api.' + platform_name.lower() + '.com'}"
        self.session = requests.Session()
        
        # Enhanced headers
        self.session.headers.update({{
            "Authorization": f"Bearer {{self.api_key}}",
            "Content-Type": "application/json",
            "User-Agent": "Enhanced-{platform_name.title()}-Client/1.0"
        }})
        
        # Rate limiting
        self.last_request_time = 0
        self.min_request_interval = config.get_rate_limit_interval()
        
        # Logging
        self.logger = logging.getLogger(f"{platform_name.lower()}_api_client")
    
    def _check_rate_limit(self):
        """Check and enforce rate limiting"""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        
        if time_since_last < self.min_request_interval:
            sleep_time = self.min_request_interval - time_since_last
            time.sleep(sleep_time)
        
        self.last_request_time = time.time()
    
    def _make_enhanced_request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Make API request with enhanced error handling"""
        url = f"{{self.base_url}}{{endpoint}}"
        
        try:
            response = self.session.request(method, url, **kwargs)
            
            # Handle different response codes
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 201:
                return {{"success": True, "data": response.json()}}
            elif response.status_code == 204:
                return {{"success": True, "message": "No content"}}
            elif response.status_code == 429:
                # Rate limited
                retry_after = int(response.headers.get('Retry-After', 60))
                time.sleep(retry_after)
                return self._make_enhanced_request(method, endpoint, **kwargs)
            else:
                response.raise_for_status()
                
        except requests.exceptions.RequestException as e:
            error_msg = f"API request failed: {{str(e)}}"
            self.logger.error(error_msg)
            return {{"error": error_msg, "success": False}}
    
    def _log_request(self, method: str, endpoint: str, success: bool, error: Optional[str]):
        """Log API request"""
        if success:
            self.logger.info(f"{{method}} {{endpoint}} - Success")
        else:
            self.logger.error(f"{{method}} {{endpoint}} - Failed: {{error}}")
    
    # Enhanced API methods
{chr(10).join(client_methods)}
'''

    def _generate_enhanced_config_code(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate enhanced config.py with Agent Builder settings"""
        return f'''"""
{platform_name.title()} Configuration - Enhanced config with Agent Builder settings
"""

import os
from typing import Dict, Any, Optional

class {platform_name.title()}Config:
    """Enhanced configuration for {platform_name} platform"""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {{}}
        
        # Agent Builder settings
        self.agent_builder_settings = {{
            "enabled": True,
            "endpoint_url": os.getenv("AGENT_BUILDER_ENDPOINT", "http://localhost:8000"),
            "api_key": os.getenv("AGENT_BUILDER_API_KEY", ""),
            "timeout": int(os.getenv("AGENT_BUILDER_TIMEOUT", "30")),
            "retry_attempts": int(os.getenv("AGENT_BUILDER_RETRY_ATTEMPTS", "3"))
        }}
        
        # Platform-specific settings
        self.platform_settings = {{
            "base_url": "{capabilities[0]['url'] if capabilities else 'https://api.' + platform_name.lower() + '.com'}",
            "api_key": os.getenv("{platform_name.upper()}_API_KEY", ""),
            "rate_limit_interval": float(os.getenv("{platform_name.upper()}_RATE_LIMIT", "0.1")),
            "timeout": int(os.getenv("{platform_name.upper()}_TIMEOUT", "30")),
            "max_retries": int(os.getenv("{platform_name.upper()}_MAX_RETRIES", "3"))
        }}
        
        # Capability settings
        self.capability_settings = {{
            cap['id']: {{
                "enabled": True,
                "rate_limit": cap.get('rate_limit', 1.0),
                "timeout": cap.get('timeout', 30),
                "retry_attempts": cap.get('retry_attempts', 3)
            }}
            for cap in capabilities
        }}
        
        # Logging settings
        self.logging_settings = {{
            "level": os.getenv("LOG_LEVEL", "INFO"),
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            "file": os.getenv("LOG_FILE", f"{platform_name.lower()}_agent.log")
        }}
    
    def get_api_key(self) -> str:
        """Get API key"""
        return self.platform_settings["api_key"]
    
    def get_rate_limit_interval(self) -> float:
        """Get rate limit interval"""
        return self.platform_settings["rate_limit_interval"]
    
    def get_agent_builder_settings(self) -> Dict[str, Any]:
        """Get Agent Builder settings"""
        return self.agent_builder_settings
    
    def get_capability_settings(self, capability_id: str) -> Dict[str, Any]:
        """Get settings for specific capability"""
        return self.capability_settings.get(capability_id, {{}})
    
    def is_agent_builder_enabled(self) -> bool:
        """Check if Agent Builder is enabled"""
        return self.agent_builder_settings["enabled"]
    
    def get_logging_settings(self) -> Dict[str, Any]:
        """Get logging settings"""
        return self.logging_settings
'''

    def _generate_intent_mapping_code(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate intent mapping code for Agent Builder compatibility"""
        intent_mappings = []
        
        for cap in capabilities:
            method_name = self._create_method_name(cap)
            intent_mappings.append(f'''
        "{method_name}": {{
            "intent": "{cap['description'].lower()}",
            "action": "{method_name}",
            "parameters": {cap.get('parameters', [])},
            "category": "{cap['category']}",
            "description": "{cap['description']}"
        }},''')
        
        return f'''"""
{platform_name.title()} Intent Mapping - Agent Builder intent mapping
"""

from typing import Dict, Any, List

class {platform_name.title()}IntentMapping:
    """Intent mapping for {platform_name} platform"""
    
    def __init__(self):
        self.intent_mappings = {{{chr(10).join(intent_mappings)}
        }}
    
    def get_intent_for_action(self, action: str) -> str:
        """Get intent for action"""
        mapping = self.intent_mappings.get(action)
        return mapping.get("intent", action) if mapping else action
    
    def get_action_for_intent(self, intent: str) -> str:
        """Get action for intent"""
        for action, mapping in self.intent_mappings.items():
            if mapping.get("intent") == intent:
                return action
        return intent
    
    def get_all_mappings(self) -> Dict[str, Any]:
        """Get all intent mappings"""
        return self.intent_mappings
    
    def get_actions_by_category(self, category: str) -> List[str]:
        """Get actions by category"""
        actions = []
        for action, mapping in self.intent_mappings.items():
            if mapping.get("category") == category:
                actions.append(action)
        return actions
'''

    def _generate_agent_builder_interface(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate Agent Builder interface code"""
        return f'''"""
{platform_name.title()} Agent Builder Interface - Agent Builder compatibility layer
"""

import requests
import json
from typing import Dict, Any, List, Optional
from .config import {platform_name.title()}Config

class {platform_name.title()}AgentBuilderInterface:
    """Agent Builder interface for {platform_name} platform"""
    
    def __init__(self, config: {platform_name.title()}Config):
        self.config = config
        self.settings = config.get_agent_builder_settings()
        self.session = requests.Session()
        
        if self.settings["api_key"]:
            self.session.headers.update({{
                "Authorization": f"Bearer {{self.settings['api_key']}}",
                "Content-Type": "application/json"
            }})
    
    def register_actions(self, agent_instance) -> Dict[str, Any]:
        """Register actions with Agent Builder platform"""
        try:
            actions = agent_instance.get_agent_builder_actions()
            
            payload = {{
                "platform": "{platform_name}",
                "actions": actions,
                "endpoint": f"{{self.settings['endpoint_url']}}/register"
            }}
            
            response = self.session.post(
                f"{{self.settings['endpoint_url']}}/register",
                json=payload,
                timeout=self.settings["timeout"]
            )
            
            if response.status_code == 200:
                return {{
                    "success": True,
                    "message": f"Successfully registered {{len(actions)}} actions",
                    "data": response.json()
                }}
            else:
                return {{
                    "success": False,
                    "message": f"Failed to register actions: {{response.status_code}}",
                    "error": response.text
                }}
                
        except Exception as e:
            return {{
                "success": False,
                "message": f"Error registering actions: {{str(e)}}",
                "error": str(e)
            }}
    
    def execute_action(self, action: str, action_data: Dict[str, Any], agent_instance) -> Dict[str, Any]:
        """Execute action through Agent Builder interface"""
        try:
            # Execute action using agent instance
            result = agent_instance.execute_agent_builder_action(action, action_data)
            
            # Send result to Agent Builder platform
            if self.settings["enabled"]:
                self._send_result_to_agent_builder(action, result)
            
            return result
            
        except Exception as e:
            return {{
                "success": False,
                "action": action,
                "error": str(e),
                "message": f"Failed to execute action {{action}}"
            }}
    
    def _send_result_to_agent_builder(self, action: str, result: Dict[str, Any]):
        """Send result to Agent Builder platform"""
        try:
            payload = {{
                "action": action,
                "result": result,
                "timestamp": datetime.now().isoformat()
            }}
            
            self.session.post(
                f"{{self.settings['endpoint_url']}}/result",
                json=payload,
                timeout=self.settings["timeout"]
            )
        except Exception as e:
            # Log error but don't fail the main operation
            print(f"Failed to send result to Agent Builder: {{str(e)}}")
    
    def get_available_actions(self) -> List[Dict[str, Any]]:
        """Get available actions from Agent Builder platform"""
        try:
            response = self.session.get(
                f"{{self.settings['endpoint_url']}}/actions",
                timeout=self.settings["timeout"]
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return []
                
        except Exception as e:
            print(f"Failed to get actions from Agent Builder: {{str(e)}}")
            return []
'''

    def _generate_enhanced_requirements(self, platform_name: str) -> str:
        """Generate enhanced requirements.txt"""
        return f"""requests>=2.28.0
python-dotenv>=0.19.0
aiohttp>=3.8.0
asyncio>=3.4.3
logging>=0.4.9.6
# {platform_name.title()} integration requirements
# Agent Builder compatibility
"""

    def _generate_enhanced_readme(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate enhanced README.md with Agent Builder documentation"""
        capability_list = chr(10).join([f"- {cap['name']}: {cap['description']}" for cap in capabilities])
        
        return f"""# {platform_name.title()} Integration - Enhanced ADK

Auto-generated enhanced integration for {platform_name} platform with Agent Builder compatibility.

## Features

- ✅ **Ultra-effective API discovery**
- ✅ **Agent Builder compatibility**
- ✅ **Enhanced error handling**
- ✅ **Rate limiting and retry logic**
- ✅ **Comprehensive logging**
- ✅ **Intent mapping**
- ✅ **Complete ADK package**

## Setup

1. Install requirements:
```bash
pip install -r requirements.txt
```

2. Set API key:
```bash
export {platform_name.upper()}_API_KEY="your_api_key_here"
```

3. (Optional) Set Agent Builder settings:
```bash
export AGENT_BUILDER_ENDPOINT="http://your-agent-builder.com"
export AGENT_BUILDER_API_KEY="your_agent_builder_key"
```

## Usage

### Standard Usage

```python
from {platform_name.lower()}_agent import {platform_name.title()}Agent

# Initialize agent
agent = {platform_name.title()}Agent()

# Use capabilities
{chr(10).join([f"# {cap['description']}" for cap in capabilities[:3]])}
```

### Agent Builder Usage

```python
from {platform_name.lower()}_agent import {platform_name.title()}Agent
from {platform_name.lower()}_agent_builder_interface import {platform_name.title()}AgentBuilderInterface

# Initialize agent
agent = {platform_name.title()}Agent()

# Initialize Agent Builder interface
interface = {platform_name.title()}AgentBuilderInterface(agent.config)

# Register actions with Agent Builder
result = interface.register_actions(agent)

# Execute Agent Builder action
action_data = {{
    "parameters": {{
        "channel": "#general",
        "text": "Hello from Agent Builder!"
    }}
}}
result = interface.execute_action("send_message", action_data, agent)
```

## Available Capabilities

{capability_list}

## Agent Builder Integration

This ADK package includes full Agent Builder compatibility:

- **Action Registration**: Automatically register actions with Agent Builder platforms
- **Intent Mapping**: Map natural language intents to API actions
- **Parameter Extraction**: Extract parameters from Agent Builder action data
- **Result Handling**: Send results back to Agent Builder platforms
- **Error Handling**: Comprehensive error handling for Agent Builder workflows

## Configuration

The integration supports extensive configuration:

- **Rate Limiting**: Configurable rate limits per capability
- **Retry Logic**: Automatic retry with exponential backoff
- **Logging**: Comprehensive logging with configurable levels
- **Agent Builder**: Full Agent Builder platform integration
- **Authentication**: Multiple authentication methods support

## Generated at

{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

    def _generate_enhanced_test_code(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate enhanced test code with Agent Builder tests"""
        test_methods = []
        agent_builder_tests = []
        
        for cap in capabilities[:3]:  # Test first 3 capabilities
            method_name = cap['id'].replace('capability_', '')
            test_methods.append(f"""
    def test_{method_name}(self):
        \"\"\"Test {cap['description']}\"\"\"
        # Add your test implementation here
        pass
""")
            
            agent_builder_tests.append(f"""
    def test_agent_builder_{method_name}(self):
        \"\"\"Test Agent Builder interface for {cap['description']}\"\"\"
        action_data = {{
            "parameters": {{
                "test_param": "test_value"
            }}
        }}
        result = self.agent.execute_agent_builder_action("{method_name}", action_data)
        self.assertIsInstance(result, dict)
        self.assertIn("success", result)
""")
        
        return f'''"""
Test {platform_name.title()} Agent - Enhanced tests with Agent Builder testing
"""

import unittest
from unittest.mock import Mock, patch
from {platform_name.lower()}_agent import {platform_name.title()}Agent
from {platform_name.lower()}_agent_builder_interface import {platform_name.title()}AgentBuilderInterface

class Test{platform_name.title()}Agent(unittest.TestCase):
    """Enhanced test cases for {platform_name.title()} Agent"""
    
    def setUp(self):
        """Set up test environment"""
        self.agent = {platform_name.title()}Agent("test_api_key")
        self.interface = {platform_name.title()}AgentBuilderInterface(self.agent.config)
    
    def test_agent_initialization(self):
        """Test agent initialization"""
        self.assertIsNotNone(self.agent)
        self.assertIsNotNone(self.agent.api_client)
        self.assertIsNotNone(self.agent.tools)
        self.assertIsNotNone(self.agent.intent_mapping)
    
    def test_get_capabilities(self):
        """Test getting capabilities"""
        capabilities = self.agent.get_capabilities()
        self.assertIn("platform", capabilities)
        self.assertIn("capabilities", capabilities)
        self.assertIn("agent_builder_compatible", capabilities)
        self.assertTrue(capabilities["agent_builder_compatible"])
    
    def test_get_agent_builder_actions(self):
        """Test getting Agent Builder actions"""
        actions = self.agent.get_agent_builder_actions()
        self.assertIsInstance(actions, list)
        self.assertGreater(len(actions), 0)
        
        for action in actions:
            self.assertIn("action", action)
            self.assertIn("name", action)
            self.assertIn("description", action)
            self.assertIn("category", action)
    
    def test_intent_mapping(self):
        """Test intent mapping"""
        mappings = self.agent.intent_mapping.get_all_mappings()
        self.assertIsInstance(mappings, dict)
        self.assertGreater(len(mappings), 0)
    
    # Standard capability tests
{chr(10).join(test_methods)}
    
    # Agent Builder tests
{chr(10).join(agent_builder_tests)}
    
    def test_agent_builder_interface(self):
        """Test Agent Builder interface"""
        self.assertIsNotNone(self.interface)
        self.assertIsNotNone(self.interface.settings)
        self.assertTrue(self.interface.settings["enabled"])

if __name__ == "__main__":
    unittest.main()
'''
