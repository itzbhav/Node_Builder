#!/usr/bin/env python3
"""
Direct Claude-Based Generator
============================
This generator uses Claude's intelligence to extract real API endpoints and generate integration code.
Works exactly like Claude web - analyzes documentation and produces perfect code directly.
"""

import os
import json
from typing import Dict, List, Any, Optional
from datetime import datetime
from .claude_api_extractor import ClaudeAPIExtractor


class DirectClaudeGenerator:
    """
    Direct Claude-based code generation that mimics web Claude behavior
    """
    
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        self.client = None
        if self.api_key:
            import anthropic
            self.client = anthropic.Anthropic(api_key=self.api_key)
        
        # Initialize the Claude API extractor
        self.api_extractor = ClaudeAPIExtractor()
        
    def is_available(self) -> bool:
        """Check if Claude API is available"""
        return self.client is not None
    
    def generate_integration(self, platform_name: str, documentation_url: str, selected_capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate integration code using direct Claude analysis
        """
        if not self.is_available():
            return self._fallback_generation(platform_name, selected_capabilities)
        
        try:
            print(f"🤖 Using Claude direct analysis for {platform_name}...")
            
            # Step 1: Use Claude to extract REAL API endpoints
            extraction_result = self.api_extractor.extract_api_endpoints(platform_name, documentation_url)
            
            if extraction_result.get('success') and extraction_result.get('endpoints'):
                real_endpoints = extraction_result['endpoints']
                base_url = extraction_result.get('base_url', '')
                print(f"✅ Claude extracted {len(real_endpoints)} real API endpoints")
                
                # Show first few endpoints for verification
                for ep in real_endpoints[:5]:
                    print(f"   - {ep['method']} {ep['path']}: {ep['description']}")
            else:
                # Fallback to selected capabilities if extraction failed
                print(f"⚠️ Using provided capabilities instead")
                real_endpoints = selected_capabilities
                base_url = f"https://api.{platform_name.lower()}.com"
            
            # Step 2: Create the code generation prompt with real endpoints
            prompt = self._create_generation_prompt(platform_name, real_endpoints, base_url)
            
            # Step 3: Generate code using Claude
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=4000,
                messages=[{"role": "user", "content": prompt}]
            )
            
            generated_code = response.content[0].text
            
            # Package the response
            return {
                'success': True,
                'platform': platform_name,
                'class_name': f"{platform_name.title()}IntegrationNode",
                'total_capabilities': len(real_endpoints),
                'files': {
                    f'{platform_name.lower()}_integration.py': generated_code,
                    'requirements.txt': self._generate_requirements(),
                    'README.md': self._generate_readme(platform_name),
                    'test_integration.py': self._generate_test_code(platform_name),
                    'config.example.json': self._generate_config_example(platform_name)
                },
                'generated_at': datetime.now().isoformat(),
                'generation_method': 'claude_extracted',
                'endpoints_extracted': len(real_endpoints),
                'message': f'Successfully generated {platform_name} integration with {len(real_endpoints)} real API endpoints'
            }
            
        except Exception as e:
            print(f"❌ Claude generation failed: {e}")
            return self._fallback_generation(platform_name, selected_capabilities)
    
    def _create_generation_prompt(self, platform_name: str, endpoints: List[Dict[str, Any]], base_url: str) -> str:
        """
        Create prompt for Claude to generate integration code with real endpoints
        """
        # Format endpoints for the prompt
        endpoints_info = []
        for ep in endpoints[:30]:  # Limit to 30 most important endpoints
            endpoints_info.append(f"- {ep['method']} {ep.get('path', ep.get('endpoint', ''))}: {ep.get('description', '')}")
        
        endpoints_text = "\n".join(endpoints_info)
        
        prompt = f"""Generate a complete {platform_name} integration node for an agent builder platform.

Base API URL: {base_url or f"https://api.{platform_name.lower()}.com"}

REAL API Endpoints to implement:
{endpoints_text}

Create a Python class that:
1. Inherits from BaseNode
2. Has an OPERATIONS dictionary mapping clean operation names to the actual API endpoints
3. Implements all the endpoints listed above
4. Uses proper authentication (API key/token)
5. Handles errors gracefully
6. Returns structured responses

The class should follow this structure:
```python
from typing import Dict, Any, List, Optional
import json
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class {platform_name.title()}IntegrationNode(BaseNode):
    BASE_URL = "{base_url}"
    
    OPERATIONS = {{
        "operation_name": "/api/endpoint",
        # ... map all endpoints
    }}
    
    def get_definition(self) -> NodeDefinition:
        # Return node definition with inputs, outputs, config
        pass
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        # Execute the selected operation
        pass
```

Generate ONLY the complete Python code for the integration class. Include all necessary imports and methods."""
        
        return prompt
    
    def _fallback_generation(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Fallback generation when Claude is not available
        """
        # Generate basic template-based code
        code = self._generate_template_code(platform_name, capabilities)
        
        return {
            'success': True,
            'platform': platform_name,
            'class_name': f"{platform_name.title()}IntegrationNode",
            'total_capabilities': len(capabilities),
            'files': {
                f'{platform_name.lower()}_integration.py': code,
                'requirements.txt': self._generate_requirements(),
                'README.md': self._generate_readme(platform_name),
                'test_integration.py': self._generate_test_code(platform_name),
                'config.example.json': self._generate_config_example(platform_name)
            },
            'generated_at': datetime.now().isoformat(),
            'generation_method': 'template_fallback',
            'message': f'Generated {platform_name} integration using template (Claude not available)'
        }
    
    def _generate_template_code(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate template-based code as fallback"""
        
        # Create operations mapping
        operations = {}
        for i, cap in enumerate(capabilities[:20]):
            if isinstance(cap, dict):
                op_name = cap.get('name', f'operation_{i}')
                endpoint = cap.get('endpoint', cap.get('path', f'/api/operation_{i}'))
                operations[op_name] = endpoint
        
        operations_str = json.dumps(operations, indent=8)
        
        return f"""from typing import Dict, Any, List, Optional
import json
import requests
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig


class {platform_name.title()}IntegrationNode(BaseNode):
    \"\"\"Integration node for {platform_name} API\"\"\"
    
    BASE_URL = "https://api.{platform_name.lower()}.com"
    
    OPERATIONS = {operations_str}
    
    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="{platform_name.lower()}_integration",
            name="{platform_name} Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with {platform_name} API",
            icon="🔌",
            inputs=[
                NodePort(
                    id="trigger",
                    name="Trigger",
                    type="any",
                    required=True,
                    description="Trigger the operation"
                )
            ],
            outputs=[
                NodePort(
                    id="result",
                    name="Result",
                    type="object",
                    description="API response"
                )
            ],
            config=NodeConfig(
                schema={{
                    "type": "object",
                    "properties": {{
                        "api_key": {{
                            "type": "string",
                            "title": "API Key",
                            "format": "password"
                        }},
                        "operation": {{
                            "type": "string",
                            "enum": list(self.OPERATIONS.keys()),
                            "title": "Operation"
                        }}
                    }}
                }}
            )
        )
    
    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        config = self.config
        operation = config.get('operation')
        api_key = config.get('api_key')
        
        if not operation or operation not in self.OPERATIONS:
            return {{"error": "Invalid operation"}}
        
        endpoint = self.OPERATIONS[operation]
        url = f"{{self.BASE_URL}}{{endpoint}}"
        
        headers = {{
            "Authorization": f"Bearer {{api_key}}",
            "Content-Type": "application/json"
        }}
        
        try:
            response = requests.post(url, headers=headers, json=input_data.get('data', {{}}))
            response.raise_for_status()
            return {{"result": response.json()}}
        except Exception as e:
            return {{"error": str(e)}}
"""
    
    def _generate_requirements(self) -> str:
        """Generate requirements.txt content"""
        return """requests>=2.28.0
aiohttp>=3.8.0
python-dotenv>=0.19.0
pydantic>=1.9.0
"""
    
    def _generate_readme(self, platform_name: str) -> str:
        """Generate README.md content"""
        return f"""# {platform_name} Integration

This integration provides access to the {platform_name} API.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure your API credentials in `config.json`

3. Run the integration:
   ```python
   from {platform_name.lower()}_integration import {platform_name.title()}IntegrationNode
   
   node = {platform_name.title()}IntegrationNode()
   result = await node.execute({{"data": {{}}}})
   ```

## Available Operations

Check the OPERATIONS dictionary in the integration code for all available endpoints.

## Authentication

This integration uses API key authentication. Set your API key in the configuration.
"""
    
    def _generate_test_code(self, platform_name: str) -> str:
        """Generate test code"""
        return f"""import pytest
import asyncio
from {platform_name.lower()}_integration import {platform_name.title()}IntegrationNode


@pytest.fixture
def integration_node():
    return {platform_name.title()}IntegrationNode()


@pytest.mark.asyncio
async def test_integration_initialization(integration_node):
    assert integration_node is not None
    assert len(integration_node.OPERATIONS) > 0


@pytest.mark.asyncio
async def test_get_definition(integration_node):
    definition = integration_node.get_definition()
    assert definition.id == "{platform_name.lower()}_integration"
    assert definition.name == "{platform_name} Integration"


if __name__ == "__main__":
    # Run basic test
    node = {platform_name.title()}IntegrationNode()
    print(f"Initialized {{node.__class__.__name__}} with {{len(node.OPERATIONS)}} operations")
    print("Operations:", list(node.OPERATIONS.keys()))
"""
    
    def _generate_config_example(self, platform_name: str) -> str:
        """Generate example configuration"""
        return json.dumps({
            "api_key": f"your_{platform_name.lower()}_api_key_here",
            "environment": "production",
            "timeout": 30,
            "retry_attempts": 3
        }, indent=2)