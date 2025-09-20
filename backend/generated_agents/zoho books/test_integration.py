import pytest
import asyncio
from zoho books_integration import Zoho BooksIntegrationNode


@pytest.fixture
def integration_node():
    return Zoho BooksIntegrationNode()


@pytest.mark.asyncio
async def test_integration_initialization(integration_node):
    assert integration_node is not None
    assert len(integration_node.OPERATIONS) > 0


@pytest.mark.asyncio
async def test_get_definition(integration_node):
    definition = integration_node.get_definition()
    assert definition.id == "zoho books_integration"
    assert definition.name == "Zoho Books Integration"


if __name__ == "__main__":
    # Run basic test
    node = Zoho BooksIntegrationNode()
    print(f"Initialized {node.__class__.__name__} with {len(node.OPERATIONS)} operations")
    print("Operations:", list(node.OPERATIONS.keys()))
