import os
import json
import asyncio
from typing import Dict, List, Any, Optional
from openai import OpenAI
from services.api_discovery import UltraEffectiveAPIDiscovery
from datetime import datetime
import re

class AISuggestionService:
    """Enhanced AI service with ultra-effective API discovery integration"""
    
    def __init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY", "placeholder")
        self.openai_model = "gpt-4"
        
        if self.openai_api_key and self.openai_api_key != "placeholder":
            self.client = OpenAI(api_key=self.openai_api_key)
        else:
            self.client = None
            
        # Initialize ultra-effective API discovery service
        self.api_discovery = UltraEffectiveAPIDiscovery()

    async def _timeout_wrapper(self, coro, timeout_seconds=5):
        """Wrapper to add timeout to async operations"""
        try:
            return await asyncio.wait_for(coro, timeout=timeout_seconds)
        except asyncio.TimeoutError:
            print(f"Operation timed out after {timeout_seconds} seconds")
            return None

    async def generate_capabilities_for_platform(self, platform_name: str) -> List[Dict[str, Any]]:
        """Generate capabilities for any platform using ultra-effective discovery"""
        print(f"🚀 Generating capabilities for {platform_name}...")
        
        try:
            # STEP 1: ULTRA-EFFECTIVE API DISCOVERY (11 seconds)
            print(f"🔍 Phase 1: Ultra-effective API discovery for {platform_name}")
            discovered_apis = self.api_discovery.discover_platform_apis(platform_name)
            print(f"✅ Discovered {len(discovered_apis)} APIs")
            
            # STEP 2: INTELLIGENT CAPABILITY GENERATION (5 seconds)
            print(f"🎯 Phase 2: Intelligent capability generation")
            capabilities = self._convert_apis_to_capabilities(discovered_apis, platform_name)
            print(f"✅ Generated {len(capabilities)} capabilities")
            
            # STEP 3: AI ENHANCEMENT (3 seconds)
            print(f"🤖 Phase 3: AI enhancement of capabilities")
            enhanced_capabilities = await self._enhance_capabilities_with_ai(capabilities, platform_name)
            print(f"✅ Enhanced {len(enhanced_capabilities)} capabilities")
            
            return enhanced_capabilities
            
        except Exception as e:
            print(f"❌ Error generating capabilities: {str(e)}")
            return self._get_fallback_capabilities(platform_name)

    def _convert_apis_to_capabilities(self, discovered_apis: List[Dict[str, Any]], platform_name: str) -> List[Dict[str, Any]]:
        """Convert discovered APIs to user-friendly capabilities"""
        capabilities = []
        
        for api in discovered_apis:
            capability = {
                "id": self._generate_capability_id(api['path']),
                "name": self._generate_capability_name(api['path'], api['method']),
                "description": api.get('description', f"{api['method']} {api['path']}"),
                "category": api.get('category', 'general'),
                "method": api['method'],
                "endpoint": api['path'],
                "parameters": self._extract_parameters_from_path(api['path']),
                "platform": platform_name,
                "valid": api.get('valid', False),
                "url": api.get('url', ''),
                "status_code": api.get('status_code', None)
            }
            capabilities.append(capability)
        
        return capabilities

    def _generate_capability_id(self, path: str) -> str:
        """Generate unique capability ID from path"""
        clean_path = re.sub(r'[^a-zA-Z0-9_]', '_', path)
        clean_path = re.sub(r'_+', '_', clean_path)
        clean_path = clean_path.strip('_')
        return f"capability_{clean_path}"

    def _generate_capability_name(self, path: str, method: str) -> str:
        """Generate user-friendly capability name"""
        parts = path.split('/')
        meaningful_parts = [part for part in parts if part and part not in ['api', 'v1', 'v2', 'v3']]
        
        if meaningful_parts:
            name = ' '.join(meaningful_parts).replace('_', ' ').replace('-', ' ').title()
            return f"{method} {name}"
        else:
            return f"{method} {path}"

    def _extract_parameters_from_path(self, path: str) -> List[Dict[str, Any]]:
        """Extract parameters from API path"""
        parameters = []
        param_matches = re.findall(r'\{([^}]+)\}', path)
        
        for param in param_matches:
            parameters.append({
                "name": param,
                "type": "string",
                "required": True,
                "in": "path",
                "description": f"Path parameter: {param}"
            })
        
        return parameters

    async def _enhance_capabilities_with_ai(self, capabilities: List[Dict[str, Any]], platform_name: str) -> List[Dict[str, Any]]:
        """Enhance capabilities with AI-generated descriptions and examples"""
        if not self.client:
            return capabilities
        
        enhanced_capabilities = []
        
        for capability in capabilities[:5]:  # Limit to first 5 for speed
            try:
                enhanced = await self._timeout_wrapper(
                    self._enhance_single_capability(capability, platform_name),
                    timeout_seconds=3
                )
                if enhanced:
                    enhanced_capabilities.append(enhanced)
                else:
                    enhanced_capabilities.append(capability)
            except Exception as e:
                print(f"AI enhancement failed for {capability['name']}: {str(e)}")
                enhanced_capabilities.append(capability)
        
        # Add remaining capabilities without AI enhancement
        enhanced_capabilities.extend(capabilities[5:])
        
        return enhanced_capabilities

    async def _enhance_single_capability(self, capability: Dict[str, Any], platform_name: str) -> Dict[str, Any]:
        """Enhance a single capability with AI"""
        prompt = f"""
        Enhance this API capability for {platform_name}:
        
        Name: {capability['name']}
        Description: {capability['description']}
        Method: {capability['method']}
        Endpoint: {capability['endpoint']}
        Category: {capability['category']}
        
        Provide:
        1. A better description (1-2 sentences)
        2. A practical example of when to use this capability
        3. Any important notes about usage
        
        Return as JSON:
        {{
            "enhanced_description": "...",
            "example_usage": "...",
            "notes": "..."
        }}
        """
        
        response = self.client.chat.completions.create(
            model=self.openai_model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200,
            temperature=0.3
        )
        
        try:
            enhancement = json.loads(response.choices[0].message.content)
            capability['enhanced_description'] = enhancement.get('enhanced_description', capability['description'])
            capability['example_usage'] = enhancement.get('example_usage', '')
            capability['notes'] = enhancement.get('notes', '')
        except:
            # If AI enhancement fails, keep original
            pass
        
        return capability

    def _get_fallback_capabilities(self, platform_name: str) -> List[Dict[str, Any]]:
        """Fallback capabilities when AI generation fails"""
        platform_lower = platform_name.lower()
        
        if "slack" in platform_lower:
            return [
                {
                    "id": "capability_send_message",
                    "name": "POST Send Message",
                    "description": "Send a message to a Slack channel",
                    "category": "communication",
                    "method": "POST",
                    "endpoint": "/api/chat.postMessage",
                    "parameters": [
                        {"name": "channel", "type": "string", "required": True, "in": "body"},
                        {"name": "text", "type": "string", "required": True, "in": "body"}
                    ],
                    "platform": platform_name,
                    "valid": True,
                    "url": "https://api.slack.com"
                },
                {
                    "id": "capability_list_channels",
                    "name": "GET List Channels",
                    "description": "List all channels in the workspace",
                    "category": "communication",
                    "method": "GET",
                    "endpoint": "/api/conversations.list",
                    "parameters": [],
                    "platform": platform_name,
                    "valid": True,
                    "url": "https://api.slack.com"
                }
            ]
        else:
            return [
                {
                    "id": "capability_get_users",
                    "name": "GET Users",
                    "description": f"Get users from {platform_name}",
                    "category": "user_management",
                    "method": "GET",
                    "endpoint": "/api/users",
                    "parameters": [],
                    "platform": platform_name,
                    "valid": True,
                    "url": f"https://api.{platform_name.lower()}.com"
                }
            ]

    async def generate_integration_code(self, platform_name: str, selected_capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate integration code for the platform"""
        print(f"🔧 Generating integration code for {platform_name}...")
        
        try:
            # Generate code templates
            code_templates = {
                "agent_py": self._generate_agent_code(platform_name, selected_capabilities),
                "tools_py": self._generate_tools_code(platform_name, selected_capabilities),
                "api_client_py": self._generate_api_client_code(platform_name, selected_capabilities),
                "requirements_txt": self._generate_requirements(platform_name),
                "readme_md": self._generate_readme(platform_name, selected_capabilities),
                "test_agent_py": self._generate_test_code(platform_name, selected_capabilities)
            }
            
            return {
                "platform": platform_name,
                "capabilities": selected_capabilities,
                "code_templates": code_templates,
                "generated_at": datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"❌ Error generating integration code: {str(e)}")
            return {"error": str(e)}

    def _generate_agent_code(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate agent.py code"""
        capability_methods = []
        for cap in capabilities:
            method_name = cap['id'].replace('capability_', '')
            capability_methods.append(f"""
    def {method_name}(self, **kwargs):
        \"\"\"{cap['description']}\"\"\"
        return self.api_client.{method_name}(**kwargs)
""")
        
        return f'''"""
{platform_name.title()} Agent - Auto-generated integration
"""

import os
from typing import Dict, Any, Optional
from .api_client import {platform_name.title()}APIClient
from .tools import {platform_name.title()}Tools

class {platform_name.title()}Agent:
    """Agent for {platform_name} platform integration"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("{platform_name.upper()}_API_KEY")
        self.api_client = {platform_name.title()}APIClient(self.api_key)
        self.tools = {platform_name.title()}Tools(self.api_client)
        
        if not self.api_key:
            raise ValueError(f"{platform_name.title()} API key is required")
    
    def get_capabilities(self) -> Dict[str, Any]:
        """Get available capabilities"""
        return {{
            "platform": "{platform_name}",
            "capabilities": {len(capabilities)},
            "methods": [cap['name'] for cap in capabilities]
        }}
    
    # Capability methods
{chr(10).join(capability_methods)}
    
    def execute_action(self, action: str, **kwargs) -> Dict[str, Any]:
        """Execute an action on {platform_name}"""
        if hasattr(self, action):
            return getattr(self, action)(**kwargs)
        else:
            raise ValueError(f"Unknown action: {{action}}")
'''

    def _generate_tools_code(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate tools.py code"""
        tool_classes = []
        for cap in capabilities:
            tool_name = cap['id'].replace('capability_', '')
            tool_classes.append(f'''
class {tool_name.title()}Tool:
    """Tool for {cap['description']}"""
    
    def __init__(self, api_client):
        self.api_client = api_client
    
    def execute(self, **kwargs):
        """Execute the {cap['name']} action"""
        return self.api_client.{tool_name}(**kwargs)
''')
        
        return f'''"""
{platform_name.title()} Tools - Auto-generated tools
"""

from typing import Dict, Any

{chr(10).join(tool_classes)}

class {platform_name.title()}Tools:
    """Tools for {platform_name} platform"""
    
    def __init__(self, api_client):
        self.api_client = api_client
        # Initialize tool instances
        {chr(10).join([f"        self.{cap['id'].replace('capability_', '')} = {cap['id'].replace('capability_', '').title()}Tool(api_client)" for cap in capabilities])}
'''

    def _generate_api_client_code(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate api_client.py code"""
        client_methods = []
        for cap in capabilities:
            method_name = cap['id'].replace('capability_', '')
            client_methods.append(f"""
    def {method_name}(self, **kwargs):
        \"\"\"{cap['description']}\"\"\"
        endpoint = "{cap['endpoint']}"
        method = "{cap['method']}"
        return self._make_request(method, endpoint, **kwargs)
""")
        
        return f'''"""
{platform_name.title()} API Client - Auto-generated client
"""

import requests
from typing import Dict, Any, Optional

class {platform_name.title()}APIClient:
    """API client for {platform_name} platform"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "{capabilities[0]['url'] if capabilities else 'https://api.' + platform_name.lower() + '.com'}"
        self.session = requests.Session()
        self.session.headers.update({{
            "Authorization": f"Bearer {{self.api_key}}",
            "Content-Type": "application/json"
        }})
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Make API request"""
        url = f"{{self.base_url}}{{endpoint}}"
        
        try:
            response = self.session.request(method, url, **kwargs)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {{"error": str(e)}}
    
    # API methods
{chr(10).join(client_methods)}
'''

    def _generate_requirements(self, platform_name: str) -> str:
        """Generate requirements.txt"""
        return f"""requests>=2.28.0
python-dotenv>=0.19.0
# {platform_name.title()} integration requirements
"""

    def _generate_readme(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate README.md"""
        capability_list = chr(10).join([f"- {cap['name']}: {cap['description']}" for cap in capabilities])
        
        return f"""# {platform_name.title()} Integration

Auto-generated integration for {platform_name} platform.

## Setup

1. Install requirements:
```bash
pip install -r requirements.txt
```

2. Set API key:
```bash
export {platform_name.upper()}_API_KEY="your_api_key_here"
```

## Usage

```python
from {platform_name.lower()}_agent import {platform_name.title()}Agent

# Initialize agent
agent = {platform_name.title()}Agent()

# Use capabilities
{chr(10).join([f"# {cap['description']}" for cap in capabilities[:3]])}
```

## Available Capabilities

{capability_list}

## Generated at

{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

    def _generate_test_code(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate test_agent.py code"""
        test_methods = []
        for cap in capabilities[:3]:  # Test first 3 capabilities
            method_name = cap['id'].replace('capability_', '')
            test_methods.append(f"""
    def test_{method_name}(self):
        \"\"\"Test {cap['description']}\"\"\"
        # Add your test implementation here
        pass
""")
        
        return f'''"""
Test {platform_name.title()} Agent - Auto-generated tests
"""

import unittest
from unittest.mock import Mock, patch
from {platform_name.lower()}_agent import {platform_name.title()}Agent

class Test{platform_name.title()}Agent(unittest.TestCase):
    """Test cases for {platform_name.title()} Agent"""
    
    def setUp(self):
        """Set up test environment"""
        self.agent = {platform_name.title()}Agent("test_api_key")
    
    def test_agent_initialization(self):
        """Test agent initialization"""
        self.assertIsNotNone(self.agent)
        self.assertIsNotNone(self.agent.api_client)
    
    def test_get_capabilities(self):
        """Test getting capabilities"""
        capabilities = self.agent.get_capabilities()
        self.assertIn("platform", capabilities)
        self.assertIn("capabilities", capabilities)
    
{chr(10).join(test_methods)}

if __name__ == "__main__":
    unittest.main()
''' 