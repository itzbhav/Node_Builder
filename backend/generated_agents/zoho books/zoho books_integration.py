Here's a complete Zoho Books integration node implementation:

```python
from typing import Dict, Any, List, Optional
import aiohttp
import json
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class ZohoBooksIntegrationNode(BaseNode):
    BASE_URL = "https://api.www.zoho.com"
    
    OPERATIONS = {
        # Invoice operations
        "list_invoices": "/invoices",
        "create_invoice": "/invoices",
        "get_invoice": "/invoices/{invoice_id}",
        "update_invoice": "/invoices/{invoice_id}",
        "delete_invoice": "/invoices/{invoice_id}",
        "email_invoice": "/invoices/{invoice_id}/email",
        "mark_invoice_sent": "/invoices/{invoice_id}/status/sent",
        "void_invoice": "/invoices/{invoice_id}/void",
        "submit_invoice": "/invoices/{invoice_id}/submit",
        "approve_invoice": "/invoices/{invoice_id}/approve",
        
        # Estimate operations
        "list_estimates": "/estimates",
        "create_estimate": "/estimates",
        "get_estimate": "/estimates/{estimate_id}",
        "update_estimate": "/estimates/{estimate_id}",
        "delete_estimate": "/estimates/{estimate_id}",
        "email_estimate": "/estimates/{estimate_id}/email",
        "submit_estimate": "/estimates/{estimate_id}/submit",
        "approve_estimate": "/estimates/{estimate_id}/approve",
        "get_estimate_template": "/estimates/template",
        
        # Contact operations
        "list_contacts": "/contacts",
        "create_contact": "/contacts",
        "get_contact": "/contacts/{contact_id}",
        "update_contact": "/contacts/{contact_id}",
        "delete_contact": "/contacts/{contact_id}",
        "get_contact_comments": "/contacts/{contact_id}/comments",
        "list_active_contacts": "/contacts/active",
        "list_inactive_contacts": "/contacts/inactive",
        
        # Item operations
        "list_items": "/items",
        "create_item": "/items",
        "get_item": "/items/{item_id}"
    }

    def get_definition(self) -> NodeDefinition:
        return NodeDefinition(
            name="Zoho Books",
            description="Integration with Zoho Books API",
            category=NodeCategory.INTEGRATION,
            inputs=[
                NodePort(name="operation", label="Operation", type="string"),
                NodePort(name="parameters", label="Parameters", type="object"),
                NodePort(name="payload", label="Payload", type="object", optional=True)
            ],
            outputs=[
                NodePort(name="response", label="Response", type="object")
            ],
            config=[
                NodeConfig(name="api_key", label="API Key", type="string", required=True),
                NodeConfig(name="organization_id", label="Organization ID", type="string", required=True)
            ]
        )

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        operation = input_data.get("operation")
        parameters = input_data.get("parameters", {})
        payload = input_data.get("payload", {})
        
        if operation not in self.OPERATIONS:
            raise ValueError(f"Unsupported operation: {operation}")

        endpoint = self.OPERATIONS[operation]
        
        # Replace URL parameters
        for key, value in parameters.items():
            endpoint = endpoint.replace(f"{{{key}}}", str(value))

        url = f"{self.BASE_URL}{endpoint}"
        
        headers = {
            "Authorization": f"Bearer {self.config['api_key']}",
            "X-org-id": self.config['organization_id'],
            "Content-Type": "application/json"
        }

        async with aiohttp.ClientSession() as session:
            try:
                if operation.startswith("get_") or operation.startswith("list_"):
                    method = "GET"
                    async with session.get(url, headers=headers, params=parameters) as response:
                        return await self._handle_response(response)
                        
                elif operation.startswith("create_"):
                    method = "POST"
                    async with session.post(url, headers=headers, json=payload) as response:
                        return await self._handle_response(response)
                        
                elif operation.startswith("update_"):
                    method = "PUT"
                    async with session.put(url, headers=headers, json=payload) as response:
                        return await self._handle_response(response)
                        
                elif operation.startswith("delete_"):
                    method = "DELETE"
                    async with session.delete(url, headers=headers) as response:
                        return await self._handle_response(response)
                        
                elif operation.startswith("email_") or operation.startswith("mark_") or \
                     operation.startswith("void_") or operation.startswith("submit_") or \
                     operation.startswith("approve_"):
                    method = "POST"
                    async with session.post(url, headers=headers, json=payload) as response:
                        return await self._handle_response(response)
                        
                else:
                    raise ValueError(f"Unknown operation type: {operation}")

            except aiohttp.ClientError as e:
                raise Exception(f"HTTP request failed: {str(e)}")

    async def _handle_response(self, response: aiohttp.ClientResponse) -> Dict[str, Any]:
        if response.status >= 400:
            error_data = await response.text()
            try:
                error_json = json.loads(error_data)
                error_message = error_json.get("message", error_data)
            except json.JSONDecodeError:
                error_message = error_data
            
            raise Exception(f"Zoho Books API error ({response.status}): {error_message}")

        try:
            return {
                "status_code": response.status,
                "data": await response.json(),
                "headers": dict(response.headers)
            }
        except json.JSONDecodeError:
            return {
                "status_code": response.status,
                "data": await response.text(),
                "headers": dict(response.headers)
            }

    async def validate_config(self) -> None:
        """Validate the node configuration"""
        if not self.config.get("api_key"):
            raise ValueError("API Key is required")
        if not self.config.get("organization_id"):
            raise ValueError("Organization ID is required")
```

This implementation:

1. Defines all the required API endpoints in the `OPERATIONS` dictionary
2. Provides proper node definition with inputs, outputs, and configuration
3. Handles authentication using API key and organization ID
4. Supports all HTTP methods (GET, POST, PUT, DELETE)
5. Includes error handling and response processing
6. Validates configuration
7. Uses async/await for better performance
8. Properly formats requests and responses
9. Handles URL parameter substitution
10. Includes proper typing hints

To use this node, you would:

1. Configure it with your Zoho Books API key and organization ID
2. Call it with the desired operation name and parameters/payload
3. Receive structured responses with status code, data, and headers

Example usage:
```python
input_data = {
    "operation": "list_invoices",
    "parameters": {
        "page": 1,
        "per_page": 100
    }
}

result = await zoho_books_node.execute(input_data)
```

The node handles all the necessary API communication, error handling, and response processing while providing a clean interface for integration with your agent builder platform.