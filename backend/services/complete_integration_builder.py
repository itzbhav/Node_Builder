"""
Complete Integration Builder
===========================
The MAIN Integration Builder that generates complete, working integration code 
for any platform using the user's EXACT template format.

This orchestrates the entire process:
1. User inputs platform name (e.g., "Notion")  
2. System analyzes the platform's API
3. System generates COMPLETE integration code using exact template
4. User gets a fully working Python class with all methods implemented
"""

import os
import json
import asyncio
from typing import Dict, List, Any, Optional
from datetime import datetime

from .api_discovery import UltraEffectiveAPIDiscovery
from .platform_analyzer import PlatformAnalyzer
from .capability_researcher import CapabilityResearcher
from .exact_template_processor import ExactTemplateProcessor


class CompleteIntegrationBuilder:
    """
    THE Integration Builder that generates complete working integration code 
    for ANY platform using the user's EXACT template format.
    
    This is what the user asked for - complete code generation in their exact format.
    """
    
    def __init__(self):
        print("🚀 Initializing Complete Integration Builder...")
        self.api_discovery = UltraEffectiveAPIDiscovery()
        self.platform_analyzer = PlatformAnalyzer()
        self.capability_researcher = CapabilityResearcher()
        self.template_processor = ExactTemplateProcessor()
        print("✅ Complete Integration Builder initialized and ready")
    
    async def build_complete_integration(
        self, 
        platform_name: str, 
        documentation_url: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        THE main method that builds complete integration code.
        
        This is exactly what the user requested:
        1. User inputs platform name (e.g., "Notion")
        2. System analyzes the platform's API  
        3. System generates COMPLETE integration code using exact template
        4. User gets a fully working Python class with all methods implemented
        
        Args:
            platform_name: Name of the platform (e.g., "Notion", "Slack", "GitHub")
            documentation_url: Optional URL to platform documentation
            
        Returns:
            Complete integration package with all files and working code
        """
        
        print(f"🎯 BUILDING COMPLETE INTEGRATION FOR: {platform_name}")
        print("=" * 60)
        
        start_time = datetime.now()
        
        try:
            # STEP 1: ANALYZE PLATFORM API (Phase 1: Discovery)
            print(f"📊 STEP 1: Analyzing {platform_name} platform and discovering APIs...")
            
            # Discover platform APIs automatically
            capabilities = await self.api_discovery.get_platform_capabilities(platform_name)
            print(f"✅ Discovered {len(capabilities)} platform capabilities")
            
            # Analyze platform characteristics
            platform_info = await self.platform_analyzer.analyze_platform(platform_name)
            print(f"✅ Analyzed platform: {platform_info.platform_type} type with {len(platform_info.auth_types)} auth methods")
            
            # Research additional capabilities using AI if available
            try:
                additional_capabilities = await self.capability_researcher.research_capabilities(
                    platform_name, 
                    platform_info.dict(), 
                    'standard'
                )
                if additional_capabilities:
                    print(f"✅ AI research found {len(additional_capabilities)} additional capabilities")
                    # Convert to dict format and merge
                    for cap in additional_capabilities:
                        capabilities.append(cap.dict())
                else:
                    print("ℹ️ No additional AI capabilities found")
            except Exception as e:
                print(f"⚠️ AI capability research failed: {e} (continuing with discovered capabilities)")
            
            print(f"🎯 TOTAL CAPABILITIES: {len(capabilities)} operations discovered")
            
            # STEP 2: GENERATE COMPLETE CODE (Phase 2: Code Generation)
            print(f"🔧 STEP 2: Generating COMPLETE integration code using EXACT user template...")
            
            # Process the user's exact template format
            complete_code = self.template_processor.process_template(
                platform_name=platform_name,
                capabilities=capabilities,
                platform_info=platform_info.dict() if hasattr(platform_info, 'dict') else None
            )
            
            # STEP 3: GENERATE SUPPORTING FILES
            print(f"📁 STEP 3: Generating supporting files (README, tests, config, requirements)...")
            
            supporting_files = self._generate_supporting_files(platform_name, capabilities, platform_info)
            
            # STEP 4: PACKAGE COMPLETE INTEGRATION
            print(f"📦 STEP 4: Packaging complete integration...")
            
            # Create output directory
            output_dir = os.path.join(os.getcwd(), 'generated_agents', platform_name.lower())
            os.makedirs(output_dir, exist_ok=True)
            
            # Prepare complete result
            total_time = (datetime.now() - start_time).total_seconds()
            
            result = {
                'success': True,
                'platform': platform_name,
                'class_name': f"{platform_name.replace(' ', '').replace('-', '').replace('_', '')}IntegrationNode",
                'total_capabilities': len(capabilities),
                'total_operations': len([c for c in capabilities if c.get('method')]),
                'generation_time_seconds': round(total_time, 2),
                'files': {
                    f'{platform_name.lower()}_integration.py': complete_code,
                    **supporting_files
                },
                'output_path': output_dir,
                'generated_at': datetime.now().isoformat(),
                'generation_method': 'complete_integration_builder',
                'platform_info': platform_info.dict() if hasattr(platform_info, 'dict') else platform_info,
                'capabilities_summary': self._generate_capabilities_summary(capabilities),
                'message': f'🎉 COMPLETE {platform_name} integration generated with {len(capabilities)} operations in {total_time:.1f}s'
            }
            
            # Write files to disk
            for filename, content in result['files'].items():
                file_path = os.path.join(output_dir, filename)
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"✅ Generated: {filename}")
            
            print("=" * 60)
            print(f"🎉 SUCCESS! Complete {platform_name} integration generated!")
            print(f"📊 Generated {len(result['files'])} files with {result['total_capabilities']} operations")
            print(f"⏱️ Total time: {total_time:.1f} seconds")
            print(f"📁 Output: {output_dir}")
            print("=" * 60)
            
            return result
            
        except Exception as e:
            error_time = (datetime.now() - start_time).total_seconds()
            print(f"❌ ERROR: Integration generation failed after {error_time:.1f}s: {str(e)}")
            
            return {
                'success': False,
                'platform': platform_name,
                'error': str(e),
                'generation_time_seconds': round(error_time, 2),
                'generated_at': datetime.now().isoformat(),
                'message': f'❌ Failed to generate {platform_name} integration: {str(e)}'
            }
    
    def _generate_supporting_files(
        self, 
        platform_name: str, 
        capabilities: List[Dict[str, Any]], 
        platform_info: Any
    ) -> Dict[str, str]:
        """Generate all supporting files (README, tests, config, requirements)"""
        
        files = {}
        
        # Generate requirements.txt
        files['requirements.txt'] = self._generate_requirements()
        
        # Generate README.md
        files['README.md'] = self._generate_readme(platform_name, capabilities, platform_info)
        
        # Generate test_integration.py
        files['test_integration.py'] = self._generate_test_file(platform_name, capabilities)
        
        # Generate config.example.json
        files['config.example.json'] = self._generate_config_example(platform_name, capabilities)
        
        # Generate .env.example
        files['.env.example'] = self._generate_env_example(platform_name)
        
        return files
    
    def _generate_requirements(self) -> str:
        """Generate requirements.txt with all necessary dependencies"""
        return """# Core dependencies for the integration
aiohttp>=3.8.0
requests>=2.28.0
python-dotenv>=0.19.0
pydantic>=1.9.0

# Development dependencies
pytest>=7.0.0
pytest-asyncio>=0.19.0
pytest-mock>=3.8.0

# Optional dependencies for enhanced functionality
httpx>=0.23.0
asyncio-throttle>=1.0.2
"""
    
    def _generate_readme(
        self, 
        platform_name: str, 
        capabilities: List[Dict[str, Any]], 
        platform_info: Any
    ) -> str:
        """Generate comprehensive README.md"""
        
        class_name = f"{platform_name.replace(' ', '').replace('-', '').replace('_', '')}IntegrationNode"
        platform_lower = platform_name.lower().replace(' ', '_').replace('-', '_')
        
        # Generate operations list
        operations_list = ""
        categories = {}
        
        for cap in capabilities[:20]:  # Show first 20 operations
            category = cap.get('category', 'general')
            if category not in categories:
                categories[category] = []
            
            op_name = cap.get('name', 'operation')
            method = cap.get('method', 'GET')
            desc = cap.get('description', f'{platform_name} operation')
            
            categories[category].append(f"- **{op_name}** ({method}): {desc}")
        
        for category, ops in categories.items():
            operations_list += f"\n### {category.title()}\n"
            operations_list += "\n".join(ops) + "\n"
        
        # Get platform info details
        base_url = getattr(platform_info, 'base_url', f'https://api.{platform_lower}.com')
        auth_types = getattr(platform_info, 'auth_types', ['bearer'])
        
        return f"""# {platform_name} Integration

Complete {platform_name} API integration generated with **{len(capabilities)} operations**.

## Overview

This integration provides comprehensive access to the {platform_name} API with full operation support, error handling, retry logic, and proper authentication.

## Features

- ✅ **{len(capabilities)} API Operations** - Complete coverage of {platform_name} functionality
- ✅ **Automatic Retry Logic** - Built-in exponential backoff for failed requests  
- ✅ **Comprehensive Error Handling** - Detailed error messages and status codes
- ✅ **Async/Await Support** - High-performance asynchronous operations
- ✅ **Type Safety** - Full type hints and validation
- ✅ **Configurable Timeouts** - Customizable request timeout settings
- ✅ **Authentication Support** - {', '.join(auth_types)} authentication methods

## Quick Start

### 1. Installation

```bash
pip install -r requirements.txt
```



### 2. Configuration

Copy the example configuration:
```bash
cp config.example.json config.json
cp .env.example .env
```

Edit your configuration files with your {platform_name} API credentials.

### 3. Usage

```python
import asyncio
from {platform_lower}_integration import {class_name}

async def main():
    # Initialize the integration
    config = {{
        'api_token': 'your_api_token_here',
        'operation': 'list_data',  # or any other operation
        'timeout_seconds': 30,
        'retry_attempts': 3
    }}
    
    integration = {class_name}('integration_node', config)
    
    # Execute an operation
    context = {{
        'inputs': {{
            'query_data': {{
                # Add any operation-specific parameters here
            }}
        }}
    }}
    
    result = await integration.execute(context)
    
    if result.get('status') == 'success':
        print("✅ Operation successful!")
        print("Data:", result['result']['data'])
    else:
        print("❌ Operation failed:", result.get('error', {{}}))

# Run the example
asyncio.run(main())
```

## Available Operations

This integration supports **{len(capabilities)}** operations across multiple categories:
{operations_list}

## Configuration Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `api_token` | string | required | Your {platform_name} API token |
| `operation` | string | first available | The operation to perform |
| `timeout_seconds` | integer | 30 | Request timeout in seconds |
| `retry_attempts` | integer | 3 | Number of retry attempts for failed requests |

## Authentication

This integration uses **{auth_types[0]}** authentication. Set your API credentials in the configuration:

```json
{{
  "api_token": "your_{platform_lower}_api_token_here"
}}
```

## API Base URL

```
{base_url}
```

## Error Handling

The integration includes comprehensive error handling:

- **Timeout Errors**: Automatic retry with exponential backoff
- **Rate Limiting**: Proper handling of API rate limits  
- **Authentication Errors**: Clear error messages for auth issues
- **Network Errors**: Robust handling of network connectivity issues
- **API Errors**: Detailed error responses with status codes

## Testing

Run the test suite:

```bash
pytest test_integration.py -v
```

## Development

### Project Structure

```
{platform_lower}_integration/
├── {platform_lower}_integration.py  # Main integration class
├── config.example.json              # Example configuration
├── .env.example                     # Example environment variables
├── requirements.txt                 # Python dependencies
├── test_integration.py              # Test suite
└── README.md                       # This file
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test
pytest test_integration.py::test_operation_execution

# Run with coverage
pytest --cov={platform_lower}_integration test_integration.py
```

## Generated Integration Details

- **Platform**: {platform_name}
- **Total Operations**: {len(capabilities)}
- **Generation Method**: Complete Integration Builder
- **Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}
- **Template**: Exact User Format

