"""
Test suite for GitHub Integration

This file tests the generated GitHub integration to ensure
all operations work correctly and error handling functions properly.
"""

import pytest
import asyncio
import json
from unittest.mock import Mock, patch, AsyncMock
from github_integration import GitHubIntegrationNode


@pytest.fixture
def sample_config():
    """Sample configuration for testing"""
    return {
        'api_token': 'test_token_12345',
        'operation': 'default_operation',
        'timeout_seconds': 30,
        'retry_attempts': 2
    }


@pytest.fixture
def integration_node(sample_config):
    """Create integration node instance for testing"""
    return GitHubIntegrationNode('test_node_id', sample_config)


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
        
        assert definition.id == "github_integration"
        assert definition.name == "GitHub Integration"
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
        config = {'operation': 'test_operation'}  # Missing api_token
        integration = GitHubIntegrationNode('test', config)
        
        context = {'inputs': {'query_data': {}}}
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
        mock_response.json = AsyncMock(return_value={'success': True, 'data': 'test_data'})
        
        with patch('aiohttp.ClientSession.request', return_value=mock_response) as mock_request:
            mock_request.__aenter__ = AsyncMock(return_value=mock_response)
            mock_request.__aexit__ = AsyncMock(return_value=None)
            
            context = {
                'inputs': {
                    'query_data': {'test_param': 'test_value'}
                }
            }
            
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
        mock_response.json = AsyncMock(return_value={'error': 'Bad Request'})
        mock_response.text = AsyncMock(return_value='Bad Request')
        
        with patch('aiohttp.ClientSession.request', return_value=mock_response) as mock_request:
            mock_request.__aenter__ = AsyncMock(return_value=mock_response)
            mock_request.__aexit__ = AsyncMock(return_value=None)
            
            context = {'inputs': {'query_data': {}}}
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
            context = {'inputs': {'query_data': {}}}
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
        mock_response_success.json = AsyncMock(return_value={'success': True, 'data': 'retry_success'})
        
        with patch('aiohttp.ClientSession.request', side_effect=[
            mock_response_fail, mock_response_success
        ]) as mock_request:
            mock_request.__aenter__ = AsyncMock(side_effect=[mock_response_fail, mock_response_success])
            mock_request.__aexit__ = AsyncMock(return_value=None)
            
            # Mock sleep to speed up test
            with patch('asyncio.sleep', return_value=None):
                context = {'inputs': {'query_data': {}}}
                result = await integration_node.execute(context)
                
                # Should eventually succeed after retry
                assert result['status'] == 'success'


class TestOperationMethods:
    """Test individual operation methods"""


    @pytest.mark.asyncio
    async def test_unsupported_operation(self, integration_node):
        """Test handling of unsupported operations"""
        integration_node.config['operation'] = 'definitely_unsupported_operation_xyz'
        
        context = {'inputs': {'query_data': {}}}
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
        assert 'GitHub' in code or integration_node.config['operation'] in code


# Performance and Load Tests
class TestPerformance:
    """Test performance characteristics"""
    
    @pytest.mark.asyncio
    async def test_concurrent_operations(self, integration_node):
        """Test handling of concurrent operations"""
        
        mock_response = Mock()
        mock_response.status = 200
        mock_response.json = AsyncMock(return_value={'success': True, 'data': 'concurrent_test'})
        
        with patch('aiohttp.ClientSession.request', return_value=mock_response) as mock_request:
            mock_request.__aenter__ = AsyncMock(return_value=mock_response)
            mock_request.__aexit__ = AsyncMock(return_value=None)
            
            context = {'inputs': {'query_data': {}}}
            
            # Run 5 concurrent operations
            tasks = [integration_node.execute(context) for _ in range(5)]
            results = await asyncio.gather(*tasks)
            
            # All should succeed
            assert len(results) == 5
            assert all(r['status'] == 'success' for r in results)


if __name__ == "__main__":
    # Run tests directly
    pytest.main([__file__, "-v"])
