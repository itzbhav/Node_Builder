"""
Test suite for TestPlatform Integration Node
"""

import asyncio
import pytest
from testplatform_integration import TestplatformIntegrationNode


class TestTestplatformIntegrationNode:
    
    def setup_method(self):
        self.config = {
            "api_token": "test_token",
            "operation": "test_operation",
            "timeout_seconds": 10
        }
        self.node = TestplatformIntegrationNode(self.config)
    
    @pytest.mark.asyncio
    async def test_node_creation(self):
        """Test node creation"""
        assert self.node is not None
        assert self.node.config["api_token"] == "test_token"
    
    @pytest.mark.asyncio
    async def test_definition(self):
        """Test node definition"""
        definition = self.node.get_definition()
        assert definition.name == "TestPlatform Integration"
        assert len(definition.inputs) == 2
        assert len(definition.outputs) == 2
    
    @pytest.mark.asyncio
    async def test_missing_token(self):
        """Test execution without API token"""
        config = {"operation": "test_operation"}
        node = TestplatformIntegrationNode(config)
        
        result = await node.execute({"inputs": {}})
        
        assert result["success"] is False
        assert "token" in result["error"].lower()


if __name__ == "__main__":
    pytest.main([__file__])
