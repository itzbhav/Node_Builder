import pytest
import asyncio
from slack_integration import SlackIntegrationNode


@pytest.fixture
def integration_node():
    return SlackIntegrationNode()


@pytest.mark.asyncio
async def test_integration_initialization(integration_node):
    assert integration_node is not None
    assert len(integration_node.OPERATIONS) > 0


@pytest.mark.asyncio
async def test_get_definition(integration_node):
    definition = integration_node.get_definition()
    assert definition.id == "slack_integration"
    assert definition.name == "slack Integration"


@pytest.mark.asyncio
async def test_operations_exist(integration_node):
    operations = list(integration_node.OPERATIONS.keys())
    assert len(operations) > 0
    print(f"Available operations: {operations}")


if __name__ == "__main__":
    node = SlackIntegrationNode()
    print(f"Initialized with {len(node.OPERATIONS)} operations")
    print("Operations:", list(node.OPERATIONS.keys()))