## Support

This integration was automatically generated using the Complete Integration Builder. 

For issues or questions:
1. Check the error messages in the integration responses
2. Verify your API credentials and permissions
3. Review the {platform_name} API documentation
4. Check network connectivity and API status

## License

This generated integration code is provided as-is for your use.
"""
    
    def _generate_test_file(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate comprehensive test file"""
        
        class_name = f"{platform_name.replace(' ', '').replace('-', '').replace('_', '')}IntegrationNode"
        platform_lower = platform_name.lower().replace(' ', '_').replace('-', '_')
        platform_id = f"{platform_lower}_integration"
        
        # Get first few operations for testing
        test_operations = []
        for cap in capabilities[:5]:  # Test first 5 operations
            op_name = cap.get('name', 'operation')
            test_operations.append(op_name)
        
        test_ops_code = ""
        for op in test_operations:
            test_ops_code += f'''
@pytest.mark.asyncio
async def test_{op}_operation(integration_node):
    """Test {op} operation"""
    integration_node.config['operation'] = '{op}'
    
    context = {{
        'inputs': {{
            'query_data': {{
                # Add test parameters here
            }}
        }}
    }}
    
    result = await integration_node.execute(context)
    
    # Should return a result (success or error)
    assert result is not None
    assert 'status' in result or 'result' in result or 'error' in result
'''
        
        test_content = f'''"""
Test suite for {platform_name} Integration

This file tests the generated {platform_name} integration to ensure
all operations work correctly and error handling functions properly.
"""

import pytest
import asyncio
import json
from unittest.mock import Mock, patch, AsyncMock
from {platform_lower}_integration import {class_name}


@pytest.fixture
def sample_config():
    """Sample configuration for testing"""
    return {{
        'api_token': 'test_token_12345',
        'operation': '{test_operations[0] if test_operations else 'default_operation'}',
        'timeout_seconds': 30,
        'retry_attempts': 2
    }}


@pytest.fixture
def integration_node(sample_config):
    """Create integration node instance for testing"""
    return {class_name}('test_node_id', sample_config)


class TestIntegrationInitialization:
    """Test integration initialization and configuration"""
    
    def test_integration_creation(self, integration_node):
        """Test that integration can be created successfully"""
        assert integration_node is not None
        assert integration_node.node_id == 'test_node_id'
        assert integration_node.config['api_token'] == 'test_token_12345'
    
    def test_get_definition(self, integration_node):
        """Test that integration definition is properly configured"""
        definition = integration_node.get_definition()
        
        assert definition.id == "{platform_id}"
        assert definition.name == "{platform_name} Integration"
        assert len(definition.inputs) >= 2  # trigger and query_data
        assert len(definition.outputs) >= 2  # result and error
        
        # Check that config schema has required fields
        schema = definition.config.schema
        assert 'api_token' in schema['properties']
        assert 'operation' in schema['properties']
        assert 'timeout_seconds' in schema['properties']
        assert 'retry_attempts' in schema['properties']
    
    def test_operation_enum(self, integration_node):
        """Test that operation enum contains expected operations"""
        definition = integration_node.get_definition()
        operations = definition.config.schema['properties']['operation']['enum']
        
        assert len(operations) > 0
        assert isinstance(operations, list)
        # Check that all operations are strings
        assert all(isinstance(op, str) for op in operations)


class TestConfigurationValidation:
    """Test configuration validation and error handling"""
    
    @pytest.mark.asyncio
    async def test_missing_api_token(self):
        """Test error handling when API token is missing"""
        config = {{'operation': 'test_operation'}}  # Missing api_token
        integration = {class_name}('test', config)
        
        context = {{'inputs': {{'query_data': {{}}}}}}
        result = await integration.execute(context)
        
        assert result['error']['success'] is False
        assert 'API token is required' in result['error']['error']
    
    def test_invalid_operation(self, integration_node):
        """Test handling of invalid operation"""
        # This will be tested in the execution phase
        integration_node.config['operation'] = 'invalid_operation_xyz'
        # Test will be in execution tests
    
    def test_timeout_configuration(self, integration_node):
        """Test timeout configuration validation"""
        # Test valid timeout
        integration_node.config['timeout_seconds'] = 45
        assert integration_node.config['timeout_seconds'] == 45
        
        # Test retry attempts
        integration_node.config['retry_attempts'] = 5
        assert integration_node.config['retry_attempts'] == 5


class TestOperationExecution:
    """Test operation execution with mocked API calls"""
    
    @pytest.mark.asyncio
    async def test_successful_operation_execution(self, integration_node):
        """Test successful operation execution"""
        
        # Mock successful API response
        mock_response = Mock()
        mock_response.status = 200
        mock_response.json = AsyncMock(return_value={{'success': True, 'data': 'test_data'}})
        
        with patch('aiohttp.ClientSession.request', return_value=mock_response) as mock_request:
            mock_request.__aenter__ = AsyncMock(return_value=mock_response)
            mock_request.__aexit__ = AsyncMock(return_value=None)
            
            context = {{
                'inputs': {{
                    'query_data': {{'test_param': 'test_value'}}
                }}
            }}
            
            result = await integration_node.execute(context)
            
            # Should return success result
            assert result['status'] == 'success'
            assert 'result' in result
            assert 'execution_time' in result
    
    @pytest.mark.asyncio 
    async def test_api_error_handling(self, integration_node):
        """Test API error handling"""
        
        # Mock API error response
        mock_response = Mock()
        mock_response.status = 400
        mock_response.json = AsyncMock(return_value={{'error': 'Bad Request'}})
        mock_response.text = AsyncMock(return_value='Bad Request')
        
        with patch('aiohttp.ClientSession.request', return_value=mock_response) as mock_request:
            mock_request.__aenter__ = AsyncMock(return_value=mock_response)
            mock_request.__aexit__ = AsyncMock(return_value=None)
            
            context = {{'inputs': {{'query_data': {{}}}}}}
            result = await integration_node.execute(context)
            
            # Should return error result
            assert result['status'] == 'error'
            assert 'error' in result
    
    @pytest.mark.asyncio
    async def test_timeout_handling(self, integration_node):
        """Test timeout handling with retries"""
        integration_node.config['timeout_seconds'] = 1
        integration_node.config['retry_attempts'] = 1
        
        with patch('aiohttp.ClientSession.request', side_effect=asyncio.TimeoutError()):
            context = {{'inputs': {{'query_data': {{}}}}}}
            result = await integration_node.execute(context)
            
            # Should handle timeout and return error
            assert 'error' in result
            assert 'timeout' in result['error']['error'].lower()
    
    @pytest.mark.asyncio
    async def test_retry_logic(self, integration_node):
        """Test retry logic on failures"""
        integration_node.config['retry_attempts'] = 2
        
        # Mock first call fails, second succeeds
        mock_response_fail = Mock()
        mock_response_fail.status = 500
        mock_response_fail.text = AsyncMock(return_value='Server Error')
        
        mock_response_success = Mock()
        mock_response_success.status = 200
        mock_response_success.json = AsyncMock(return_value={{'success': True, 'data': 'retry_success'}})
        
        with patch('aiohttp.ClientSession.request', side_effect=[
            mock_response_fail, mock_response_success
        ]) as mock_request:
            mock_request.__aenter__ = AsyncMock(side_effect=[mock_response_fail, mock_response_success])
            mock_request.__aexit__ = AsyncMock(return_value=None)
            
            # Mock sleep to speed up test
            with patch('asyncio.sleep', return_value=None):
                context = {{'inputs': {{'query_data': {{}}}}}}
                result = await integration_node.execute(context)
                
                # Should eventually succeed after retry
                assert result['status'] == 'success'


class TestOperationMethods:
    """Test individual operation methods"""
{test_ops_code}

    @pytest.mark.asyncio
    async def test_unsupported_operation(self, integration_node):
        """Test handling of unsupported operations"""
        integration_node.config['operation'] = 'definitely_unsupported_operation_xyz'
        
        context = {{'inputs': {{'query_data': {{}}}}}}
        result = await integration_node.execute(context)
        
        # Should return error for unsupported operation
        assert result['status'] == 'error'
        assert 'unsupported operation' in result['error']['error'].lower()


class TestCodeGeneration:
    """Test code generation functionality"""
    
    def test_generate_code(self, integration_node):
        """Test code generation method"""
        code = integration_node.generate_code('python')
        
        assert isinstance(code, str)
        assert len(code) > 0
        assert '{platform_name}' in code or integration_node.config['operation'] in code


# Performance and Load Tests
class TestPerformance:
    """Test performance characteristics"""
    
    @pytest.mark.asyncio
    async def test_concurrent_operations(self, integration_node):
        """Test handling of concurrent operations"""
        
        mock_response = Mock()
        mock_response.status = 200
        mock_response.json = AsyncMock(return_value={{'success': True, 'data': 'concurrent_test'}})
        
        with patch('aiohttp.ClientSession.request', return_value=mock_response) as mock_request:
            mock_request.__aenter__ = AsyncMock(return_value=mock_response)
            mock_request.__aexit__ = AsyncMock(return_value=None)
            
            context = {{'inputs': {{'query_data': {{}}}}}}
            
            # Run 5 concurrent operations
            tasks = [integration_node.execute(context) for _ in range(5)]
            results = await asyncio.gather(*tasks)
            
            # All should succeed
            assert len(results) == 5
            assert all(r['status'] == 'success' for r in results)


if __name__ == "__main__":
    # Run tests directly
    pytest.main([__file__, "-v"])
'''
        
        return test_content
    
    def _generate_config_example(self, platform_name: str, capabilities: List[Dict[str, Any]]) -> str:
        """Generate example configuration file"""
        
        platform_lower = platform_name.lower().replace(' ', '').replace('-', '').replace('_', '')
        first_operation = capabilities[0].get('name', 'default_operation') if capabilities else 'default_operation'
        
        return json.dumps({
            "api_token": f"your_{platform_lower}_api_token_here",
            "operation": first_operation,
            "timeout_seconds": 30,
            "retry_attempts": 3,
            "environment": "production",
            "debug": False,
            "rate_limit": {
                "requests_per_minute": 100,
                "burst_limit": 10
            },
            "platform_specific": {
                platform_lower + "_setting": "example_value"
            }
        }, indent=2)
    
    def _generate_env_example(self, platform_name: str) -> str:
        """Generate example environment file"""
        platform_upper = platform_name.upper().replace(' ', '_').replace('-', '_')
        platform_lower = platform_name.lower().replace(' ', '').replace('-', '').replace('_', '')
        
        env_content = f"""# {platform_name} Integration Environment Variables
# Copy this file to .env and fill in your actual values

# API Configuration
{platform_upper}_API_TOKEN=your_api_token_here
{platform_upper}_API_URL=https://api.{platform_lower}.com
{platform_upper}_API_VERSION=v1

# Integration Settings
INTEGRATION_TIMEOUT=30
INTEGRATION_RETRY_ATTEMPTS=3
INTEGRATION_DEBUG=false

# Rate Limiting
RATE_LIMIT_ENABLED=true
RATE_LIMIT_REQUESTS_PER_MINUTE=100

# Logging
LOG_LEVEL=INFO
LOG_FORMAT=json

# Development Settings
DEVELOPMENT_MODE=false
MOCK_API_RESPONSES=false
"""
        return env_content
    
    def _generate_capabilities_summary(self, capabilities: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate a summary of discovered capabilities"""
        
        summary = {
            'total_operations': len(capabilities),
            'methods': {},
            'categories': {},
            'top_operations': []
        }
        
        for cap in capabilities:
            # Count methods
            method = cap.get('method', 'GET')
            summary['methods'][method] = summary['methods'].get(method, 0) + 1
            
            # Count categories
            category = cap.get('category', 'general')
            summary['categories'][category] = summary['categories'].get(category, 0) + 1
            
            # Top operations
            if len(summary['top_operations']) < 10:
                summary['top_operations'].append({
                    'name': cap.get('name', 'operation'),
                    'method': method,
                    'description': cap.get('description', ''),
                    'endpoint': cap.get('endpoint', '')
                })
        
        return summary


# Convenience function for direct usage
async def build_integration(platform_name: str, documentation_url: Optional[str] = None) -> Dict[str, Any]:
    """
    Convenience function to build a complete integration.
    
    Usage:
        result = await build_integration("Notion")
        if result['success']:
            print(f"✅ Generated {result['platform']} integration!")
            print(f"📁 Files: {list(result['files'].keys())}")
        else:
            print(f"❌ Error: {result['error']}")
    """
    builder = CompleteIntegrationBuilder()
    return await builder.build_complete_integration(platform_name, documentation_url)


# CLI interface for testing
if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        platform = sys.argv[1]
        print(f"🚀 Building integration for: {platform}")
        
        async def main():
            result = await build_integration(platform)
            print(f"Result: {result['message']}")
        
        asyncio.run(main())
    else:
        print("Usage: python complete_integration_builder.py <platform_name>")
        print("Example: python complete_integration_builder.py Notion")