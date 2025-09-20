
from enum import Enum
from typing import Dict, Any, List, Optional, TYPE_CHECKING
import json
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig
import aiohttp
from aiohttp import ClientResponse, ClientError

if TYPE_CHECKING:
    import aiohttp

class TestplatformOperations(Enum):
    SEND_TEST = "send_test"

class TestplatformIntegrationNode(BaseNode):
    """Comprehensive testplatform API integration node"""
    
    BASE_URL = "https://api.testplatform.com"
    
    # Map clean operation names to endpoints
    OPERATIONS = {
        TestplatformOperations.SEND_TEST.value: "/api/test"
    }

    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            id="testplatform_integration",
            name="Testplatform Integration",
            category=NodeCategory.INTEGRATION,
            description="Interact with Testplatform API",
            icon="🧪",
            inputs=[
                NodePort(
                    id="payload",
                    name="Test Payload",
                    description="The data to send in the test request",
                    type="object"
                )
            ],
            outputs=[
                NodePort(
                    id="response",
                    name="API Response",
                    description="Response from the Testplatform API",
                    type="object"
                )
            ],
            config=NodeConfig(
                schema={
                    "type": "object",
                    "required": ["api_token", "operation"],
                    "properties": {
                        "api_token": {
                            "type": "string",
                            "title": "API Token",
                            "description": "Your Testplatform API token",
                            "secret": True
                        },
                        "operation": {
                            "type": "string",
                            "title": "Operation",
                            "description": "The operation to perform",
                            "enum": list(OPERATIONS.keys()),
                            "enumNames": [op.replace("_", " ").title() for op in OPERATIONS.keys()]
                        }
                    }
                }
            )
        )

    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute the Testplatform API operation"""
        try:
            # Extract configuration
            config = context.get("config", {})
            api_token = config.get("api_token")
            operation = config.get("operation")
            
            if not api_token or not operation:
                raise ValueError("API token and operation are required")

            # Get input payload
            payload = context.get("inputs", {}).get("payload", {})
            
            # Prepare headers
            headers = {
                "Authorization": f"Bearer {api_token}",
                "Content-Type": "application/json",
                "Accept": "application/json"
            }

            # Get the endpoint for the operation
            endpoint = self.OPERATIONS.get(operation)
            if not endpoint:
                raise ValueError(f"Unknown operation: {operation}")

            url = f"{self.BASE_URL}{endpoint}"

            async with aiohttp.ClientSession() as session:
                # Execute API call based on operation
                if operation == TestplatformOperations.SEND_TEST.value:
                    response = await self._make_request(
                        session=session,
                        method="POST",
                        url=url,
                        headers=headers,
                        json=payload
                    )
                    return {"response": response}
                else:
                    raise ValueError(f"Operation {operation} not implemented")

        except ValueError as e:
            raise ValueError(f"Configuration error: {str(e)}")
        except ClientError as e:
            raise RuntimeError(f"API request failed: {str(e)}")
        except Exception as e:
            raise RuntimeError(f"Unexpected error: {str(e)}")

    async def _make_request(
        self, 
        session: aiohttp.ClientSession,
        method: str,
        url: str,
        headers: Dict[str, str],
        json: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Make an HTTP request to the Testplatform API"""
        async with session.request(
            method=method,
            url=url,
            headers=headers,
            json=json
        ) as response:
            response_json = await response.json()
            
            if response.status >= 400:
                error_message = response_json.get("error", "Unknown error")
                raise ClientError(f"API request failed: {error_message}")
            
            return response_json

    async def validate_config(self, config: Dict[str, Any]) -> None:
        """Validate the node configuration"""
        if not config.get("api_token"):
            raise ValueError("API token is required")
        
        if not config.get("operation"):
            raise ValueError("Operation must be specified")
        
        if config["operation"] not in self.OPERATIONS:
            raise ValueError(f"Invalid operation: {config['operation']}")
