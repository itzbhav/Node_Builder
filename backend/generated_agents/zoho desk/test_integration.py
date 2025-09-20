import pytest
import asyncio
from zoho desk_integration import Zoho DeskIntegrationNode

@pytest.fixture
def integration_node():
    return Zoho DeskIntegrationNode('test_node', {'api_token': 'test_token'})

@pytest.mark.asyncio
async def test_integration_initialization(integration_node):
    assert integration_node is not None
    definition = integration_node.get_definition()
    assert definition.id == "zoho desk_integration"

@pytest.mark.asyncio
async def test_get_definition(integration_node):
    definition = integration_node.get_definition()
    assert definition.id == "zoho desk_integration"
    assert definition.name == "Zoho Desk Integration"
    assert len(definition.inputs) > 0
    assert len(definition.outputs) > 0

if __name__ == "__main__":
    node = Zoho DeskIntegrationNode('test', {'api_token': 'test'})
    print(f"Node initialized successfully")
    definition = node.get_definition()
    print(f"Node ID: {definition.id}")
    print(f"Operations: {definition.config.schema['properties']['operation']['enum']}")
