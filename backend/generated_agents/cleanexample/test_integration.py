import pytest
import asyncio
from cleanexample_integration import CleanexampleIntegrationNode

@pytest.fixture
def integration_node():
    return CleanexampleIntegrationNode('test_node', {'api_token': 'test_token'})

@pytest.mark.asyncio
async def test_integration_initialization(integration_node):
    assert integration_node is not None
    definition = integration_node.get_definition()
    assert definition.id == "cleanexample_integration"

@pytest.mark.asyncio
async def test_get_definition(integration_node):
    definition = integration_node.get_definition()
    assert definition.id == "cleanexample_integration"
    assert definition.name == "CleanExample Integration"
    assert len(definition.inputs) > 0
    assert len(definition.outputs) > 0

if __name__ == "__main__":
    node = CleanexampleIntegrationNode('test', {'api_token': 'test'})
    print(f"Node initialized successfully")
    definition = node.get_definition()
    print(f"Node ID: {definition.id}")
    print(f"Operations: {definition.config.schema['properties']['operation']['enum']}")
