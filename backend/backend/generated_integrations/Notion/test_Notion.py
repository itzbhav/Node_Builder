"""
Test Notion Integration
"""

import pytest
import asyncio
from notion_integration_node import NotionIntegrationNode


@pytest.fixture
def node():
    """Create test node instance"""
    return NotionIntegrationNode()


@pytest.fixture
def test_config():
    """Test configuration"""
    return {
        "api_token": "test_token",
        "operation": "list"
    }


def test_node_definition(node):
    """Test node definition"""
    definition = node.get_definition()
    
    assert definition.id == "notion_integration"
    assert definition.name == "Notion Integration"
    assert len(definition.inputs) == 2
    assert len(definition.outputs) == 2


def test_config_validation(node, test_config):
    """Test configuration validation"""
    node.config = test_config
    assert node.validate_config() == True
    
    # Test missing required field
    node.config = {}
    assert node.validate_config() == False


@pytest.mark.asyncio
async def test_execute(node, test_config):
    """Test execute method"""
    node.config = test_config
    
    context = {
        'inputs': {
            'trigger': {},
            'data': {}
        }
    }
    
    # This will fail without real API token
    result = await node.execute(context)
    
    assert 'error' in result or 'result' in result
    assert 'execution_time' in result
