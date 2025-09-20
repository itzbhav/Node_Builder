#!/usr/bin/env python3
"""
Node Agent Builder Generator
Connects the template code generator to generate node-based integration code
"""

import os
import json
from typing import Dict, List, Any, Optional
from datetime import datetime

class NodeAgentBuilderGenerator:
    """Generates node-based integration code for Agent Builder compatibility"""
    
    def __init__(self):
        self.output_dir = "generated_agents"
        os.makedirs(self.output_dir, exist_ok=True)
        
    def generate_node_integration(self, platform_name: str, selected_capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate complete node-based integration for the platform
        
        Args:
            platform_name: Name of the platform (e.g., 'Slack', 'GitHub')
            selected_capabilities: List of selected capability objects with endpoint info
            
        Returns:
            Dictionary with success status and generated files
        """
        try:
            print(f"🚀 Generating Node-based integration for {platform_name}...")
            print(f"📊 Processing {len(selected_capabilities)} capabilities...")
            
            # Use Master Claude Generator (the ONE generator)
            from .master_claude_generator import MasterClaudeGenerator
            master_gen = MasterClaudeGenerator()
            
            # Get documentation URL for the platform
            documentation_url = self._get_documentation_url(platform_name)
            
            result = master_gen.generate_integration(platform_name, documentation_url, selected_capabilities)
            
            if result['success']:
                # Save files to output directory
                output_path = os.path.join(self.output_dir, platform_name.lower())
                os.makedirs(output_path, exist_ok=True)
                
                for filename, content in result['files'].items():
                    file_path = os.path.join(output_path, filename)
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(content)
                    print(f"  ✅ Generated: {filename}")
                
                # Add output path to result
                result['output_path'] = output_path
                return result
            else:
                return result
                
        except Exception as e:
            print(f"❌ Error generating node integration: {str(e)}")
            import traceback
            traceback.print_exc()
            return {
                'success': False,
                'error': str(e),
                'files': {}
            }
    
    def _get_documentation_url(self, platform_name: str) -> str:
        """Get the documentation URL for the platform"""
        docs_urls = {
            'slack': 'https://api.slack.com/methods',
            'github': 'https://docs.github.com/en/rest',
            'notion': 'https://developers.notion.com/reference',
            'discord': 'https://discord.com/developers/docs/reference',
            'twitter': 'https://developer.twitter.com/en/docs/api-reference-index',
            'stripe': 'https://stripe.com/docs/api',
            'gmail': 'https://developers.google.com/gmail/api/reference',
            'calendar': 'https://developers.google.com/calendar/api/v3/reference',
            'drive': 'https://developers.google.com/drive/api/v3/reference',
            'sheets': 'https://developers.google.com/sheets/api/reference/rest'
        }
        
        platform_lower = platform_name.lower()
        return docs_urls.get(platform_lower, f'https://api.{platform_lower}.com/docs')
    
    def validate_capabilities(self, capabilities: List[Dict[str, Any]]) -> bool:
        """Validate that capabilities have required fields"""
        required_fields = ['name', 'method', 'endpoint']
        
        for cap in capabilities:
            for field in required_fields:
                if field not in cap:
                    print(f"⚠️ Capability missing required field '{field}': {cap}")
                    return False
        
        return True
    
    def format_capability_for_node(self, capability: Dict[str, Any]) -> Dict[str, Any]:
        """Format a capability for node-based code generation"""
        return {
            'name': capability.get('name', ''),
            'description': capability.get('description', ''),
            'method': capability.get('method', 'GET').upper(),
            'endpoint': capability.get('endpoint', capability.get('path', '')),
            'path': capability.get('endpoint', capability.get('path', '')),
            'category': capability.get('category', 'general'),
            'parameters': capability.get('parameters', []),
            'auth_required': capability.get('auth_required', True),
            'response_format': capability.get('response_format', 'json')
        }
    
    def generate_test_file(self, platform_name: str, class_name: str) -> str:
        """Generate a test file for the integration"""
        return f'''"""
Test file for {platform_name} Integration Node
"""

import pytest
import asyncio
from {platform_name.lower()}_integration import {class_name}

class Test{class_name}:
    """Test suite for {platform_name} integration"""
    
    def test_node_creation(self):
        """Test that node can be created"""
        node = {class_name}({{}})
        assert node is not None
        
    def test_get_definition(self):
        """Test node definition"""
        node = {class_name}({{}})
        definition = node.get_definition()
        
        assert definition.id == "{platform_name.lower()}_integration"
        assert definition.name == "{platform_name} Integration"
        assert len(definition.inputs) > 0
        assert len(definition.outputs) > 0
    
    @pytest.mark.asyncio
    async def test_execute(self):
        """Test node execution"""
        node = {class_name}({{
            "api_token": "test_token",
            "operation": "test_operation"
        }})
        
        # Create mock context
        context = {{
            "inputs": {{
                "trigger": True
            }}
        }}
        
        # This should not raise an error
        result = await node.execute(context)
        assert result is not None

if __name__ == "__main__":
    pytest.main([__file__])
'''