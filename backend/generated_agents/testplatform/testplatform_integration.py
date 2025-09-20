"""
TestPlatform Integration Node
=======================
TestPlatform integration for AgentBuilder
"""

from typing import Dict, Any, List, Optional
import json
import asyncio
import aiohttp
from datetime import datetime
from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig

class TestPlatformIntegrationNode(BaseNode):
    """TestPlatform integration node"""

    def get_definition(self) -> NodeDefinition:
      return NodeDefinition(
          id="testplatform_integration",
          name="TestPlatform Integration",
          category=NodeCategory.INTEGRATION,
          description="Interact with TestPlatform APIs",
          icon="testplatform",
          inputs=[
              NodePort(
                  id="trigger",
                  name="Trigger",
                  type="any",
                  required=True,
                  description="Trigger the TestPlatform operation"
              ),
              NodePort(
                  id="query_data",
                  name="Query Data",
                  type="object",
                  required=False,
                  description="Additional query parameters"
              )
          ],
          outputs=[
              NodePort(
                  id="result",
                  name="Result",
                  type="object",
                  description="TestPlatform API response"
              ),
              NodePort(
                  id="error",
                  name="Error",
                  type="object",
                  description="Error information if operation fails"
              )
          ],
          config=NodeConfig(
              schema={
                  "type": "object",
                  "properties": {
                      "api_credentials": {
                          "type": "string",
                          "title": "TestPlatform API Credentials",
                          "description": "Your TestPlatform credentials",
                          "format": "password"
                      },
                      "operation": {
                          "type": "string",
                          "enum": [
                                     "create_order",
                                     "get_order",
                                     "list_orders"
                                 ],
                          "default": "create_order",
                          "title": "Operation",
                          "description": "The TestPlatform API operation to perform"
                      },
                      "retry_attempts": {
                          "type": "integer",
                          "title": "Retry Attempts",
                          "description": "Number of retry attempts for failed requests",
                          "minimum": 0,
                          "maximum": 5,
                          "default": 3
                      },
                      "timeout_seconds": {
                          "type": "integer",
                          "title": "Request Timeout",
                          "description": "Request timeout in seconds",
                          "minimum": 1,
                          "maximum": 300,
                          "default": 30
                      }
                  },
                  "required": ["api_credentials", "operation"],
                  "additionalProperties": False
              },
              examples=[
                  {
                      "name": "Example create_order",
                      "description": "Example TestPlatform operation",
                      "config": {
                          "operation": "create_order"
                      }
                  }
              ],
              defaults={
                  "operation": "create_order",
                  "retry_attempts": 3,
                  "timeout_seconds": 30
              }
          )
      )

    async def execute(self, context: Dict[str, Any]) -> Any:
        """Execute TestPlatform API operation"""
        import asyncio
        import aiohttp
        from datetime import datetime

        try:
            # Get inputs
            inputs = context.get("inputs", {})
            query_data = inputs.get("query_data", {})
            params = query_data.get("parameters", {})
            
            # Smart operation detection from user input or config
            operation = query_data.get("tool_name")
            if not operation:
                operation = self.config.get("operation", "create_order")
            
            # Debug logging
            print("[TESTPLATFORM DEBUG] inputs: " + str(inputs))
            print("[TESTPLATFORM DEBUG] query_data: " + str(query_data))
            print("[TESTPLATFORM DEBUG] operation extracted: " + str(operation))
            print("[TESTPLATFORM DEBUG] config operation: " + str(self.config.get("operation", "N/A")))
            print("[TESTPLATFORM DEBUG] params: " + str(params))

            # Get configuration
            api_credentials = self.config.get("api_credentials", "")
            retry_attempts = self.config.get("retry_attempts", 3)
            timeout_seconds = self.config.get("timeout_seconds", 30)
            
            if not api_credentials:
                return {
                    "success": False,
                    "error": "TestPlatform API credentials required",
                    "operation": operation
                }

            # Setup headers
            auth_token = api_credentials
            headers = {
                "Authorization": "Bearer " + str(auth_token),
                "Content-Type": "application/json"
            }

            # Execute operation with retries
            for attempt in range(retry_attempts + 1):
                try:
                    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout_seconds)) as session:
                        result = await self._execute_operation(session, headers, operation, query_data, params)
                        print(result)
                        if result.get("success", False):
                            return {
                                "result": result,
                                "status": "success",
                                "execution_time": datetime.now().isoformat()
                            }
                        else:
                            return {
                                "error": result,
                                "status": "error",
                                "execution_time": datetime.now().isoformat()
                            }

                except asyncio.TimeoutError:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {
                        "success": False,
                        "error": "Request timeout after " + str(timeout_seconds) + " seconds",
                        "operation": operation
                    }
                except Exception as e:
                    if attempt < retry_attempts:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    return {
                        "success": False,
                        "error": "Operation failed: " + str(e),
                        "operation": operation
                    }

        except Exception as e:
            return {
                "success": False,
                "error": "TestPlatform integration failed: " + str(e),
                "operation": operation if "operation" in locals() else "unknown"
            }

    async def _execute_operation(self, session, headers: dict, operation: str, query_data: dict, params: dict) -> dict:
        """Execute specific TestPlatform operation"""
        base_url = "https://api.testplatform.com/v1"

        if operation == "create_order":
            return await self._create_order(session, headers, base_url, query_data, params)
        elif operation == "get_order":
            return await self._get_order(session, headers, base_url, query_data, params)
        elif operation == "list_orders":
            return await self._list_orders(session, headers, base_url, query_data, params)
        else:
            return {
                "success": False,
                "error": "Unsupported operation: " + str(operation),
                "operation": operation
            }

    async def _create_order(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Create Order operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/v1/orders"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for create_order",
                        "operation": "create_order",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "POST" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "POST" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.post(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "create_order",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "POST"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "create_order failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "create_order",
                        "url": url,
                        "method": "POST"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "create_order error: " + str(e),
                "operation": "create_order"
            }

    async def _get_order(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute Get Order operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/v1/orders/{order_id}"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for get_order",
                        "operation": "get_order",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "get_order",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "get_order failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "get_order",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "get_order error: " + str(e),
                "operation": "get_order"
            }

    async def _list_orders(
        self, session, headers: dict, base_url: str, query_data: dict, params: dict
    ) -> dict:
        """Execute List Orders operation"""
        try:
            # Use clean params directly
            
            # Build endpoint URL
            endpoint = "/v1/orders"
            
            # Handle path parameters (replace {param} with actual values)
            import re
            path_params = re.findall(r"\\{([^}]+)\\}", endpoint)
            for param_name in path_params:
                if param_name in params:
                    value = params.pop(param_name)
                    endpoint = endpoint.replace("{" + param_name + "}", str(value))
                else:
                    return {
                        "success": False,
                        "error": "Required parameter " + param_name + " not provided for list_orders",
                        "operation": "list_orders",
                        "required_parameters": path_params
                    }
            
            url = base_url + endpoint
            
            # Make API request
            request_kwargs = {
                "url": url,
                "headers": headers
            }
            
            if "GET" in ["POST", "PUT", "PATCH"]:
                request_kwargs["json"] = params
            elif "GET" == "GET" and params:
                request_kwargs["params"] = params
            
            async with session.get(**request_kwargs) as response:
                if response.status < 400:
                    try:
                        data = await response.json()
                    except:
                        data = {"response": await response.text()}
                    
                    return {
                        "success": True,
                        "operation": "list_orders",
                        "data": data,
                        "status_code": response.status,
                        "url": url,
                        "method": "GET"
                    }
                else:
                    try:
                        error_data = await response.json()
                        error_msg = error_data.get("message", error_data.get("error", str(error_data)))
                    except:
                        error_msg = await response.text()
                    
                    return {
                        "success": False,
                        "error": "list_orders failed: " + str(error_msg),
                        "status_code": response.status,
                        "operation": "list_orders",
                        "url": url,
                        "method": "GET"
                    }
                    
        except Exception as e:
            return {
                "success": False,
                "error": "list_orders error: " + str(e),
                "operation": "list_orders"
            }